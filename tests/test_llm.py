"""Clasificador con Claude, probado con un cliente falso (sin llamadas ni costo)."""
import unittest
from types import SimpleNamespace

from triage import llm
from triage.classify import UNCERTAIN


class FakeMessages:
    def __init__(self, reply):
        self.reply, self.kwargs = reply, None

    def parse(self, **kwargs):
        self.kwargs = kwargs
        return self.reply


def client(reply):
    return SimpleNamespace(messages=FakeMessages(reply))


class LlmTests(unittest.TestCase):
    def test_confiado(self):
        c = client(SimpleNamespace(stop_reason="end_turn", parsed_output=llm.Triage(category="urgente", confidence=0.95, reason="leak")))
        self.assertEqual(llm.classify("URGENT", "water leak", client=c)[0], "urgente")
        kw = c.messages.kwargs
        self.assertEqual(kw["model"], llm.MODEL)
        self.assertIs(kw["output_format"], llm.Triage)
        self.assertIn("<email>", kw["messages"][0]["content"])
        self.assertNotIn("thinking", kw)

    def test_poca_confianza_va_a_persona(self):
        c = client(SimpleNamespace(stop_reason="end_turn", parsed_output=llm.Triage(category="ventas", confidence=0.5, reason="?")))
        self.assertEqual(llm.classify("x", "y", client=c)[0], UNCERTAIN)

    def test_rechazo_va_a_persona(self):
        c = client(SimpleNamespace(stop_reason="refusal", parsed_output=None))
        self.assertEqual(llm.classify("x", "y", client=c)[0], UNCERTAIN)


if __name__ == "__main__":
    unittest.main()
