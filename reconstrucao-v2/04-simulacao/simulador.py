"""Controle virtual de tanque. Simulação acadêmica; não conecta dispositivos."""
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
import argparse
import csv
import math

@dataclass
class Comandos:
    start: bool = False
    stop: bool = False
    reset: bool = False
    auto: bool = True
    emergencia: bool = False
    sinal_valido: bool = True
    entrada_manual: bool = False
    saida_manual: bool = False
    setpoint: float = 60.0

@dataclass
class Estado:
    operacao: bool = False
    bloqueio: bool = False
    entrada: bool = False
    saida: bool = False
    bomba: bool = False
    alarme_baixo: bool = False
    alarme_alto: bool = False
    alto_alto: bool = False
    falha_sensor: bool = False
    setpoint_efetivo: float = 60.0

class Controle:
    def __init__(self):
        self.estado = Estado()
        self.start_anterior = False

    def scan(self, nivel: float, c: Comandos) -> Estado:
        e = self.estado
        borda = c.start and not self.start_anterior
        self.start_anterior = c.start
        valido = c.sinal_valido and math.isfinite(nivel) and 0 <= nivel <= 100
        if not math.isfinite(c.setpoint):
            c = Comandos(**{**vars(c), "setpoint": 60.0})
        e.setpoint_efetivo = max(15.0, min(80.0, c.setpoint))
        e.falha_sensor = not valido
        e.alarme_baixo = valido and nivel <= 10
        e.alarme_alto = valido and nivel >= 85
        e.alto_alto = valido and nivel >= 95
        if c.emergencia or e.alto_alto or not valido:
            e.bloqueio = True
        if c.reset and not c.start and not c.emergencia and valido and nivel < 85:
            e.bloqueio = False
            e.operacao = False
        if c.stop or e.bloqueio or c.reset:
            e.operacao = False
        elif borda:
            e.operacao = True
        e.entrada = e.saida = False
        if e.operacao:
            if c.auto:
                e.entrada = nivel <= e.setpoint_efetivo - 2
                e.saida = nivel >= e.setpoint_efetivo + 2
            else:
                e.entrada = c.entrada_manual and not c.saida_manual
                e.saida = c.saida_manual and not c.entrada_manual
            e.entrada = e.entrada and nivel < 85
            e.saida = e.saida and nivel > 10
        e.bomba = e.entrada
        return Estado(**vars(e))

def simular(seconds: int, initial: float = 30.0):
    if not isinstance(seconds, int) or not 1 <= seconds <= 86400:
        raise ValueError("seconds deve estar entre 1 e 86400")
    if not math.isfinite(initial) or not 0 <= initial <= 100:
        raise ValueError("Nível inicial inválido")
    ctl, nivel = Controle(), initial
    origem = datetime(2026, 12, 23, 12, 0, tzinfo=timezone.utc)
    for t in range(seconds + 1):
        c = Comandos(start=t == 0, stop=t == 90, setpoint=60 if t < 50 else 40)
        e = ctl.scan(nivel, c)
        vazao = (1.2 if e.entrada else 0.0) - (0.8 if e.saida else 0.0)
        yield {"timestamp_utc": (origem + timedelta(seconds=t)).isoformat(),
               "segundo": t, "tanque_id": "TQ-01", "nivel_pct": round(nivel, 3),
               "vazao_liquida_pct_capacidade_s": vazao,
               "modo": "AUTO" if c.auto else "MANUAL", **vars(e)}
        nivel = max(0, min(100, nivel + vazao))

def gravar(seconds: int, output: Path):
    rows = list(simular(seconds))
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=int, default=120)
    parser.add_argument("--output", type=Path, default=Path("telemetria.csv"))
    args = parser.parse_args()
    gravar(args.seconds, args.output)
    print(f"Telemetria sintética: {args.output} | {args.seconds + 1} amostras")
