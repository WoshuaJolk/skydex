"""Full orbit search with the spacecraft correction multiplied by k. Usage: 35_spacecraft_factor.py RAW OUTDIR source center_Hz k [k ...]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import json, numpy as np, rx
raw, out, src, fc = sys.argv[1:5]
for k in map(float, sys.argv[5:]):
    ev = rx.load(raw, src, k=k); r, _ = rx.orbit_fit(rx.chunks(ev, float(fc)), ntop=24); p, S = r[0]
    print(json.dumps(dict(k=k, power=round(float(S), 1), f0=float(p[0]), ax=float(p[1]), P=float(p[2]))), flush=True)
