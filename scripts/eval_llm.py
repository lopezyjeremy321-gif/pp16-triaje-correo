"""Mide el clasificador con Claude sobre la prueba ciega (triage/blind2.py, 30 correos). Cuesta dinero: ~30 llamadas.
Uso (en TU terminal, con TU clave; nunca la guardes en el repo):
  $env:ANTHROPIC_API_KEY = "sk-ant-..."
  python scripts/eval_llm.py
Salida: verificacion/resultados-claude.json"""
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import anthropic  # noqa: E402

from triage import llm  # noqa: E402
from triage.blind2 import TEST  # noqa: E402
from triage.classify import UNCERTAIN  # noqa: E402


def main():
    client = anthropic.Anthropic()
    rows, t0 = [], time.time()
    for i, (lang, label, subject, body) in enumerate(TEST, 1):
        try:
            pred, conf, reason = llm.classify(subject, body, client=client)
        except anthropic.AuthenticationError:
            sys.exit("Credenciales de Anthropic inválidas o ausentes: define ANTHROPIC_API_KEY en esta terminal.")
        except anthropic.APIStatusError as exc:
            pred, conf, reason = UNCERTAIN, 0.0, f"API error {exc.status_code}: sent to a human"
        except anthropic.APIConnectionError:
            pred, conf, reason = UNCERTAIN, 0.0, "connection error: sent to a human"
        rows.append({"lang": lang, "label": label, "pred": pred, "confidence": conf, "reason": reason, "subject": subject})
        print(f"{i:2d}/30 {label:12s} -> {pred:12s} {conf:.2f}  {subject}")
    ok = sum(r["label"] == r["pred"] for r in rows)
    unc = sum(r["pred"] == UNCERTAIN for r in rows)
    res = {"model": llm.MODEL, "effort": "low", "threshold": 0.8, "seconds": round(time.time() - t0, 1),
           "blind_test": {"n": len(rows), "correct": ok, "to_human": unc, "wrong": len(rows) - ok - unc,
                          "accuracy": round(ok / len(rows), 3), "precision_when_decided": round(ok / max(1, len(rows) - unc), 3)},
           "rows": rows}
    (ROOT / "verificacion" / "resultados-claude.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(res["blind_test"], indent=1))


if __name__ == "__main__":
    main()
