#!/usr/bin/env python3
# Rise and decay of the infrared excess, its temperature and its position. Standard library only.
import csv, os
from math import exp, log
from datetime import date, timedelta
H = os.path.dirname(os.path.abspath(__file__)); R = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
day = lambda m: (date(1858, 11, 17) + timedelta(days=int(float(m)))).isoformat()[:7]
# AllWISE 2010 (W1, W2), star temperature
B = {"J0610": (13.550, 13.578, 5390), "J1039": (13.803, 13.581, 3210)}
Z = (309.5, 171.8); L = (3.353, 4.603)  # Jy, micron
bb = lambda l, t: l ** -3 / (exp(14388 / l / t) - 1)
def temp(r):
    a, b = 150.0, 3000.0
    for _ in range(80):
        m = (a + b) / 2
        if bb(L[0], m) / bb(L[1], m) < r: a = m
        else: b = m
    return a
N, G = R("neowise.csv"), R("gaia.csv")
for s, (a, b, ts) in B.items():
    v = [r for r in N if r["star"] == s]; p = min(v, key=lambda r: float(r["w2"])); f = lambda m, z: z * 10 ** (-.4 * float(m))
    print(f"{s}: 2010 W1 {a:.2f} W2 {b:.2f}; peak {day(p['mjd'])} W1 {float(p['w1']):.2f} W2 {float(p['w2']):.2f}; last {day(v[-1]['mjd'])} W1 {float(v[-1]['w1']):.2f} W2 {float(v[-1]['w2']):.2f}")
    print(f"{s}: W1-W2 by visit:", " ".join(f"{day(r['mjd'])}:{float(r['w1']) - float(r['w2']):.2f}" for r in v))
    # bare star from a blackbody fixed at W1 in 2010
    s1 = f(a, Z[0]); s2 = s1 * bb(L[1], ts) / bb(L[0], ts); e1 = f(p["w1"], Z[0]) - s1; e2 = f(p["w2"], Z[1]) - s2; t = temp(e1 / e2)
    ld = e2 / bb(L[1], t) * t ** 4 / (s1 / bb(L[0], ts) * ts ** 4)
    print(f"{s}: excess at peak about {t:.0f} K, {100 * ld:.0f} percent of the starlight (blackbody estimate)")
    q = [r for r in v if float(r["n"]) >= 20]; print(f"{s}: largest declination offset from the Gaia position {max(abs(float(r['dy_arcsec'])) for r in q):.2f} arcsec")
    g = [float(r["g_mag"]) for r in G if r["star"] == s]; print(f"{s}: Gaia G {min(g):.2f} to {max(g):.2f} between 2014 and 2020")
