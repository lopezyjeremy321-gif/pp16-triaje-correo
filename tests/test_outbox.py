"""La propiedad central: nada sale sin aprobación humana válida."""
import unittest

from triage.outbox import ApprovalQueue, Item, NotApproved, Outbox


class OutboxTests(unittest.TestCase):
    def setUp(self):
        self.calls = []
        self.q = ApprovalQueue()
        self.ob = Outbox(lambda it: self.calls.append(it.id))
        self.q.add(Item(id="m1", to="a@example.com", subject="Re: hola", body="Borrador"))

    def test_pendiente_no_sale(self):
        with self.assertRaises(NotApproved):
            self.ob.send(self.q.items["m1"])
        self.assertEqual(self.calls, [])

    def test_aprobado_sale_una_vez(self):
        self.q.approve("m1", "Ana")
        self.ob.send(self.q.items["m1"])
        self.assertEqual(self.calls, ["m1"])
        self.assertEqual(self.q.items["m1"].status, "enviado")
        with self.assertRaises(NotApproved):
            self.ob.send(self.q.items["m1"])

    def test_editar_exige_nueva_aprobacion(self):
        self.q.approve("m1", "Ana")
        self.q.edit("m1", "Borrador cambiado", "Ana")
        with self.assertRaises(NotApproved):
            self.ob.send(self.q.items["m1"])
        self.assertEqual(self.calls, [])

    def test_cambio_silencioso_del_texto_bloquea(self):
        self.q.approve("m1", "Ana")
        self.q.items["m1"].body = "texto alterado sin pasar por edit"
        with self.assertRaises(NotApproved):
            self.ob.send(self.q.items["m1"])

    def test_rechazado_no_sale_ni_se_aprueba(self):
        self.q.reject("m1", "Ana")
        with self.assertRaises(NotApproved):
            self.ob.send(self.q.items["m1"])
        with self.assertRaises(ValueError):
            self.q.approve("m1", "Ana")

    def test_aprobacion_sin_nombre(self):
        with self.assertRaises(ValueError):
            self.q.approve("m1", "  ")

    def test_registro(self):
        self.q.approve("m1", "Ana")
        self.ob.send(self.q.items["m1"])
        self.assertEqual([x["action"] for x in self.q.items["m1"].log], ["creado", "aprobado", "enviado"])


if __name__ == "__main__":
    unittest.main()
