"""150 correos ficticios de "Puerto Plata Realty (demo)" en español e inglés.
5 categorías × 2 idiomas × 3 plantillas × 5 variantes. Cada correo guarda su plantilla (template_id)
para evaluar el clasificador con plantillas que no vio al entrenar (validación por grupos).
Todo es inventado: nombres, teléfonos (rango 555), referencias y montos."""
from __future__ import annotations

import random
from dataclasses import asdict, dataclass

CATEGORIES = ["ventas", "soporte", "facturacion", "spam", "urgente"]

NAMES_ES = ["María Fernández", "José Almonte", "Carmen Rosario", "Luis Peralta", "Ana Durán", "Rafael Batista", "Yolanda Cruz", "Pedro Jiménez", "Lucía Méndez", "Manuel Taveras"]
NAMES_EN = ["Emily Carter", "James Walsh", "Sarah Kim", "Michael O'Neil", "Laura Bennett", "David Novak", "Rachel Moore", "Tom Fischer", "Hannah Lee", "Chris Duval"]
PLACES = ["Cofresí", "Costambar", "Playa Dorada", "Sosúa", "Cabarete", "Torre Alta", "Malecón", "Los Mameyes"]
REFS = ["PPR-1042", "PPR-1187", "PPR-2033", "PPR-2210", "PPR-3105", "PPR-3398", "PPR-4120", "PPR-4476"]
DAYS_ES = ["el lunes", "el martes por la tarde", "el miércoles", "este jueves", "el viernes en la mañana", "el sábado"]
DAYS_EN = ["on Monday", "Tuesday afternoon", "on Wednesday", "this Thursday", "Friday morning", "on Saturday"]

GREET_ES = ["Hola,", "Buenas tardes,", "Saludos,", "Buen día,", "Estimados:"]
GREET_EN = ["Hi,", "Hello,", "Good afternoon,", "Hi there,", "Dear team,"]
CLOSE_ES = ["Gracias.", "Quedo atento.", "Saludos cordiales.", "Muchas gracias de antemano.", "Un saludo."]
CLOSE_EN = ["Thanks.", "Best regards,", "Thank you in advance.", "Kind regards,", "Cheers,"]

T = {
    ("ventas", "es"): [
        ("Consulta sobre {ref}", "Vi el apartamento {ref} en {place} y me interesa. ¿Sigue disponible? ¿Cuál es el precio final y si aceptan financiamiento? {extra}"),
        ("Visita a la villa de {place}", "Me gustaría agendar una visita a la propiedad de {place} {day}. Somos una pareja buscando casa para vivir todo el año. {extra}"),
        ("Busco alquiler en {place}", "Estoy buscando un apartamento de dos habitaciones para alquilar en {place}, presupuesto de unos US${amount} al mes. ¿Qué opciones tienen? {extra}"),
    ],
    ("ventas", "en"): [
        ("Question about listing {ref}", "I saw listing {ref} in {place} and I'm interested. Is it still available, and what is the asking price? Do you work with buyers from the US? {extra}"),
        ("Viewing request - {place}", "We'd like to schedule a viewing of the condo in {place} {day}. We are planning to retire in the area. {extra}"),
        ("Looking for a rental in {place}", "I'm looking for a two-bedroom rental in {place} for six months, budget around US${amount} per month. What do you have? {extra}"),
    ],
    ("soporte", "es"): [
        ("Documentos del contrato", "Ya firmé el contrato de alquiler de {ref} pero no me ha llegado la copia ni el inventario. ¿Me los pueden reenviar? {extra}"),
        ("El aire acondicionado no enfría", "Soy inquilino en {place} ({ref}). El aire acondicionado de la habitación principal no enfría bien desde hace unos días. ¿Pueden mandar a un técnico? {extra}"),
        ("Cambio de fecha de entrega", "Necesito mover la entrega de llaves de {ref} para {day}. ¿Es posible? {extra}"),
    ],
    ("soporte", "en"): [
        ("Lease documents", "I signed the lease for {ref} last week but haven't received my copy or the move-in inventory. Could you resend them? {extra}"),
        ("Pool maintenance at {place}", "I'm a tenant at {place} ({ref}). The pool hasn't been cleaned in two weeks. Can you schedule maintenance? {extra}"),
        ("Change key handover date", "Could we move the key handover for {ref} to {day}? My flight changed. {extra}"),
    ],
    ("facturacion", "es"): [
        ("Factura {inv}", "Adjunto la factura {inv} por US${amount} correspondiente a la comisión de gestión de este mes. Fecha de vencimiento: 30 días. {extra}"),
        ("Pago del alquiler de {ref}", "Hice la transferencia de US${amount} del alquiler de {ref}. ¿Me pueden confirmar si la recibieron y enviarme el recibo? {extra}"),
        ("Cobro duplicado", "En mi estado de cuenta aparece dos veces el cargo de US${amount} de la cuota de mantenimiento de {ref}. Necesito que revisen y me devuelvan uno. {extra}"),
    ],
    ("facturacion", "en"): [
        ("Invoice {inv}", "Please find attached invoice {inv} for US${amount} for the property management fee. Payment terms: net 30. {extra}"),
        ("Rent payment for {ref}", "I sent the US${amount} rent payment for {ref} by wire. Can you confirm you received it and send a receipt? {extra}"),
        ("Double charge on my account", "My statement shows the US${amount} HOA fee for {ref} charged twice. Please check and refund one of them. {extra}"),
    ],
    ("spam", "es"): [
        ("¡Gana dinero desde casa!", "Descubre el método secreto para ganar US$5.000 a la semana sin experiencia. Haz clic aquí y regístrate gratis hoy mismo. Oferta limitada. {extra}"),
        ("Posicionamiento SEO garantizado", "Le garantizamos el primer lugar en Google en 7 días. Paquetes desde US$99. Responda con SÍ para recibir la propuesta. {extra}"),
        ("Su cuenta será suspendida", "Detectamos actividad inusual. Verifique su contraseña en el siguiente enlace en menos de 24 horas o su cuenta será cerrada. {extra}"),
    ],
    ("spam", "en"): [
        ("You have won a $1,000 gift card", "Congratulations! You were selected to receive a $1,000 gift card. Click the link to claim your prize before it expires. {extra}"),
        ("Rank #1 on Google guaranteed", "We guarantee first-page rankings in 7 days. Packages from $99. Reply YES to get our offer and a free audit. {extra}"),
        ("Action required: verify your password", "Unusual sign-in activity was detected. Verify your password within 24 hours using the link below or your mailbox will be locked. {extra}"),
    ],
    ("urgente", "es"): [
        ("URGENTE: fuga de agua en {ref}", "Hay una fuga de agua grande en el baño de {ref} en {place} y está entrando agua a la sala. Necesitamos a alguien ya, por favor. {extra}"),
        ("Me quedé fuera de la casa", "Estoy fuera de la villa de {place} ({ref}), la cerradura electrónica no abre y tengo a mis hijos conmigo. Por favor llamen al 809-555-{phone} lo antes posible. {extra}"),
        ("Plazo vence hoy - cierre {ref}", "El notario necesita hoy antes de las 5 p. m. los documentos firmados del cierre de {ref} o se pierde la fecha. ¿Quién me ayuda? {extra}"),
    ],
    ("urgente", "en"): [
        ("URGENT: water leak at {ref}", "There is a major water leak in the bathroom at {ref} in {place} and water is reaching the living room. We need someone right now, please. {extra}"),
        ("Locked out of the villa", "We are locked out of the villa in {place} ({ref}); the smart lock won't open and I have my kids with me. Please call 809-555-{phone} as soon as possible. {extra}"),
        ("Closing deadline today - {ref}", "The notary needs the signed closing documents for {ref} today before 5 pm or we lose the date. Who can help me? {extra}"),
    ],
}

EXTRA = {
    "es": ["", "", "Mi número es 809-555-{phone}.", "Pueden escribirme por aquí o por WhatsApp.", "Estoy disponible toda la semana.", "Les escribo desde Santiago."],
    "en": ["", "", "My number is +1 305-555-{phone}.", "Email is best, I'm in a different time zone.", "I'm available all week.", "Writing from Toronto."],
}


@dataclass
class Email:
    id: str
    lang: str
    sender: str
    sender_email: str
    subject: str
    body: str
    label: str
    template_id: str


def _slug(name: str) -> str:
    import unicodedata
    plain = "".join(c for c in unicodedata.normalize("NFKD", name.lower()) if not unicodedata.combining(c))
    return "".join(c for c in plain.replace(" ", ".") if c.isascii() and (c.isalnum() or c == "."))


def generate(seed: int = 7) -> list[Email]:
    rnd = random.Random(seed)
    out: list[Email] = []
    n = 0
    for (cat, lang), templates in T.items():
        for ti, (subj, body) in enumerate(templates):
            for _ in range(5):
                n += 1
                name = rnd.choice(NAMES_ES if lang == "es" else NAMES_EN)
                slots = {"ref": rnd.choice(REFS), "place": rnd.choice(PLACES), "amount": f"{rnd.choice([650, 900, 1200, 1450, 2300, 3800, 450, 780]):,}",
                         "inv": f"INV-2026-{rnd.randint(100, 999)}", "day": rnd.choice(DAYS_ES if lang == "es" else DAYS_EN), "phone": f"{rnd.randint(1000, 9999)}"}
                slots["extra"] = rnd.choice(EXTRA[lang]).format(**slots)
                greet = rnd.choice(GREET_ES if lang == "es" else GREET_EN)
                close = rnd.choice(CLOSE_ES if lang == "es" else CLOSE_EN)
                text = f"{greet}\n\n{body.format(**slots).strip()}\n\n{close}\n{name}"
                domain = "promo-mail.biz" if cat == "spam" else rnd.choice(["gmail.com", "outlook.com", "yahoo.com", "icloud.com"])
                sender = ("Ofertas Express" if lang == "es" else "Prize Center") if cat == "spam" else name
                out.append(Email(id=f"m{n:03d}", lang=lang, sender=sender, sender_email=f"{_slug(sender)}@{domain}",
                                 subject=subj.format(**slots), body=text, label=cat, template_id=f"{cat}-{lang}-{ti}"))
    rnd.shuffle(out)
    return out


def as_dicts(emails: list[Email]) -> list[dict]:
    return [asdict(e) for e in emails]
