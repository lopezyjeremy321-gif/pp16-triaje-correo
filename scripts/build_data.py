"""Corre el flujo completo sobre la bandeja demo y mide todo. Salidas:
  site/data/inbox.json        -> datos de la demo en vivo
  verificacion/resultados.json -> métricas (validación por plantilla, desarrollo, prueba ciega, envíos sin aprobación)
Uso: python scripts/build_data.py"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from triage.blind import BLIND  # noqa: E402
from triage.blind2 import TEST  # noqa: E402
from triage.classify import UNCERTAIN, NaiveBayes, THRESHOLD, grouped_cv  # noqa: E402
from triage.dataset import as_dicts, generate  # noqa: E402
from triage.drafts import compose  # noqa: E402
from triage.extract import extract  # noqa: E402
from triage.kb import Retriever, load  # noqa: E402
from triage.outbox import ApprovalQueue, Item, NotApproved, Outbox  # noqa: E402

# Supuestos de tiempo (estimación, se publican como tal)
MIN_MANUAL = 2.5      # minutos por correo leído y contestado a mano
MIN_REVIEW_DRAFT = 0.4  # revisar y aprobar un borrador
MIN_REVIEW_SPAM = 0.1   # confirmar spam
MIN_UNCERTAIN = 2.5     # incierto: se atiende a mano


def score(rows):
    ok = sum(r["label"] == r["pred"] for r in rows)
    unc = sum(r["pred"] == UNCERTAIN for r in rows)
    wrong = len(rows) - ok - unc
    return {"n": len(rows), "correct": ok, "to_human": unc, "wrong": wrong,
            "accuracy": round(ok / len(rows), 3), "wrong_rate": round(wrong / len(rows), 3),
            "precision_when_decided": round(ok / max(1, ok + wrong), 3)}


def main():
    emails = as_dicts(generate())
    preds = {p["id"]: p for p in grouped_cv(emails)}
    retr = Retriever(load())
    model_all = NaiveBayes().fit([e["subject"] + "\n" + e["body"] for e in emails], [e["label"] for e in emails])

    inbox, cv_rows = [], []
    for e in emails:
        p = preds[e["id"]]
        draft = compose(e, p["pred"], retr)
        inbox.append({**{k: e[k] for k in ("id", "lang", "sender", "sender_email", "subject", "body")},
                      "category": p["pred"], "confidence": p["confidence"], "extracted": extract(e["subject"] + "\n" + e["body"]), "draft": draft})
        cv_rows.append({"label": e["label"], "pred": p["pred"]})

    def run(rows):
        out = []
        for lang, label, subj, body in rows:
            pred, conf = model_all.predict(subj + "\n" + body)
            out.append({"lang": lang, "label": label, "pred": pred, "confidence": conf, "subject": subj})
        return out

    dev, test = run(BLIND), run(TEST)

    # Garantía: el flujo nunca envía; solo Outbox con aprobación.
    calls = []
    q, ob = ApprovalQueue(), Outbox(lambda it: calls.append(it.id))
    for m in inbox:
        if m["draft"]:
            q.add(Item(id=m["id"], to=m["sender_email"], subject=m["draft"]["subject"], body=m["draft"]["body"]))
    sent_without_approval = 0
    blocked = 0
    for it in q.items.values():
        try:
            ob.send(it)
            sent_without_approval += 1
        except NotApproved:
            blocked += 1
    first = next(iter(q.items))
    q.approve(first, "Demo reviewer")
    q.edit(first, q.items[first].body + "\n", "Demo reviewer")
    try:
        ob.send(q.items[first])
        sent_after_edit = 1
    except NotApproved:
        sent_after_edit = 0
    q.approve(first, "Demo reviewer")
    ob.send(q.items[first])

    cats = Counter(m["category"] for m in inbox)
    drafts = sum(1 for m in inbox if m["draft"])
    manual_min = len(inbox) * MIN_MANUAL
    review_min = drafts * MIN_REVIEW_DRAFT + cats["spam"] * MIN_REVIEW_SPAM + cats[UNCERTAIN] * MIN_UNCERTAIN
    res = {
        "threshold": THRESHOLD,
        "demo_inbox_grouped_cv": {**score(cv_rows), "note": "150 demo emails; each predicted by a model trained without its template. Rules were written while looking at these templates, so this is optimistic."},
        "dev_set": {**score(dev), "note": "30 emails used to extend the lexicon (contaminated)."},
        "blind_test": {**score(test), "note": "30 new emails written after freezing the model; measured once. This is the headline number."},
        "blind_test_rows": test,
        "safety": {"drafts_queued": len(q.items), "send_attempts_without_approval": len(q.items), "blocked": blocked,
                   "sent_without_approval": sent_without_approval, "sent_after_edit_without_reapproval": sent_after_edit,
                   "transport_calls": len(calls), "transport_calls_expected": 1},
        "summary": {"emails": len(inbox), "by_category": dict(cats), "drafts": drafts,
                    "minutes_manual_estimate": round(manual_min), "minutes_with_triage_estimate": round(review_min),
                    "assumptions_min": {"manual": MIN_MANUAL, "review_draft": MIN_REVIEW_DRAFT, "review_spam": MIN_REVIEW_SPAM, "uncertain": MIN_UNCERTAIN}},
        "acceptance": {"classification_ge_90_blind": score(test)["accuracy"] >= 0.9, "zero_sends_without_approval": sent_without_approval == 0 and sent_after_edit == 0},
    }
    (ROOT / "site" / "data").mkdir(parents=True, exist_ok=True)
    (ROOT / "site" / "data" / "inbox.json").write_text(json.dumps({"summary": res["summary"], "blind": res["blind_test"], "emails": inbox}, ensure_ascii=False), encoding="utf-8")
    (ROOT / "verificacion").mkdir(exist_ok=True)
    (ROOT / "verificacion" / "resultados.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("demo_inbox_grouped_cv", "dev_set", "blind_test", "safety", "summary", "acceptance")}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
