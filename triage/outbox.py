"""Cola de aprobación y bandeja de salida. Regla de oro: NADA se envía sin aprobación humana.
- send() exige estado "aprobado", un aprobador y que el texto no haya cambiado desde la aprobación (hash).
- Editar un borrador aprobado lo devuelve a "pendiente": hay que volver a aprobarlo.
- Cada acción queda en el registro (quién, qué, cuándo)."""
from __future__ import annotations

import hashlib
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Callable


class NotApproved(PermissionError):
    """Intento de enviar algo que no tiene aprobación humana válida."""


def _hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


@dataclass
class Item:
    id: str
    to: str
    subject: str
    body: str
    status: str = "pendiente"  # pendiente | aprobado | rechazado | enviado
    approver: str | None = None
    approved_hash: str | None = None
    log: list[dict] = field(default_factory=list)


class ApprovalQueue:
    def __init__(self):
        self.items: dict[str, Item] = {}

    def add(self, item: Item) -> Item:
        item.log.append({"at": _now(), "action": "creado"})
        self.items[item.id] = item
        return item

    def approve(self, item_id: str, approver: str) -> Item:
        if not approver or not approver.strip():
            raise ValueError("la aprobación necesita el nombre de quien aprueba")
        it = self.items[item_id]
        if it.status in ("rechazado", "enviado"):
            raise ValueError(f"no se puede aprobar un borrador {it.status}")
        it.status, it.approver, it.approved_hash = "aprobado", approver.strip(), _hash(it.body)
        it.log.append({"at": _now(), "action": "aprobado", "by": it.approver})
        return it

    def edit(self, item_id: str, new_body: str, editor: str) -> Item:
        it = self.items[item_id]
        if it.status == "enviado":
            raise ValueError("ya enviado")
        it.body, it.status, it.approver, it.approved_hash = new_body, "pendiente", None, None
        it.log.append({"at": _now(), "action": "editado", "by": editor})
        return it

    def reject(self, item_id: str, by: str) -> Item:
        it = self.items[item_id]
        it.status, it.approver, it.approved_hash = "rechazado", None, None
        it.log.append({"at": _now(), "action": "rechazado", "by": by})
        return it


class Outbox:
    """Única puerta de salida. transport(item) hace el envío real (Gmail/Graph) y solo se llama aquí."""

    def __init__(self, transport: Callable[[Item], None]):
        self._transport = transport
        self.sent: list[str] = []

    def send(self, item: Item) -> None:
        if item.status != "aprobado" or not item.approver or item.approved_hash != _hash(item.body):
            raise NotApproved(f"{item.id}: sin aprobación humana válida (estado={item.status})")
        self._transport(item)
        item.status = "enviado"
        item.log.append({"at": _now(), "action": "enviado", "by": item.approver})
        self.sent.append(item.id)
