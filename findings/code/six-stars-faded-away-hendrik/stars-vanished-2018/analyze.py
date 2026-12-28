#!/usr/bin/env python3
# Quiet level, fade and return of the four stars. Standard library only.
import csv, os
from statistics import median
H = os.path.dirname(os.path.abspath(__file__)); R = lambda n: list(csv.DictReader(open(os.path.join(H, n)))); yr = lambda m: 2000 + (float(m) - 51544.5) / 365.25
G, Z, N = R("gaia.csv"), R("ztf_images.csv"), R("neowise.csv")
def wm(v): w = [1 / (e * e + 4e-4) for _, e in v]; return sum(a * b for (a, _), b in zip(v, w)) / sum(w), sum(w) ** -.5
for s, q in (("aur", 2016.9), ("oph", 2015.6), ("cma", 2018.3), ("cep", 2017.9)):
    g = [(yr(r["mjd"]), float(r["g_mag"])) for r in G if r["star"] == s]; b = [m for y, m in g if y < q]; k = median(b)
    print(f"{s}: Gaia G {k:.2f} before {q} ({len(b)} visits, median deviation {median(abs(m - k) for m in b):.3f}); last visit {g[-1][0]:.2f} at G {g[-1][1]:.2f}, {100 * 10 ** (.4 * (k - g[-1][1])):.0f}% of the light")
for s, E in (("aur", ((2018, 2020), (2020, 2024), (2024, 2027))), ("oph", ((2018, 2020), (2020.4, 2020.6), (2021, 2027)))):
    for a, b in E:
        v = [(float(r["rel_flux"]), float(r["err"])) for r in Z if r["star"] == s and a <= yr(r["mjd"]) < b]; m, e = wm(v); print(f"{s}: ZTF r images {a} to {b}: {100 * m:.1f} +- {100 * e:.1f}% of the normal light, {len(v)} images")
for s in ("cma", "cep"):
    for c, n in (("w1mpro", "3.4 micron"), ("w2mpro", "4.6 micron")):
        v = [(yr(r["mjd"]), float(r[c])) for r in N if r["star"] == s and r[c]]; print(f"{s}: NEOWISE {n}: " + ", ".join(f"{a} to {b}: {median(m for y, m in v if a <= y < b):.2f}" for a, b in ((2014, 2017.9), (2018.3, 2020), (2022, 2025))))
