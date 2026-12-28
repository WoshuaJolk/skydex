#!/usr/bin/env python3
# Size, duration and color of the outburst in Gaia, with SkyMapper as an independent check. Standard library only.
import csv, os
from statistics import median
H = os.path.dirname(os.path.abspath(__file__)); R = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
yr = lambda m: 2000 + (float(m) - 51544.5) / 365.25
G = R("gaia.csv"); base = {}
for b in ("bp", "g", "rp"):
    v = [(yr(r["mjd"]), float(r[b])) for r in G if r[b]]; q = [m for t, m in v if t < 2019.2]; base[b] = median(q); s = 1.48 * median(abs(m - base[b]) for m in q)
    t, m = min(v, key=lambda x: x[1]); print(f"{b.upper()}: {base[b]:.2f} before (scatter {s:.3f}, {len(q)} points), {m:.2f} at the peak in {t:.2f}, {10 ** (.4 * (base[b] - m)):.2f} times brighter")
print("Outburst in G:", ", ".join(f"{yr(r['mjd']):.2f} {float(r['g']):.2f}" for r in G if r["g"] and yr(r["mjd"]) > 2019.1))
# color of the extra light
F = lambda m: 10 ** (-.4 * m)
for r in G:
    if r["bp"] and r["rp"] and yr(r["mjd"]) > 2019.3:
        b, p = F(float(r["bp"])) - F(base["bp"]), F(float(r["rp"])) - F(base["rp"])
        if b > .4 * F(base["bp"]) and p > 0:
            from math import log10
            print(f"extra light in {yr(r['mjd']):.2f}: BP-RP {-2.5 * log10(b / p):.2f} (star {base['bp'] - base['rp']:.2f})")
for b in ("u", "g", "z"):
    print(f"SkyMapper {b}:", " ".join(f"{r['year']}:{r['flux_rel']}+-{r['err']}" for r in R("skymapper.csv") if r["band"] == b))
