"""HMI local educacional. Nenhuma entrada/saída física ou protocolo industrial."""
import argparse
import csv
from dataclasses import asdict, replace
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import io
import json
import math
from pathlib import Path
import sqlite3
import sys
import threading
from urllib.parse import urlparse, parse_qs

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE.parent / "04-simulacao"))
from simulador import Controle, Comandos

def agora():
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds")

ALARMES = {"alarme_baixo":"Nível baixo", "alarme_alto":"Nível alto",
           "alto_alto":"Nível crítico HH", "falha_sensor":"Falha de sinal",
           "bloqueio":"Bloqueio", "emergencia":"Emergência simulada"}

class Planta:
    def __init__(self, db):
        self.lock = threading.RLock()
        self.db = sqlite3.connect(str(db), check_same_thread=False)
        self.db.row_factory = sqlite3.Row
        self.db.executescript("""
        PRAGMA journal_mode=WAL;
        CREATE TABLE IF NOT EXISTS amostras (
            id INTEGER PRIMARY KEY, timestamp_utc TEXT NOT NULL,
            payload TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS eventos (
            id INTEGER PRIMARY KEY, timestamp_utc TEXT NOT NULL,
            tipo TEXT NOT NULL, mensagem TEXT NOT NULL);
        """)
        self.c = Comandos()
        self.ctl = Controle()
        self.nivel = 30.0
        self.atual = {}
        self.seg = 0
        self.encerrar = threading.Event()
        with self.lock:
            self.evento("sistema", "Sessão de simulação iniciada; planta parada.")
            self.atualizar()
        self.thread = None

    def evento(self, tipo, mensagem):
        self.db.execute("INSERT INTO eventos(timestamp_utc,tipo,mensagem) VALUES(?,?,?)",
                        (agora(), tipo, mensagem))

    def atualizar(self, pulso=None):
        variaveis = replace(self.c, **({pulso: True} if pulso else {}))
        e = self.ctl.scan(self.nivel, variaveis)
        if pulso:
            # Liberação lógica do botão; a próxima pressão gera nova borda.
            e = self.ctl.scan(self.nivel, self.c)
        if e.bloqueio:
            self.c.entrada_manual = self.c.saida_manual = False
        vazao = (1.2 if e.entrada else 0) - (0.8 if e.saida else 0)
        novo = {"timestamp_utc":agora(), "tanque_id":"TQ-01", "segundo":self.seg,
                "nivel_pct":round(self.nivel, 3), "vazao_liquida_pct_capacidade_s":vazao,
                "modo":"AUTO" if self.c.auto else "MANUAL", "setpoint_solicitado":self.c.setpoint,
                "emergencia":self.c.emergencia, "sinal_valido":self.c.sinal_valido,
                "entrada_manual":self.c.entrada_manual, "saida_manual":self.c.saida_manual,
                **asdict(e)}
        for k,label in ALARMES.items():
            if bool(self.atual.get(k)) != bool(novo[k]):
                self.evento("alarme" if novo[k] else "normalizacao",
                            label + (" ativado" if novo[k] else " normalizado"))
        self.atual = novo
        self.db.execute("INSERT INTO amostras(timestamp_utc,payload) VALUES(?,?)",
                        (novo["timestamp_utc"],json.dumps(novo, allow_nan=False)))
        self.db.commit()

    def tick(self):
        with self.lock:
            self.nivel = max(0, min(100, self.nivel+self.atual["vazao_liquida_pct_capacidade_s"]))
            self.seg += 1
            self.atualizar()

    def iniciar(self):
        def loop():
            while not self.encerrar.wait(1): self.tick()
        self.thread = threading.Thread(target=loop, daemon=True)
        self.thread.start()

    def fechar(self):
        self.encerrar.set()
        if self.thread: self.thread.join()
        with self.lock: self.db.close()

    def comando(self, data):
        if not isinstance(data, dict): raise ValueError("Objeto JSON esperado")
        acao = data.get("acao")
        pulso = None
        with self.lock:
            if acao in ("start","stop","reset"):
                pulso = acao
                if acao == "stop":
                    self.c.entrada_manual = self.c.saida_manual = False
            elif acao == "modo":
                if data.get("valor") not in ("AUTO","MANUAL"): raise ValueError("Modo inválido")
                self.c.auto = data["valor"] == "AUTO"
                self.c.entrada_manual = self.c.saida_manual = False
            elif acao in ("setpoint","nivel_teste"):
                v = data.get("valor")
                if type(v) not in (int,float) or not math.isfinite(v): raise ValueError("Valor inválido")
                if acao == "setpoint":
                    if not 15 <= v <= 80: raise ValueError("Setpoint entre 15 e 80%")
                    self.c.setpoint = float(v)
                else:
                    if not 0 <= v <= 100: raise ValueError("Nível entre 0 e 100%")
                    self.nivel = float(v)
            elif acao in ("emergencia","sinal_valido"):
                v = data.get("valor")
                if type(v) is not bool: raise ValueError("Booleano esperado")
                setattr(self.c, acao, v)
                if (acao == "emergencia" and v) or (acao == "sinal_valido" and not v):
                    self.c.entrada_manual = self.c.saida_manual = False
            elif acao == "manual":
                if self.c.auto: raise ValueError("Selecione modo manual")
                if data.get("valor") not in ("entrada","saida","fechar"): raise ValueError("Comando inválido")
                if data["valor"] != "fechar" and not self.atual["operacao"]:
                    raise ValueError("Inicie a operação virtual antes de acionar válvulas")
                self.c.entrada_manual = data["valor"] == "entrada"
                self.c.saida_manual = data["valor"] == "saida"
            else: raise ValueError("Ação desconhecida")
            if acao == "reset":
                self.c.entrada_manual = self.c.saida_manual = False
            self.evento("comando", acao + (" = "+str(data["valor"]) if "valor" in data else ""))
            self.atualizar(pulso)
            return dict(self.atual)

    def status(self):
        with self.lock: return dict(self.atual)

    def historico(self, limite):
        with self.lock:
            rows = self.db.execute("SELECT id,payload FROM amostras ORDER BY id DESC LIMIT ?",(limite,)).fetchall()
            return [{"id":r["id"], **json.loads(r["payload"])} for r in reversed(rows)]

    def eventos(self, limite):
        with self.lock:
            return [dict(r) for r in self.db.execute(
                "SELECT * FROM eventos ORDER BY id DESC LIMIT ?",(limite,)).fetchall()]

def handler_for(planta):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *_): pass
        def send(self, status, content, content_type):
            self.send_response(status)
            self.send_header("Content-Type",content_type)
            self.send_header("Content-Length",str(len(content)))
            self.send_header("Cache-Control","no-store")
            self.send_header("X-Content-Type-Options","nosniff")
            self.end_headers()
            self.wfile.write(content)
        def js(self,status,data):
            self.send(status,json.dumps(data,ensure_ascii=False,allow_nan=False).encode(),"application/json; charset=utf-8")
        def do_GET(self):
            u = urlparse(self.path)
            try:
                limite = max(1,min(10000,int(parse_qs(u.query).get("limit",["180"])[0])))
            except ValueError: return self.js(400,{"erro":"Limite inválido"})
            if u.path == "/api/status": return self.js(200,planta.status())
            if u.path == "/api/historico": return self.js(200,planta.historico(limite))
            if u.path == "/api/eventos": return self.js(200,planta.eventos(min(500,limite)))
            if u.path == "/api/export.csv":
                rows=planta.historico(limite)
                stream=io.StringIO()
                writer=csv.DictWriter(stream,fieldnames=list(rows[0]))
                writer.writeheader()
                writer.writerows(rows)
                return self.send(200,stream.getvalue().encode("utf-8-sig"),"text/csv; charset=utf-8")
            assets={"/":("index.html","text/html"),"/app.js":("app.js","application/javascript"),
                    "/style.css":("style.css","text/css")}
            if u.path in assets:
                f,kind=assets[u.path]
                return self.send(200,(BASE/"web"/f).read_bytes(),kind+"; charset=utf-8")
            self.js(404,{"erro":"Não encontrado"})
        def do_POST(self):
            if urlparse(self.path).path != "/api/comando": return self.js(404,{"erro":"Não encontrado"})
            origem=self.headers.get("Origin")
            permitido={f"http://127.0.0.1:{self.server.server_port}",f"http://localhost:{self.server.server_port}"}
            if origem and origem not in permitido: return self.js(403,{"erro":"Origem não permitida"})
            if self.headers.get_content_type()!="application/json": return self.js(415,{"erro":"Use JSON"})
            try:
                n=int(self.headers.get("Content-Length","0"))
                if not 0<n<=4096: raise ValueError("Corpo inválido")
                data=json.loads(self.rfile.read(n))
                return self.js(200,planta.comando(data))
            except (ValueError,UnicodeError) as ex: return self.js(400,{"erro":str(ex)})
    return Handler

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--port",type=int,default=8000)
    p.add_argument("--db",type=Path,default=BASE/"dados"/"tanque.sqlite")
    a=p.parse_args()
    a.db.parent.mkdir(parents=True,exist_ok=True)
    planta=Planta(a.db)
    try:
        server=ThreadingHTTPServer(("127.0.0.1",a.port),handler_for(planta))
        planta.iniciar()
        print(f"HMI virtual: http://127.0.0.1:{a.port} | SQLite: {a.db}",flush=True)
        try: server.serve_forever()
        except KeyboardInterrupt: pass
        finally: server.server_close()
    finally: planta.fechar()

if __name__=="__main__": main()
