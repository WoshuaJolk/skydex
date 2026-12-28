#!/usr/bin/env python3
"""Period search and folded curves for five white dwarfs. Needs numpy. Writes folded.csv.
Gaia stars are searched blind from 4 to 48 min; WD J1701+3308 is searched in the ZTF points within 6 cycles/day of its period."""
import csv, math, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__))
R = [r for r in csv.DictReader(open(os.path.join(H, "catalog.csv")))]
def power(t, y, w, f, n=4000):
    out = []
    for a in range(0, len(f), n):
        x = 2 * np.pi * np.outer(f[a:a + n], t); c, s = np.cos(x), np.sin(x)
        C, S = c @ w, s @ w; yc, ys = c @ (w * y), s @ (w * y); cc = (c * c) @ w - C * C; ss = (s * s) @ w - S * S; cs = (c * s) @ w - C * S
        out.append((ss * yc**2 + cc * ys**2 - 2 * cs * yc * ys) / (cc * ss - cs**2))
    return np.concatenate(out) / (w @ (y * y))
rows = []
for r in R:
    s, P = r["short"], float(r["period_min"]); z = s == "J1701"
    d = list(csv.DictReader(open(os.path.join(H, "ztf_J1701.csv" if z else f"gaia/gaia_{s}.csv")))); k = list(d[0])
    t, y, e = (np.array([float(q[c]) for q in d]) for c in k[:3]); t = t - t.mean(); w = 1 / e**2; w /= w.sum(); y = y - w @ y; T = np.ptp(t); f0 = 1440 / P
    f = np.arange(f0 - .3, f0 + .3, .15 / T) if z else np.arange(30, 360, .15 / T)
    p = power(t, y, w, f, 400 if z else 4000); b = f[p.argmax()]; g = np.linspace(b - .3 / T, b + .3 / T, 61); b = g[power(t, y, w, g).argmax()]
    x = 2 * np.pi * b * t; A = np.c_[np.cos(x), np.sin(x), np.ones(len(t))] / e[:, None]; q = np.linalg.lstsq(A, y / e, rcond=None)[0]; amp = math.hypot(q[0], q[1])
    fap = math.log10(len(f)) + (len(t) - 3) / 2 * math.log10(1 - p.max())
    print(f"{r['name']}: {'ZTF ' if z else 'Gaia'} {len(t):5d} points, best period {1440 / b:.4f} min, half range {amp:.1f} %, log10 false-alarm chance {fap:.0f}")
    ph = (b * t - math.atan2(q[1], q[0]) / 2 / np.pi) % 1; m = 10
    for i in range(m):
        j = np.floor(ph * m) == i
        if j.sum() > 1: v = 1 / e[j]**2; rows.append([r["name"], round((i + .5) / m, 3), round(float(v @ y[j] / v.sum()), 2), round(max(float(v.sum()**-.5), float(np.std(y[j]) / j.sum()**.5)), 2), int(j.sum())])
with open(os.path.join(H, "folded.csv"), "w", newline="") as o: csv.writer(o).writerows([["object", "phase", "flux_percent", "err_percent", "n"]] + rows)
