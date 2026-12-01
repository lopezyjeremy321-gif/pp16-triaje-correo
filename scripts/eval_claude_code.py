"""SOLO PRUEBAS: mide la clasificación de Claude sobre la prueba ciega usando Claude Code (`claude -p`)
con la suscripción del desarrollador. Mismo prompt de sistema y misma estructura de salida que triage/llm.py.
El producto para clientes usa la API oficial (triage/llm.py); esto no se usa en producción.

Aislamiento: sin herramientas (--tools ""), sin MCP (--strict-mcp-config), sin guardar sesión, y ejecutado
desde una carpeta temporal vacía para que el modelo no pueda leer las etiquetas del repo.
Uso: python scripts/eval_claude_code.py [--n 1]"""
import json
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from triage import llm  # noqa: E402
from triage.blind2 import TEST  # noqa: E402
from triage.classify import UNCERTAIN  # noqa: E402

SCHEMA = json.dumps(llm.Triage.model_json_schema())
CLAUDE = shutil.which("claude.cmd") or shutil.which("claude")


def ask(subject: str, body: str, cwd: str) -> dict:
    cmd = [CLAUDE, "-p", "--model", llm.MODEL, "--effort", "low", "--tools", "", "--strict-mcp-config",
           "--no-session-persistence", "--system-prompt", llm.SYSTEM, "--json-schema", SCHEMA, "--output-format", "json"]
    prompt = f"<email>\nSubject: {subject}\n\n{body}\n</email>"
    out = subprocess.run(cmd, input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=cwd, timeout=300)
    if out.returncode != 0:
        raise RuntimeError(out.stderr.strip()[:300] or out.stdout.strip()[:300])
    return json.loads(out.stdout)


def parse(resp: dict) -> tuple[str, float, str]:
    data = resp.get("structured_output")
    if data is None:
        try:
            data = json.loads(resp.get("result", ""))
        except (TypeError, json.JSONDecodeError):
            return UNCERTAIN, 0.0, "unparseable: sent to a human"
    t = llm.Triage.model_validate(data)
    return (t.category if t.confidence >= 0.8 else UNCERTAIN), round(t.confidence, 4), t.reason


def main():
    n = int(sys.argv[sys.argv.index("--n") + 1]) if "--n" in sys.argv else len(TEST)
    rows, t0 = [], time.time()
    with tempfile.TemporaryDirectory() as empty:
        for i, (lang, label, subject, body) in enumerate(TEST[:n], 1):
            try:
                resp = ask(subject, body, empty)
                pred, conf, reason = parse(resp)
                model_used = ",".join((resp.get("modelUsage") or {}).keys()) or llm.MODEL
            except Exception as exc:  # cualquier fallo -> a una persona, y se registra
                pred, conf, reason, model_used = UNCERTAIN, 0.0, f"error: {str(exc)[:120]}", ""
            rows.append({"lang": lang, "label": label, "pred": pred, "confidence": conf, "reason": reason, "subject": subject, "model": model_used})
            print(f"{i:2d}/{n} {label:12s} -> {pred:12s} {conf:.2f}  {subject}", flush=True)
    ok = sum(r["label"] == r["pred"] for r in rows)
    unc = sum(r["pred"] == UNCERTAIN for r in rows)
    res = {"method": "Claude Code headless (claude -p), developer subscription, tests only", "model": llm.MODEL, "effort": "low", "threshold": 0.8,
           "seconds": round(time.time() - t0, 1),
           "blind_test": {"n": len(rows), "correct": ok, "to_human": unc, "wrong": len(rows) - ok - unc,
                          "accuracy": round(ok / len(rows), 3), "precision_when_decided": round(ok / max(1, len(rows) - unc), 3)},
           "rows": rows}
    if n == len(TEST):
        (ROOT / "verificacion" / "resultados-claude.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(res["blind_test"], indent=1))


if __name__ == "__main__":
    main()
