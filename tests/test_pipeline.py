"""Clasificador, extracción, borradores y conectores (con transporte simulado: sin llamadas reales)."""
import json
import unittest

import httpx

from triage.classify import UNCERTAIN, NaiveBayes, detect_lang
from triage.connectors import gmail, graph
from triage.dataset import CATEGORIES, as_dicts, generate
from triage.drafts import compose
from triage.extract import extract
from triage.kb import Retriever, load
from triage.outbox import ApprovalQueue, Item, NotApproved, Outbox


class Dataset(unittest.TestCase):
    def test_150_balanceados(self):
        em = as_dicts(generate())
        self.assertEqual(len(em), 150)
        for c in CATEGORIES:
            self.assertEqual(sum(e["label"] == c for e in em), 30)
        self.assertEqual({e["lang"] for e in em}, {"es", "en"})


class Classifier(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        em = as_dicts(generate())
        cls.m = NaiveBayes().fit([e["subject"] + "\n" + e["body"] for e in em], [e["label"] for e in em])

    def test_texto_sin_senal_es_incierto(self):
        self.assertEqual(self.m.predict("Hola\n\nok gracias\n\nJuan")[0], UNCERTAIN)

    def test_casos_claros(self):
        self.assertEqual(self.m.predict("URGENTE fuga de agua en la sala, vengan ya")[0], "urgente")
        self.assertEqual(self.m.predict("Invoice INV-2026-123 attached, payment terms net 30")[0], "facturacion")

    def test_idioma(self):
        self.assertEqual(detect_lang("Hola, quiero ver la casa de la playa"), "es")
        self.assertEqual(detect_lang("Hi, I want to see the house on the beach"), "en")


class Extraction(unittest.TestCase):
    def test_campos(self):
        x = extract("Factura INV-2026-410 por US$1,200 de PPR-1042. Llamar al 809-555-1234 el martes por la tarde")
        self.assertEqual(x["invoice"], ["INV-2026-410"])
        self.assertEqual(x["property_ref"], ["PPR-1042"])
        self.assertEqual(x["phone"], ["809-555-1234"])
        self.assertTrue(x["amount"][0].startswith("US$1,200"))
        self.assertIn("when", x)


class Drafts(unittest.TestCase):
    def setUp(self):
        self.r = Retriever(load())

    def test_borrador_cita_y_respeta_idioma(self):
        e = {"lang": "en", "subject": "Viewing request", "body": "Hi,\n\nCan we schedule a viewing on Friday?\n\nThanks,\nEmily Carter"}
        d = compose(e, "ventas", self.r)
        self.assertIn("[KB01]", d["body"])
        self.assertTrue(d["body"].startswith("Hi Emily,"))
        self.assertEqual(d["citations"][0]["id"], "KB01")

    def test_spam_e_incierto_sin_borrador(self):
        e = {"lang": "es", "subject": "x", "body": "Hola\n\nx\n\nAna"}
        self.assertIsNone(compose(e, "spam", self.r))
        self.assertIsNone(compose(e, UNCERTAIN, self.r))


class Connectors(unittest.TestCase):
    def test_gmail_borrador_no_envia(self):
        seen = []

        def handler(req):
            seen.append((req.method, req.url.path))
            return httpx.Response(200, json={"id": "d1"})
        did = gmail.create_draft("tok", "a@example.com", "Re: x", "hola", transport=httpx.MockTransport(handler))
        self.assertEqual(did, "d1")
        self.assertEqual(seen, [("POST", "/gmail/v1/users/me/drafts")])
        self.assertNotIn("https://www.googleapis.com/auth/gmail.send", gmail.SCOPES)

    def test_envio_real_solo_via_outbox(self):
        seen = []

        def handler(req):
            seen.append(req.url.path)
            return httpx.Response(200, json={"id": "sent"})
        send = graph.make_transport("tok", {"m1": "g1"}, transport=httpx.MockTransport(handler))
        q, ob = ApprovalQueue(), Outbox(send)
        q.add(Item(id="m1", to="a@example.com", subject="s", body="b"))
        with self.assertRaises(NotApproved):
            ob.send(q.items["m1"])
        self.assertEqual(seen, [])
        q.approve("m1", "Ana")
        ob.send(q.items["m1"])
        self.assertEqual(seen, ["/v1.0/me/messages/g1/send"])


if __name__ == "__main__":
    unittest.main()
