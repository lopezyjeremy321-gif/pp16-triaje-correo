"""Conector Microsoft 365 (Graph). Permisos mínimos delegados:
  Mail.Read -> leer;  Mail.ReadWrite -> crear borradores;  Mail.Send -> enviar SOLO tras aprobación (vía Outbox)."""
from __future__ import annotations

import httpx

API = "https://graph.microsoft.com/v1.0/me"
SCOPES = ["Mail.Read", "Mail.ReadWrite", "Mail.Send"]


def _client(token: str, transport=None) -> httpx.Client:
    return httpx.Client(headers={"Authorization": f"Bearer {token}"}, timeout=20, transport=transport)


def list_unread(token: str, top: int = 50, transport=None) -> list[str]:
    with _client(token, transport) as c:
        r = c.get(f"{API}/mailFolders/inbox/messages", params={"$filter": "isRead eq false", "$top": top, "$select": "id"})
        r.raise_for_status()
        return [m["id"] for m in r.json().get("value", [])]


def create_draft(token: str, to: str, subject: str, body: str, transport=None) -> str:
    payload = {"subject": subject, "body": {"contentType": "Text", "content": body}, "toRecipients": [{"emailAddress": {"address": to}}]}
    with _client(token, transport) as c:
        r = c.post(f"{API}/messages", json=payload)
        r.raise_for_status()
        return r.json()["id"]


def make_transport(token: str, draft_ids: dict[str, str], transport=None):
    def send(item):
        with _client(token, transport) as c:
            r = c.post(f"{API}/messages/{draft_ids[item.id]}/send")
            r.raise_for_status()
    return send
