#!/usr/bin/env python3
# Brightness relative to the quiet level before 2017. Standard library only.
import csv, os
from statistics import median
H = os.path.dirname(os.path.abspath(__file__)); R = lambda n: list(csv.DictReader(open(os.path.join(H, n)))); yr = lambda m: 2000 + (float(m) - 51544.5) / 365.25
G = [(yr(r["mjd"]), float(r["g_mag"])) for r in R("gaia.csv")]; b = median(m for y, m in G if y < 2016.9)
print(f"Gaia: quiet G {b:.2f}, brightest {min(m for y, m in G):.2f} = {10 ** (.4 * (b - min(m for y, m in G))):.1f} times the quiet light, last points {10 ** (.4 * (b - median(m for y, m in G if y > 2019.4))):.1f} times")
N = R("neowise.csv")
for c, name in (("w1mpro", "3.4 micron"), ("w2mpro", "4.6 micron")):
    V = [(round(yr(r["mjd"]) * 2) / 2, float(r[c])) for r in N if r[c]]; q = median(m for y, m in V if y <= 2017); E = sorted({y for y, _ in V})
    print(f"NEOWISE {name}: quiet {q:.2f} mag; " + ", ".join(f"{y:.1f}: {10 ** (.4 * (q - median(v))):.1f}" for y in E for v in [[m for z, m in V if z == y]] if len(v) > 1))
