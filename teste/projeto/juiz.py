#!/usr/bin/env python3
"""juiz.py [casos.json] — placar por parte. Sai 0 só com 100%."""
import importlib, json, sys, datetime as d
from pathlib import Path
from decimal import Decimal
aqui = Path(__file__).resolve().parent
sys.path.insert(0, str(aqui))
data = d.date.fromisoformat
def roda(p, e):
    m = importlib.import_module(p)
    if p == "extenso": return m.extenso(Decimal(e[0]))
    if p == "cnpj": return m.valido(e[0])
    if p == "diautil": return m.ajusta(data(e[0])).isoformat()
    if p == "multa": return str(m.total(Decimal(e[0]), data(e[1]), data(e[2])))
    try: return m.recibo(e[0], Decimal(e[1]), data(e[2]), data(e[3]))
    except ValueError: return "ValueError"
casos = json.loads(Path(sys.argv[1] if len(sys.argv) > 1 else aqui / "casos.json").read_text("utf-8"))
ok = n = 0
for parte, lista in casos.items():
    certo = 0
    for entrada, esperado in lista:
        try: veio = roda(parte, entrada)
        except Exception as x: veio = f"{type(x).__name__}: {x}"
        if veio == esperado and type(veio) is type(esperado): certo += 1
        else: print(f"  FALHOU {parte} {entrada}: esperado {esperado!r}, veio {veio!r}")
    print(f"{parte}: {certo} de {len(lista)}"); ok += certo; n += len(lista)
print(f"TOTAL: {ok} de {n}")
sys.exit(ok != n)
