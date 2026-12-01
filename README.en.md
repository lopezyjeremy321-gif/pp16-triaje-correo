# Email triage with human approval (PP16) · nothing goes out without you

Sorts the inbox (sales, support, billing, spam, urgent; "uncertain" when unsure), extracts key details, drafts replies that cite the company's knowledge base, and parks them in an **approval queue**. A person approves, edits or rejects. **The code does not allow sending without approval**, and tests verify it.

Live demo: https://pp16-triaje-correo.vercel.app/demo/ · case study: https://pp16-triaje-correo.vercel.app/ · service: https://pp16-triaje-correo.vercel.app/email-triage/

**Persona:** a real-estate agency owner getting 120 emails a day in English and Spanish.

## Measured (`verificacion/resultados.json`)
| Check | Result |
|---|---|
| Send attempts without approval | 115/115 blocked; 0 sent |
| Demo inbox (150, template-grouped CV) | 96% (optimistic: rules written while looking at these templates) |
| **Blind test (30 new emails, measured once) · offline classifier** | **7 correct, 21 sent to a human, 2 wrong** |
| **Blind test · Claude Opus 5.5** (same prompt and threshold) | **30 correct, 0 to a human, 0 wrong** (min confidence 0.85) |
| Accessibility (axe, 6 pages, light and dark) | 0 violations |
| Unit tests | 19/19 |

The ≥90% classification target is **not met** by the offline classifier on new emails. Client installs use `triage/llm.py` (Claude via API, structured output, "uncertain" when unsure or declined) and accuracy is measured on the client's own emails before go-live. The approval queue is the guarantee.

```
pip install -r requirements.txt
python scripts/build_data.py && python scripts/build_site.py
python -m unittest discover -s tests -t .
```

Author: Jeremy López · Jeiperd Solutions · Español: [README.md](README.md) · MIT License
