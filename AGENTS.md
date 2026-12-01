# AGENTS.md · PP16 Triaje de correo con aprobación humana

## Comandos
Python: `D:\ClaudeBrain\Videos\Hacer Dinero Digital\proyectos\jeiperd-core\.venv\Scripts\python.exe`

| Qué | Comando |
|---|---|
| Datos + métricas | `python scripts/build_data.py` → `site/data/inbox.json`, `verificacion/resultados.json` |
| Sitio | `python scripts/build_site.py` |
| Pruebas | `python -m unittest discover -s tests -t .` |
| Desplegar | `git push` a `main` (Vercel `pp16-triaje-correo`, Root Directory `site`) |

Puertos de este proyecto: 4320–4329.

## Reglas
- **Nada se envía sin aprobación.** Toda salida pasa por `triage/outbox.Outbox.send()`. No agregar otra ruta de envío; `tests/test_outbox.py` debe seguir pasando.
- `triage/blind2.py` es la prueba ciega: **no se ajusta nada mirando sus resultados**. Si se cambia el modelo, se escribe una prueba ciega nueva.
- Datos del demo ficticios; en clientes: consentimiento, permisos mínimos, credenciales en su cuenta o gestor de secretos, nunca en el repo.
- `triage/llm.py` usa el SDK oficial de Anthropic; correr la evaluación con Claude cuesta dinero: pedir aprobación a Jeremy antes.
- Tokens en 3 capas en `web/app.css`; sin scripts ni estilos en línea (CSP).
- Tipografías OFL locales: Newsreader + Figtree + JetBrains Mono.
