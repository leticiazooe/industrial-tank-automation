import unittest
from simulador import Comandos, Controle, simular

class TesteTanque(unittest.TestCase):
    def setUp(self):
        self.c = Controle()
    def test_parado_inicial(self):
        e = self.c.scan(30, Comandos())
        self.assertFalse(e.operacao or e.entrada or e.saida)
    def test_enchimento_e_bomba(self):
        e = self.c.scan(30, Comandos(start=True))
        self.assertTrue(e.operacao and e.entrada and e.bomba)
    def test_faixa_morta(self):
        self.c.scan(30, Comandos(start=True))
        e = self.c.scan(60, Comandos())
        self.assertFalse(e.entrada or e.saida)
    def test_drenagem(self):
        e = self.c.scan(80, Comandos(start=True))
        self.assertTrue(e.saida and not e.entrada)
    def test_stop_prioritario(self):
        e = self.c.scan(30, Comandos(start=True, stop=True))
        self.assertFalse(e.operacao or e.entrada or e.saida)
    def test_alto_alto_e_reset(self):
        e = self.c.scan(96, Comandos(start=True))
        self.assertTrue(e.bloqueio and e.alto_alto)
        self.assertFalse(e.operacao or e.entrada or e.saida)
        self.assertTrue(self.c.scan(90, Comandos(reset=True)).bloqueio)
        self.assertFalse(self.c.scan(80, Comandos(reset=True)).bloqueio)
        self.assertFalse(self.c.scan(80, Comandos()).operacao)
        self.assertTrue(self.c.scan(80, Comandos(start=True)).operacao)
    def test_emergencia_memorizada(self):
        self.c.scan(30, Comandos(start=True, emergencia=True))
        e = self.c.scan(30, Comandos(start=True))
        self.assertTrue(e.bloqueio and not e.operacao)
    def test_sinal_invalido(self):
        e = self.c.scan(float("nan"), Comandos(start=True))
        self.assertTrue(e.falha_sensor and e.bloqueio)
        self.assertFalse(e.entrada or e.saida)
    def test_manual_conflitante(self):
        e = self.c.scan(40, Comandos(start=True, auto=False, entrada_manual=True, saida_manual=True))
        self.assertFalse(e.entrada or e.saida)
    def test_manual_limites(self):
        e = self.c.scan(85, Comandos(start=True, auto=False, entrada_manual=True))
        self.assertTrue(e.alarme_alto)
        self.assertFalse(e.entrada)
        e = self.c.scan(10, Comandos(auto=False, saida_manual=True))
        self.assertTrue(e.alarme_baixo)
        self.assertFalse(e.saida)
    def test_setpoint_limitado(self):
        self.assertEqual(self.c.scan(30, Comandos(setpoint=100)).setpoint_efetivo, 80)
        self.assertEqual(self.c.scan(30, Comandos(setpoint=0)).setpoint_efetivo, 15)
    def test_telemetria(self):
        rows = list(simular(120))
        self.assertEqual(len(rows), 121)
        self.assertTrue(all(0 <= r["nivel_pct"] <= 100 for r in rows))
        self.assertTrue(all(not (r["entrada"] and r["saida"]) for r in rows))
        self.assertFalse(rows[-1]["operacao"])
        self.assertAlmostEqual(rows[90]["nivel_pct"], rows[-1]["nivel_pct"])
if __name__ == "__main__":
    unittest.main()
