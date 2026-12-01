"""Extracción de datos clave con expresiones regulares (sin IA): referencia, montos, teléfonos, facturas, fechas."""
import re

PATTERNS = {
    "property_ref": re.compile(r"\bPPR-\d{4}\b"),
    "invoice": re.compile(r"\bINV-\d{4}-\d{3}\b"),
    "amount": re.compile(r"(?:US\$|\$)\s?\d[\d,.]*"),
    "phone": re.compile(r"(?:\+1\s?)?\b\d{3}-555-\d{4}\b"),
    "when": re.compile(r"\b(?:el |este |on |this )?(?:lunes|martes|miércoles|jueves|viernes|sábado|domingo|monday|tuesday|wednesday|thursday|friday|saturday|sunday)(?: (?:por la |en la )?(?:mañana|tarde|morning|afternoon))?\b", re.I),
}


def extract(text: str) -> dict[str, list[str]]:
    out = {}
    for key, rx in PATTERNS.items():
        found = list(dict.fromkeys(m.group(0).strip() for m in rx.finditer(text)))
        if found:
            out[key] = found
    return out
