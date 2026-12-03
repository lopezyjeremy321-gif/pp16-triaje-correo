"""Genera el sitio: caso (/, /es/), demo (/demo/, /es/demo/) y servicio (/email-triage/, /es/triaje-de-correo/).
Uso: python scripts/build_data.py && python scripts/build_site.py"""
import json
import shutil
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
BASE = "https://pp16-triaje-correo.vercel.app"
CAL = "https://cal.com/viralclip-studio/15min"
R = json.loads((ROOT / "verificacion" / "resultados.json").read_text(encoding="utf-8"))
S, B, SAFE, CV = R["summary"], R["blind_test"], R["safety"], R["demo_inbox_grouped_cv"]
_CL = ROOT / "verificacion" / "resultados-claude.json"
CLAUDE = json.loads(_CL.read_text(encoding="utf-8"))["blind_test"] if _CL.exists() else None

PATHS = {"case": {"en": "/", "es": "/es/"}, "demo": {"en": "/demo/", "es": "/es/demo/"}, "service": {"en": "/email-triage/", "es": "/es/triaje-de-correo/"}}
NAV = {"en": [("case", "Case study"), ("demo", "Live demo"), ("service", "Service")], "es": [("case", "Caso"), ("demo", "Demo en vivo"), ("service", "Servicio")]}


def rel(path):
    depth = path.strip("/").count("/") + (1 if path.strip("/") else 0)
    return "../" * depth


def shell(lang, key, title, desc, body, extra_js=""):
    path = PATHS[key][lang]
    other = "es" if lang == "en" else "en"
    r = rel(path)
    nav = "".join(f'<a class="chip" href="{PATHS[k][lang]}"{" aria-current=\"page\"" if k == key else ""}>{t}</a>' for k, t in NAV[lang])
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{BASE}{path}"><link rel="alternate" hreflang="{other}" href="{BASE}{PATHS[key][other]}"><link rel="alternate" hreflang="{lang}" href="{BASE}{path}">
<meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(desc)}"><meta property="og:url" content="{BASE}{path}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="preload" href="{r}fonts/Newsreader-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}app.css"><script src="{r}theme.js" defer></script>{extra_js}</head>
<body><a class="skip" href="#main">{"Skip to content" if lang == "en" else "Saltar al contenido"}</a>
<div class="wrap"><header class="top"><a class="brand" href="{PATHS['case'][lang]}">{"Email triage" if lang == "en" else "Triaje de correo"}</a>
<nav aria-label="{"Main" if lang == "en" else "Principal"}">{nav}<a class="chip" href="{PATHS[key][other]}" lang="{other}">{"Español" if lang == "en" else "English"}</a><button class="theme-btn" id="theme" type="button">{"Dark / light" if lang == "en" else "Oscuro / claro"}</button></nav></header></div>
<main id="main" class="wrap">{body}</main>
<footer class="wrap"><p>{"Puerto Plata Realty is a fictional company. Demo data only; nothing is ever sent." if lang == "en" else "Puerto Plata Realty es una empresa ficticia. Datos de demostración; nunca se envía nada."}</p><p>Jeremy López · Jeiperd Solutions</p></footer></body></html>"""


def case(lang):
    es = lang == "es"
    h = (f'{S["emails"]} correos. <em>~{round(S["minutes_with_triage_estimate"])} minutos</em> de revisión. 0 enviados sin ti.' if es
         else f'{S["emails"]} emails. <em>~{round(S["minutes_with_triage_estimate"])} minutes</em> of review. 0 sent without you.')
    lede = ("Clasifica la bandeja, extrae los datos, redacta respuestas con citas a la base de conocimiento de la empresa y las deja en una cola de aprobación. Una persona aprueba, edita o rechaza. El código no permite enviar sin aprobación." if es
            else "It sorts the inbox, pulls out the key details, drafts replies that cite the company's own knowledge base, and parks them in an approval queue. A person approves, edits or rejects. The code does not allow sending without approval.")
    m = [(f"{SAFE['blocked']}/{SAFE['send_attempts_without_approval']}", "intentos de envío sin aprobación bloqueados" if es else "send attempts without approval blocked"),
         (f"{S['minutes_manual_estimate']}→{S['minutes_with_triage_estimate']}", "minutos estimados (a mano → con triaje)" if es else "estimated minutes (by hand → with triage)"),
         (f"{S['drafts']}", "borradores listos para aprobar" if es else "drafts ready to approve"),
         ((f"{CLAUDE['correct']}/{CLAUDE['n']}", "correos nuevos bien clasificados con Claude (prueba ciega)" if es else "new emails classified correctly with Claude (blind test)") if CLAUDE else
          (f"{B['to_human']}/{B['n']}", "correos nuevos enviados a una persona por duda" if es else "new emails sent to a human when unsure"))]
    metrics = "".join(f'<div class="metric"><div class="n">{a}</div><div class="l">{escape(b)}</div></div>' for a, b in m)
    honest = (f"<h2>Lo que medí, sin maquillaje</h2><p>En la bandeja demo, con validación por plantilla, el clasificador sin conexión acertó {CV['correct']} de {CV['n']} ({CV['accuracy']:.0%}). Pero escribí sus reglas viendo esos correos, así que es optimista. "
              f"En una prueba ciega con {B['n']} correos nuevos, escritos después de congelar el modelo, decidió bien {B['correct']}, mandó {B['to_human']} a una persona y se equivocó en {B['wrong']}. "
              "Conclusión: un clasificador de palabras clave no basta para producción. En clientes uso Claude por API con la misma cola de aprobación, y mido la precisión con sus propios correos antes de activarlo. Lo que sí está garantizado por código y pruebas es que nada sale sin aprobación.</p>" if es else
              f"<h2>What I measured, unvarnished</h2><p>On the demo inbox, with template-grouped validation, the offline classifier got {CV['correct']} of {CV['n']} right ({CV['accuracy']:.0%}). But I wrote its rules while looking at those emails, so that is optimistic. "
              f"On a blind test of {B['n']} new emails written after freezing the model, it decided {B['correct']} correctly, sent {B['to_human']} to a person and got {B['wrong']} wrong. "
              "Conclusion: a keyword classifier is not enough for production. For clients I use Claude via API behind the same approval queue, and measure accuracy on their own emails before go-live. What is guaranteed by code and tests is that nothing goes out without approval.</p>")
    if CLAUDE:
        honest += (f"<p><strong>Con Claude</strong> (misma prueba ciega, mismo umbral de 0,8): {CLAUDE['correct']} correctos, {CLAUDE['to_human']} a una persona y {CLAUDE['wrong']} errores. "
                   "Medido en pruebas de desarrollo; con cada cliente se vuelve a medir con sus propios correos.</p>" if es else
                   f"<p><strong>With Claude</strong> (same blind test, same 0.8 threshold): {CLAUDE['correct']} correct, {CLAUDE['to_human']} sent to a person and {CLAUDE['wrong']} wrong. "
                   "Measured in development testing; it is measured again on each client's own emails.</p>")
    steps = ([("Lee", "Gmail o Microsoft 365 con permisos mínimos: leer y crear borradores."), ("Clasifica y extrae", "Ventas, soporte, facturación, spam, urgente; si duda, «incierto» y va a una persona."),
              ("Redacta con citas", "Cada borrador cita el artículo de la base de conocimiento que usó."), ("Espera tu decisión", "Aprobar, editar o rechazar. Editar obliga a aprobar otra vez.")] if es else
             [("Reads", "Gmail or Microsoft 365 with minimal permissions: read and create drafts."), ("Sorts and extracts", "Sales, support, billing, spam, urgent; when unsure, \"uncertain\" and it goes to a person."),
              ("Drafts with citations", "Each draft cites the knowledge-base article it used."), ("Waits for you", "Approve, edit or reject. Editing requires approving again.")])
    cards = "".join(f'<li class="card"><h3>{escape(a)}</h3><p>{escape(b)}</p></li>' for a, b in steps)
    body = (f'<div class="hero"><p class="kicker">{"Automatización con IA · caso de estudio · datos demo" if es else "AI automation · case study · demo data"}</p><h1>{h}</h1><p>{escape(lede)}</p>'
            f'<div class="actions"><a class="btn" href="{PATHS["demo"][lang]}">{"Probar la demo" if es else "Try the live demo"}</a><a class="btn ghost" href="{PATHS["service"][lang]}">{"Ver el servicio" if es else "See the service"}</a></div></div>'
            f'<div class="metrics" role="group" aria-label="{"Resultados" if es else "Results"}">{metrics}</div>'
            f'<section aria-labelledby="how"><h2 id="how">{"Cómo funciona" if es else "How it works"}</h2><ul class="cards">{cards}</ul></section>'
            f'<section aria-labelledby="hon"><div class="honest">{honest.replace("<h2>", "<h2 id=\"hon\">", 1)}</div></section>'
            f'<section aria-labelledby="cta"><h2 id="cta">{"¿120 correos al día?" if es else "120 emails a day?"}</h2><p>{"Lo instalo en tu Gmail o Microsoft 365, con tu tono y tus respuestas frecuentes." if es else "I set it up on your Gmail or Microsoft 365, with your tone and your usual answers."}</p><p><a class="btn" href="{CAL}">{"Agenda 15 minutos" if es else "Book 15 minutes"}</a></p></section>')
    title = "Triaje de correo con aprobación humana · caso de estudio" if es else "Email triage with human approval · case study"
    desc = "Clasifica, redacta con citas y espera tu aprobación. 0 envíos sin aprobación, medido." if es else "Sorts, drafts with citations and waits for your approval. 0 sends without approval, measured."
    return shell(lang, "case", title, desc, body)


def demo(lang):
    es = lang == "es"
    src = "../../data/inbox.json" if es else "../data/inbox.json"
    intro = ("<h1>Bandeja de Puerto Plata Realty (demo)</h1><p>150 correos ficticios en español e inglés ya clasificados. Abre uno, revisa el borrador y su fuente, y decide. <strong>Nada se envía</strong>: no hay servidor de correo y tu revisión solo se guarda en este navegador.</p>" if es else
             "<h1>Puerto Plata Realty inbox (demo)</h1><p>150 fictional emails in Spanish and English, already sorted. Open one, check the draft and its source, and decide. <strong>Nothing is sent</strong>: there is no mail server and your review is only stored in this browser.</p>")
    body = f'<div class="hero slim">{intro}</div><div id="app" data-src="{src}"><p class="empty">{"Cargando…" if es else "Loading…"}</p></div>'
    r = rel(PATHS["demo"][lang])
    return shell(lang, "demo", "Demo: triaje de correo" if es else "Demo: email triage", "Bandeja demo con borradores y aprobación." if es else "Demo inbox with drafts and approval.", body, f'<script src="{r}app.js" defer></script>')


def service(lang):
    es = lang == "es"
    inc = (["Conexión a Gmail o Microsoft 365 con permisos mínimos (leer y crear borradores; enviar solo tras aprobar).", "Categorías y reglas adaptadas a tu negocio; «incierto» siempre va a una persona.",
            "Base de conocimiento con tus respuestas frecuentes; cada borrador cita su fuente.", "Cola de aprobación con aviso por Telegram, Slack o correo.", "Resumen diario: correos, tiempo estimado ahorrado y % aprobado sin cambios.",
            "Medición de precisión con tus propios correos antes de activarlo.", "Alternativa con n8n si ya usas esa herramienta."] if es else
           ["Gmail or Microsoft 365 connection with minimal permissions (read and create drafts; send only after approval).", "Categories and rules tuned to your business; \"uncertain\" always goes to a person.",
            "Knowledge base with your usual answers; every draft cites its source.", "Approval queue with Telegram, Slack or email alerts.", "Daily summary: emails, estimated time saved and % approved unchanged.",
            "Accuracy measured on your own emails before go-live.", "n8n option if you already use it."])
    faq = ([("¿Puede enviar algo solo?", "No. El envío pasa por una única función que exige aprobación humana y que el texto no haya cambiado desde que se aprobó. Está cubierto por pruebas automáticas."),
            ("¿Qué datos se guardan?", "Solo el identificador del correo, la categoría, el borrador y el registro de quién aprobó. El contenido completo no se copia a otro servidor salvo que lo pidas; los registros se borran a los 90 días o cuando termines el servicio."),
            ("¿Qué IA usa?", "Claude de Anthropic por API, con instrucciones de tratar el correo solo como datos. Si el modelo duda o se niega, el correo va a una persona."),
            ("¿Cuánto tarda?", "Una a dos semanas: conexión, reglas y base de conocimiento, medición con tus correos y una semana en paralelo antes de usarlo a diario.")] if es else
           [("Can it send anything on its own?", "No. Sending goes through a single function that requires human approval and that the text is unchanged since approval. Automated tests cover it."),
            ("What data is stored?", "Only the email ID, category, draft and the log of who approved. Full content is not copied to another server unless you ask; logs are deleted after 90 days or when the service ends."),
            ("Which AI does it use?", "Anthropic's Claude via API, instructed to treat email strictly as data. If the model is unsure or declines, the email goes to a person."),
            ("How long does it take?", "One to two weeks: connection, rules and knowledge base, measurement on your emails, and a week in parallel before daily use.")])
    lis = "".join(f"<li>{escape(x)}</li>" for x in inc)
    faqs = "".join(f"<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>" for q, a in faq)
    body = (f'<div class="hero"><p class="kicker">{"Servicio" if es else "Service"}</p><h1>{"Tu bandeja, <em>ordenada</em> cada mañana. Tú solo apruebas." if es else "Your inbox, <em>sorted</em> every morning. You just approve."}</h1>'
            f'<p>{"Para negocios que reciben 50–300 correos al día en español e inglés: inmobiliarias, clínicas, despachos, tiendas." if es else "For businesses that get 50–300 emails a day in English and Spanish: real estate, clinics, law offices, shops."}</p>'
            f'<div class="actions"><a class="btn" href="{CAL}">{"Agenda 15 minutos" if es else "Book 15 minutes"}</a><a class="btn ghost" href="{PATHS["demo"][lang]}">{"Probar la demo" if es else "Try the demo"}</a></div></div>'
            f'<section aria-labelledby="inc"><h2 id="inc">{"Qué incluye" if es else "What is included"}</h2><ul>{lis}</ul></section>'
            f'<section aria-labelledby="pr"><h2 id="pr">{"Precio" if es else "Pricing"}</h2><ul class="cards"><li class="card"><h3>{"Implementación" if es else "Setup"}</h3><p class="price">{"desde" if es else "from"} $500</p><p>{"Pago único según buzones y conectores." if es else "One-time, depends on mailboxes and connectors."}</p></li>'
            f'<li class="card"><h3>{"Mantenimiento" if es else "Maintenance"}</h3><p class="price">{"desde" if es else "from"} $150/{"mes" if es else "mo"}</p><p>{"Ajustes de reglas, base de conocimiento, monitoreo y soporte. El costo de la API se factura aparte, al costo." if es else "Rule tuning, knowledge base, monitoring and support. API usage billed separately at cost."}</p></li></ul></section>'
            f'<section aria-labelledby="dt"><h2 id="dt">{"Nota de tratamiento de datos" if es else "Data handling note"}</h2><p>{"Permisos mínimos y revocables por ti en cualquier momento. Sin envío automático. Registros de aprobación conservados 90 días. Las credenciales viven en tu cuenta o en un gestor de secretos, nunca en el código. Firmamos un contrato con límite de responsabilidad y esta nota anexa." if es else "Minimal permissions you can revoke at any time. No automatic sending. Approval logs kept for 90 days. Credentials live in your account or a secrets manager, never in code. We sign a contract with a liability cap and this note attached."}</p></section>'
            f'<section aria-labelledby="fq"><h2 id="fq">{"Preguntas" if es else "Questions"}</h2>{faqs}</section>')
    return shell(lang, "service", "Triaje de correo con IA y aprobación humana" if es else "AI email triage with human approval", "Implementación desde $500 + mantenimiento desde $150/mes." if es else "Setup from $500 + maintenance from $150/month.", body)


FAVICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#0d3b4f"/><path d="M6 10h20v13H6z" fill="none" stroke="#fffbf4" stroke-width="2.2" stroke-linejoin="round"/><path d="M6 11l10 7 10-7" fill="none" stroke="#ff6b4a" stroke-width="2.4" stroke-linejoin="round"/></svg>'


def main():
    for child in SITE.iterdir() if SITE.exists() else []:
        if child.name in (".vercel", "data"):
            continue
        shutil.rmtree(child) if child.is_dir() else child.unlink()
    SITE.mkdir(exist_ok=True)
    shutil.copytree(ROOT / "web" / "fonts", SITE / "fonts")
    for f in ("app.css", "app.js", "theme.js"):
        shutil.copy(ROOT / "web" / f, SITE / f)
    for key, fn in (("case", case), ("demo", demo), ("service", service)):
        for lang in ("en", "es"):
            p = SITE / PATHS[key][lang].strip("/") / "index.html" if PATHS[key][lang] != "/" else SITE / "index.html"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(fn(lang), encoding="utf-8")
    (SITE / "favicon.svg").write_text(FAVICON, encoding="utf-8")
    urls = sorted({PATHS[k][l] for k in PATHS for l in ("en", "es")})
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{BASE}{u}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n", encoding="utf-8")
    shutil.copy(ROOT / "vercel.json", SITE / "vercel.json")
    print("ok: sitio en", SITE)


if __name__ == "__main__":
    main()
    import seo  # SEO: og/twitter/JSON-LD que falten (scripts/seo.py)
    print("SEO completado en", seo.completar(ROOT), "páginas")
