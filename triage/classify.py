"""Clasificador Naive Bayes multinomial (unigramas + bigramas), en Python puro.
Si la probabilidad de la mejor categoría no supera el umbral, devuelve "incierto" y el correo va a revisión humana sin borrador."""
from __future__ import annotations

import math
import re
import unicodedata
from collections import Counter, defaultdict

UNCERTAIN = "incierto"
THRESHOLD = 0.80
ES_STOP = {"el", "la", "los", "las", "de", "del", "y", "que", "en", "con", "por", "para", "una", "un", "se", "me", "mi", "es", "al", "lo", "su", "si", "hay", "estoy", "ya", "pero"}
EN_STOP = {"the", "and", "of", "to", "in", "with", "for", "is", "a", "an", "my", "i", "we", "you", "it", "on", "at", "be", "are", "this", "can", "your", "our", "or", "have"}


def normalize(text: str) -> str:
    text = unicodedata.normalize("NFKD", text.lower())
    return "".join(c for c in text if not unicodedata.combining(c))


# Léxico del sector (inmobiliaria), escrito una vez por cliente. Se combina con el modelo aprendido.
LEXICON = {
    "ventas": ["disponible", "available", "precio", "price", "visita", "viewing", "agendar", "schedule", "alquilar", "rental", "busco", "looking for",
               "interesa", "interested", "comprar", "buy", "buying", "financiamiento", "financing", "presupuesto", "budget", "opciones", "listing", "retire",
               "venta", "for sale", "invertir", "inversion", "invest", "investment", "rentar", "airbnb", "lote", "lots", "terreno", "solar", "land",
               "cuanto", "how much", "cost", "cuesta", "piden", "asking", "negociar", "negotiable", "amueblado", "furnished", "ensenar", "mostrar",
               "could see", "show us", "recomiendan", "recommend", "occupancy", "ocupacion", "vista al mar", "ocean view", "beachfront", "frente al mar"],
    "soporte": ["inquilino", "tenant", "tecnico", "maintenance", "mantenimiento", "contrato", "lease", "documentos", "documents", "llaves", "key",
                "reenviar", "resend", "copia", "copy", "inventario", "inventory", "no enfria", "cleaned", "entrega", "handover", "mover", "move",
                "nevera", "fridge", "refrigerator", "lavadora", "washer", "washing", "secadora", "dryer", "wifi", "internet", "ruido", "noise",
                "gotea", "drip", "reparar", "repair", "arreglar", "fix", "take a look", "parqueo", "parking", "renovar", "renew", "renovacion", "renewal",
                "extender", "extend", "quedarme", "stay", "arrendamiento", "unit", "unidad", "no funciona", "not working", "doesn't work", "sort it out"],
    "facturacion": ["factura", "invoice", "pago", "payment", "transferencia", "wire", "recibo", "receipt", "cargo", "charge", "cobro", "refund",
                    "devuelvan", "estado de cuenta", "statement", "comision", "fee", "vencimiento", "net 0", "cuota", "comprobante", "rnc", "ncf",
                    "deposito de garantia", "security deposit", "deposit back", "devuelto el deposito", "monto", "amount", "cobraron", "billed", "billing",
                    "mensualidad", "pague", "paid", "dolares", "tax", "accountant", "contador", "corrijan", "correct it", "reembolso", "balance"],
    "spam": ["haz clic", "click", "gana", "won", "prize", "premio", "garantiza", "guarantee", "gift card", "contrasena", "password", "suspendida",
             "verifique", "verify", "gratis", "free", "oferta limitada", "registrate", "seo", "google", "prestamo", "prestamos", "loan", "pre-approved",
             "aprobados", "no credit check", "sin revisar", "crucero", "cruise", "seleccionado", "elegido", "selected", "base de", "list of", "correos de",
             "emails", "precio especial", "special price", "this week only", "esta semana", "parcel", "paquete", "redelivery", "enlace", "the link",
             "conteste", "reply now", "funds today", "le depositamos", "impuestos en el enlace"],
    "urgente": ["urgente", "urgent", "fuga", "leak", "fuera de", "locked out", "cerradura", "lock", "hoy", "today", "ya", "right now", "lo antes posible",
                "as soon as possible", "plazo", "deadline", "se pierde", "lose", "ninos", "kids", "emergencia", "emergency", "quemado", "burning",
                "humo", "smoke", "fuego", "fire", "gas", "robo", "robaron", "entraron", "broke into", "break-in", "policia", "police", "rota", "smashed",
                "ahora mismo", "immediately", "mediodia", "noon", "rapido", "quickly", "se cae", "falls through", "inundacion", "flood", "herido",
                "injured", "se fue la luz", "power went out", "que hacemos", "what should we do"],
}
LEX_WEIGHT = 2.0
NB_SCALE = 10.0  # el modelo usa el promedio por palabra (normalizado por longitud) × esta escala


def lexicon_hits(text: str) -> dict[str, int]:
    t = " " + re.sub(r"\d", "0", normalize(text)) + " "
    return {c: sum(1 for k in kws if re.search(r"(?<![a-z])" + re.escape(k) + r"(?![a-z])", t)) for c, kws in LEXICON.items()}


SLOT = re.compile(r"ppr-\d+|inv-\d+-\d+")


def tokens(text: str) -> list[str]:
    from .dataset import PLACES
    t = SLOT.sub(" ", normalize(text))
    for p in PLACES:
        t = t.replace(normalize(p), " ")
    words = [w for w in re.findall(r"[a-z0-9$]+", t) if w not in ES_STOP and w not in EN_STOP and len(w) > 1 and not w.isdigit()]
    words = [re.sub(r"\d", "0", w) for w in words]
    return words + [f"{a}_{b}" for a, b in zip(words, words[1:])]


def detect_lang(text: str) -> str:
    ws = re.findall(r"[a-záéíóúñ]+", text.lower())
    es = sum(w in ES_STOP for w in ws)
    en = sum(w in EN_STOP for w in ws)
    return "es" if es >= en else "en"


class NaiveBayes:
    def __init__(self, alpha: float = 0.5):
        self.alpha = alpha
        self.counts: dict[str, Counter] = defaultdict(Counter)
        self.docs: Counter = Counter()
        self.vocab: set[str] = set()

    def fit(self, texts: list[str], labels: list[str]) -> "NaiveBayes":
        for t, y in zip(texts, labels):
            toks = tokens(t)
            self.counts[y].update(toks)
            self.docs[y] += 1
            self.vocab.update(toks)
        self.totals = {y: sum(c.values()) for y, c in self.counts.items()}
        return self

    def proba(self, text: str) -> dict[str, float]:
        toks = tokens(text)
        n_docs = sum(self.docs.values())
        v = len(self.vocab)
        logp = {}
        for y in self.docs:
            denom = self.totals[y] + self.alpha * v
            ll = sum(math.log((self.counts[y][t] + self.alpha) / denom) for t in toks) / max(1, len(toks))
            logp[y] = math.log(self.docs[y] / n_docs) + NB_SCALE * ll
        hits = lexicon_hits(text)
        for y in logp:
            logp[y] += LEX_WEIGHT * hits.get(y, 0)
        m = max(logp.values())
        ex = {y: math.exp(lp - m) for y, lp in logp.items()}
        s = sum(ex.values())
        return {y: e / s for y, e in ex.items()}

    def predict(self, text: str, threshold: float = THRESHOLD) -> tuple[str, float]:
        p = self.proba(text)
        best = max(p, key=p.get)
        return (best if p[best] >= threshold else UNCERTAIN), round(p[best], 4)


def grouped_cv(emails: list[dict], threshold: float = THRESHOLD) -> list[dict]:
    """Predicción de cada correo con un modelo entrenado SIN su plantilla (leave-one-template-out)."""
    out = []
    groups = sorted({e["template_id"] for e in emails})
    for g in groups:
        train = [e for e in emails if e["template_id"] != g]
        model = NaiveBayes().fit([e["subject"] + "\n" + e["body"] for e in train], [e["label"] for e in train])
        for e in (x for x in emails if x["template_id"] == g):
            pred, conf = model.predict(e["subject"] + "\n" + e["body"], threshold)
            out.append({"id": e["id"], "pred": pred, "confidence": conf})
    return out
