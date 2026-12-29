"""Planted events: python planted.py KIND N, KIND = lens, two, separate. Events like this star are drawn around the best fit of each model, get this star's visits and errors, and are fitted with
the lens seen from the moving Earth and with both two-star models. Writes nothing; prints one line per event (saved in planted.csv)."""
import sys
from lensfit import *
from check import chain
kind, n = sys.argv[1], int(sys.argv[2]); mod, box, k = {"lens": (lens, "lens", 5), "two": (two, "two", 6), "separate": (two, "two", 7)}[kind]
rg = np.random.default_rng({"lens": 21, "two": 22, "separate": 23}[kind]); p0, _ = fit(mod, box, k, True, tries=12000, top=60); C = chain(mod, p0, box, k, True)
for i in range(n):
    p = C[rg.integers(len(C))]; S = mod(p); b, h = fluxes(S[:N]); f = b + h * S[:N] + E * rg.standard_normal(N); d = decam(S[N:], h / b, R0 + RS * rg.standard_normal(3)) + DE * rg.standard_normal(3); kw = dict(F=f, DV=d, tries=5000, top=20, seed=1000 + i)
    a = fit(lens, "lens", 5, extra=[p] if kind == "lens" else (), **kw)[1]; q, c = fit(two, "two", 6, extra=[p] if kind == "two" else (), **kw); e = fit(two, "two", 7, extra=[np.r_[q, q[2]]] + ([p] if k == 7 else []), **kw)[1]
    print(f"{kind},{a:.1f},{c:.1f},{e:.1f}", flush=True)
