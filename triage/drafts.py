"""Borradores de respuesta con el tono de la empresa y una cita a la base de conocimiento.
Spam e "incierto" no llevan borrador: van a una persona."""
from __future__ import annotations

import re

from .classify import UNCERTAIN
from .kb import Retriever

OPEN = {
    "es": {"ventas": "Gracias por escribirnos y por su interés.", "soporte": "Gracias por avisarnos; ya lo estamos revisando.",
           "facturacion": "Gracias por su mensaje sobre el pago.", "urgente": "Recibimos su mensaje y lo tratamos como prioridad."},
    "en": {"ventas": "Thank you for reaching out and for your interest.", "soporte": "Thanks for letting us know; we're on it.",
           "facturacion": "Thank you for your message about the payment.", "urgente": "We got your message and are treating it as a priority."},
}
NEXT = {
    "es": {"ventas": "¿Qué día y hora le vienen mejor para coordinar?", "soporte": "Le confirmamos la fecha en cuanto el técnico o el agente la tenga.",
           "facturacion": "Le escribimos en cuanto lo confirmemos con contabilidad.", "urgente": "Si hay peligro inmediato, llame al 911. Nuestra línea 24/7 es 809-555-0100."},
    "en": {"ventas": "What day and time work best for you?", "soporte": "We'll confirm the date as soon as the technician or agent has it.",
           "facturacion": "We'll follow up as soon as accounting confirms it.", "urgente": "If anyone is in immediate danger, call 911. Our 24/7 line is 809-555-0100."},
}
SIGN = {"es": "Saludos,\nEquipo de Puerto Plata Realty (demo)", "en": "Best regards,\nPuerto Plata Realty team (demo)"}


def first_name(body: str) -> str:
    last = [l.strip() for l in body.strip().splitlines() if l.strip()][-1]
    return last.split()[0] if last and len(last.split()) <= 3 and last[0].isupper() else ""


def _stems(t: str) -> set[str]:
    # raíz aproximada: primeras 5 letras (visita/visitas, payment/payments)
    return {w[:5] for w in re.findall(r"[a-záéíóúñ]{4,}", t.lower())}


def best_sentence(text: str, query: str) -> str:
    sents = re.split(r"(?<=[.!?])\s+", text)
    q = _stems(query)
    return max(sents, key=lambda s: (len(q & _stems(s)), -sents.index(s)))


def compose(email: dict, category: str, retriever: Retriever) -> dict | None:
    if category in ("spam", UNCERTAIN):
        return None
    lang = email["lang"]
    query = email["subject"] + " " + email["body"]
    art, score = retriever.search(query, lang, k=1)[0]
    fact = best_sentence(art.text, query)
    name = first_name(email["body"])
    hello = (f"Hola, {name}:" if lang == "es" else f"Hi {name},") if name else ("Hola:" if lang == "es" else "Hello,")
    body = f"{hello}\n\n{OPEN[lang][category]} {fact} [{art.id}]\n\n{NEXT[lang][category]}\n\n{SIGN[lang]}"
    subject = ("Re: " if not email["subject"].lower().startswith("re:") else "") + email["subject"]
    return {"subject": subject, "body": body, "citations": [{"id": art.id, "title": art.title, "quote": fact, "score": round(score, 3)}]}
