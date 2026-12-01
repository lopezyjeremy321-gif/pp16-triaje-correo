"""Conector Gmail (instalaciones de clientes). Permisos mínimos:
  gmail.readonly -> leer la bandeja;  gmail.compose -> crear borradores y enviarlos.
El envío solo ocurre a través de outbox.Outbox, que exige aprobación humana.
El token OAuth lo obtiene el cliente con su propia cuenta; nunca se guarda en el repo."""
from __future__ import annotations

import base64
from email.message import EmailMessage

import httpx

API = "https://gmail.googleapis.com/gmail/v1/users/me"
SCOPES = ["https://www.googleapis.com/auth/gmail.readonly", "https://www.googleapis.com/auth/gmail.compose"]


def _client(token: str, transport: httpx.BaseTransport | None = None) -> httpx.Client:
    return httpx.Client(headers={"Authorization": f"Bearer {token}"}, timeout=20, transport=transport)


def list_unread(token: str, max_results: int = 50, transport=None) -> list[str]:
    with _client(token, transport) as c:
        r = c.get(f"{API}/messages", params={"q": "is:unread in:inbox", "maxResults": max_results})
        r.raise_for_status()
        return [m["id"] for m in r.json().get("messages", [])]


def create_draft(token: str, to: str, subject: str, body: str, thread_id: str | None = None, transport=None) -> str:
    msg = EmailMessage()
    msg["To"], msg["Subject"] = to, subject
    msg.set_content(body)
    raw = base64.urlsafe_b64encode(msg.as_bytes()).decode()
    payload = {"message": {"raw": raw, **({"threadId": thread_id} if thread_id else {})}}
    with _client(token, transport) as c:
        r = c.post(f"{API}/drafts", json=payload)
        r.raise_for_status()
        return r.json()["id"]


def make_transport(token: str, draft_ids: dict[str, str], transport=None):
    """Devuelve la función de envío para Outbox: envía el borrador ya creado en Gmail."""
    def send(item):
        with _client(token, transport) as c:
            r = c.post(f"{API}/drafts/send", json={"id": draft_ids[item.id]})
            r.raise_for_status()
    return send
