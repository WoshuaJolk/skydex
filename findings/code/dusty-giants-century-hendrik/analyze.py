#!/usr/bin/env python3
# Faint episodes on Harvard plates, compared with the rest of the same light curve. Standard library only.
import csv, os
from statistics import median
H = os.path.dirname(os.path.abspath(__file__)); R = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
yr = lambda m: 2000 + (float(m) - 51544.5) / 365.25
W = {"J1814": [(1933.2, 1941.2), (1967, 1971.7), (1976, 1980.4)], "Gaia19fru": [(1924, 1931.6), (1939.5, 1950.6)], "J0103": [(1914.4, 1916.8), (1937.4, 1939.1), (1948.6, 1950.1)]}
P, G = R("plates.csv"), R("gaia.csv")
for s, w in W.items():
    d = [(yr(r["mjd"]), float(r["b_mag"]), r["flag"] == "seen") for r in P if r["star"] == s]
    out = [r for r in d if not any(a <= r[0] <= b for a, b in w)]; m = median(r[1] for r in out if r[2]); lim = m + .3
    f = lambda v: (sum((not r[2] and r[1] > lim) or (r[2] and r[1] > lim) for r in v), sum(r[2] or r[1] > lim for r in v))
    a, b = f(out); print(f"{s}: median B {m:.1f} outside the episodes; more than 0.3 mag fainter on {a} of {b} usable plates outside")
    for p, q in w:
        a, b = f([r for r in d if p <= r[0] <= q]); print(f"{s}: {p:.0f} to {q:.0f}, fainter on {a} of {b} usable plates")
    g = [float(r["g_mag"]) for r in G if r["star"] == s]; print(f"{s}: Gaia G {min(g):.2f} to {max(g):.2f} between 2014 and 2020")
