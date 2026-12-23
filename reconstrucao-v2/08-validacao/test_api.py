import importlib.util
import json
from pathlib import Path
import tempfile
import threading
import unittest
from urllib.request import urlopen, Request
from urllib.error import HTTPError

spec=importlib.util.spec_from_file_location("hmi_server",Path(__file__).parents[1]/"06-hmi"/"server.py")
hmi=importlib.util.module_from_spec(spec)
spec.loader.exec_module(hmi)

class ApiTest(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.path=Path(self.tmp.name)/"telemetria.sqlite"
        self.plant=hmi.Planta(self.path)
        self.server=hmi.ThreadingHTTPServer(("127.0.0.1",0),hmi.handler_for(self.plant))
        self.t=threading.Thread(target=self.server.serve_forever,daemon=True)
        self.t.start()
        self.base="http://127.0.0.1:"+str(self.server.server_port)
    def tearDown(self):
        self.server.shutdown();self.server.server_close();self.t.join()
        self.plant.fechar();self.tmp.cleanup()
    def get(self,path):
        with urlopen(self.base+path) as r:return json.load(r)
    def cmd(self,acao,valor=None,headers=None):
        req=Request(self.base+"/api/comando",data=json.dumps({"acao":acao,"valor":valor}).encode(),headers={"Content-Type":"application/json",**(headers or {})})
        with urlopen(req) as r:return json.load(r)
    def test_assets(self):
        for path in ("/","/app.js","/style.css"):
            with urlopen(self.base+path) as r:self.assertTrue(len(r.read())>100)
    def test_start_tick_stop(self):
        e=self.cmd("start");self.assertTrue(e["operacao"] and e["entrada"])
        self.plant.tick()
        self.assertGreater(self.get("/api/status")["nivel_pct"],30)
        self.assertFalse(self.cmd("stop")["operacao"])
    def test_alarm_reset(self):
        self.cmd("start")
        e=self.cmd("nivel_teste",96)
        self.assertTrue(e["bloqueio"] and e["alto_alto"])
        self.assertFalse(self.cmd("start")["operacao"])
        self.assertTrue(self.cmd("reset")["bloqueio"])
        self.cmd("nivel_teste",60)
        self.assertFalse(self.cmd("reset")["bloqueio"])
        self.assertFalse(self.get("/api/status")["operacao"])
        self.assertTrue(self.cmd("start")["operacao"])
        self.assertTrue(any(r["tipo"]=="alarme" for r in self.get("/api/eventos")))
    def test_manual(self):
        self.cmd("modo","MANUAL")
        with self.assertRaises(HTTPError):self.cmd("manual","entrada")
        self.cmd("start")
        self.assertTrue(self.cmd("manual","entrada")["entrada"])
        self.assertTrue(self.cmd("manual","saida")["saida"])
        self.assertFalse(self.get("/api/status")["entrada"])
        self.assertFalse(self.cmd("manual","fechar")["saida"])
    def test_bad_input(self):
        for action,value in (("setpoint",90),("setpoint",True),("nivel_teste",-1),("sinal_valido","false"),("invalid",None)):
            with self.assertRaises(HTTPError) as e:self.cmd(action,value)
            self.assertEqual(e.exception.code,400)
        with self.assertRaises(HTTPError) as e:self.cmd("start",headers={"Origin":"https://example.invalid"})
        self.assertEqual(e.exception.code,403)
    def test_history_export_persist(self):
        self.cmd("start");self.plant.tick();self.plant.tick()
        rows=self.get("/api/historico?limit=2")
        self.assertEqual(len(rows),2);self.assertLess(rows[0]["id"],rows[1]["id"])
        with urlopen(self.base+"/api/export.csv?limit=2") as r:
            self.assertIn("nivel_pct",r.read().decode())
        other=hmi.Planta(self.path)
        try:
            self.assertGreaterEqual(len(other.historico(100)),5)
            self.assertFalse(other.status()["operacao"])
        finally:other.fechar()
    def test_emergency(self):
        self.cmd("start")
        self.assertTrue(self.cmd("emergencia",True)["bloqueio"])
        self.cmd("emergencia",False)
        self.assertTrue(self.cmd("start")["bloqueio"])
        self.assertFalse(self.cmd("reset")["bloqueio"])
    def test_signal_fault(self):
        self.cmd("start");e=self.cmd("sinal_valido",False)
        self.assertTrue(e["falha_sensor"] and e["bloqueio"]);self.assertFalse(e["entrada"])
        self.cmd("sinal_valido",True)
        self.assertFalse(self.cmd("reset")["bloqueio"])

if __name__=="__main__":unittest.main()
