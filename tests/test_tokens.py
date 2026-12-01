"""Contraste de tokens (claro y oscuro) y sin hex crudo fuera de la capa 1."""
import re
import unittest
from pathlib import Path

CSS = (Path(__file__).resolve().parent.parent / "web" / "app.css").read_text(encoding="utf-8")
END = CSS.index("Capa 2")
PRIMS = dict(re.findall(r"--([\w-]+):\s*(#[0-9a-fA-F]{6})", CSS[:END]))


def block(rx):
    return dict(re.findall(r"--([\w-]+):\s*var\(--([\w-]+)\)", re.search(rx + r"\s*\{([^}]*)\}", CSS).group(1)))


LIGHT = block(r"Capa 2[^\n]*\n:root")
DARK = block(r':root\[data-theme="dark"\]')
PREF = block(r':root:not\(\[data-theme="light"\]\)')


def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True)
    return (x + 0.05) / (y + 0.05)


TEXT = [("fg", "bg"), ("fg", "surface"), ("fg", "surface-2"), ("fg-muted", "bg"), ("fg-muted", "surface"), ("fg-muted", "surface-2"),
        ("brand", "bg"), ("brand", "surface"), ("accent", "surface"), ("accent", "accent-bg"), ("hero-fg", "hero-bg"), ("hero-accent", "hero-bg"),
        ("action-fg", "action-bg"), ("surface", "c-ventas")] + [(f"c-{c}", f"c-{c}-bg") for c in ("ventas", "soporte", "facturacion", "spam", "urgente", "incierto")]
UI = [("border-strong", "surface"), ("focus", "bg"), ("focus", "surface")]


class Tokens(unittest.TestCase):
    def test_contraste(self):
        for name, th in (("claro", LIGHT), ("oscuro", DARK)):
            for a, b in TEXT:
                r = ratio(PRIMS[th[a]], PRIMS[th[b]])
                self.assertGreaterEqual(r, 4.5, f"{name}: {a}/{b} = {r:.2f}")
            for a, b in UI:
                r = ratio(PRIMS[th[a]], PRIMS[th[b]])
                self.assertGreaterEqual(r, 3.0, f"{name}: {a}/{b} = {r:.2f}")

    def test_oscuro_preferido(self):
        self.assertEqual(DARK, PREF)

    def test_sin_hex(self):
        self.assertEqual(re.findall(r"#[0-9a-fA-F]{3,8}\b", CSS[END:]), [])


if __name__ == "__main__":
    unittest.main()
