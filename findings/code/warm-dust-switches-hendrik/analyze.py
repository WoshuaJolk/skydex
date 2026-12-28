#!/usr/bin/env python3
# Finds the one time that best splits each W1-W2 curve in two levels. Standard library only.
import csv, os
from collections import defaultdict
from datetime import date, timedelta
from statistics import median, mean
H = os.path.dirname(os.path.abspath(__file__)); R = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
day = lambda m: (date(1858, 11, 17) + timedelta(days=int(float(m)))).isoformat()[:7]
S = defaultdict(list); G = defaultdict(list)
for r in R("neowise.csv"): S[r["star"]].append((float(r["mjd"]), float(r["w1"]) - float(r["w2"]), float(r["w2"])))
for r in R("gaia.csv"): G[r["star"]].append((float(r["mjd"]), float(r["g_mag"])))
SLOW = ("J195415+254857", "J031121+631205"); BACK = "J231632+585525"
for s, v in S.items():
    v.sort()
    if s in SLOW:
        k = max(range(len(v)), key=lambda i: v[i][1]); print(f"{s}: W1-W2 {median(c for t, c, w in v[:4]):.2f} at first (4 visits from {day(v[0][0])}), peak {v[k][1]:.2f} in {day(v[k][0])}, {median(c for t, c, w in v[-4:]):.2f} in the last 4 visits; W2 {median(w for t, c, w in v[:4]):.2f} to {min(w for t, c, w in v):.2f}"); continue
    if s == BACK:
        m = [c for t, c, w in v if 57023 < t < 58484]; print(f"{s}: W1-W2 {v[0][1]:.2f} in {day(v[0][0])}, {median(m):.2f} from 2015 to 2018, {median(c for t, c, w in v[-4:]):.2f} in the last 4 visits; W2 {v[0][2]:.2f}, {median(w for t, c, w in v if 57023 < t < 58484):.2f}, {median(w for t, c, w in v[-4:]):.2f}"); continue
    f = lambda k: sum((c - mean(x[1] for x in p)) ** 2 for p in (v[:k], v[k:]) for t, c, w in p)
    k = min(range(2, len(v) - 1), key=f); a, b = v[:k], v[k:]
    g = [[m for t, m in G[s] if t < (v[k - 1][0] + v[k][0]) / 2], [m for t, m in G[s] if t >= (v[k - 1][0] + v[k][0]) / 2]]; w = [f"{min(x):.2f} to {max(x):.2f}" if x else "no data" for x in g]
    print(f"{s}: W1-W2 {median(c for t, c, w_ in a):.2f} until {day(a[-1][0])}, {median(c for t, c, w_ in b):.2f} from {day(b[0][0])}; W2 {median(x[2] for x in a):.2f} to {median(x[2] for x in b):.2f}; Gaia G before {w[0]}, after {w[1]}")
u = R("unwise_j111317.csv"); q = lambda k, p: mean(float(r[k]) for r in p)
print(f"J111317-583545 on unWISE coadds: W2 flux after/before {q('w2_flux', u[4:]) / q('w2_flux', u[:4]):.2f}, W1 {q('w1_flux', u[4:]) / q('w1_flux', u[:4]):.2f} (upper limits, the aperture also holds light of a brighter neighbor)")
