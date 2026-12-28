#!/usr/bin/env python3
"""Mean and deepest loss of light, middle of each eclipse, and coming eclipses. Python 3 standard library only."""
import csv, datetime as dt, os
R = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "photometry.csv")))); mid = {}
for k in sorted({(round(float(r["btjd"]) - float(r["hours_from_middle"]) / 24, 1), r["eclipse"], r["sector"]) for r in R}):
    d = [r for r in R if (round(float(r["btjd"]) - float(r["hours_from_middle"]) / 24, 1), r["eclipse"], r["sector"]) == k]
    i = [r for r in d if abs(float(r["hours_from_middle"])) < 0.72]; e = float(d[0]["err"]) / len(i) ** .5
    w = [r for r in d if abs(float(r["hours_from_middle"])) < 1.4]; loss = [1 - float(r["relative_flux"]) for r in w]
    m = sum(l * float(r["btjd"]) for l, r in zip(loss, w)) / sum(loss); mid.setdefault(k[1], []).append(m)
    c = [1 - float(r["relative_flux"]) for r in i if abs(float(r["hours_from_middle"])) < 0.2]
    print(f"Eclipse {k[1]}, sector {k[2]}: middle BTJD {m:.3f}, mean loss {100 * (1 - sum(float(r['relative_flux']) for r in i) / len(i)):.1f} +- {100 * e:.1f} %, centre {100 * sum(c) / len(c):.0f} % ({len(i)} images)")
P = sum((v[-1] - v[0]) / round((v[-1] - v[0]) / 45) for v in mid.values()) / len(mid); print(f"Period {P:.3f} days")
for n, v in mid.items():
    t = v[-1]
    while t < 4405: t += P
    print(f"Next eclipse {n}: {dt.datetime(2000, 1, 1, 12) + dt.timedelta(days=t + 2457000 - 2451545):%Y-%m-%d %H:%M} UTC")
