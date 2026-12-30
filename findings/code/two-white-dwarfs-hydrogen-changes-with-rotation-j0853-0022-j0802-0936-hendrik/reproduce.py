"""Measures hydrogen and helium in the nightly SDSS-V spectra and folds the single exposures on the rotation period."""
import csv
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PERIOD = {"J0853": 5.88792, "J0802": 9.6305}
LINES = {"H beta": (4862.7, 55, 110), "H gamma": (4341.7, 40, 80), "He I 4471": (4472.7, 22, 55)}


def width(w, f, v, line, half, outer):
    """Equivalent width against a straight line through both sides, error scaled to the scatter there."""
    k = (abs(w - line) < half) & (v > 0)
    c = (abs(w - line) > half + 3) & (abs(w - line) < outer) & (v > 0)
    q = np.polyfit(w[c] - line, f[c], 1, w=np.sqrt(v[c]))
    level, step = np.polyval(q, w - line), np.gradient(w)
    scale = max(1, np.std(((f - level) * np.sqrt(v))[c]))
    return ((1 - f / level) * step)[k].sum(), scale * np.sqrt((step[k] ** 2 / v[k] / level[k] ** 2).sum())


nights = {}
for r in csv.DictReader(open(os.path.join(HERE, "nights.csv"))):
    nights.setdefault((r["star"], r["mjd"]), []).append([float(r[x]) for x in ("wavelength_angstrom", "flux", "inverse_variance")])
result = {}
for key, rows in nights.items():
    w, f, v = np.array(rows).T
    result[key] = {n: width(w, f, v, *p) for n, p in LINES.items()}
    print(*key, ", ".join(f"{n} {x:.1f} +- {e:.1f} A" for n, (x, e) in result[key].items()))
for star in PERIOD:
    m = sorted(k for k in result if k[0] == star)
    for n in LINES:
        (x0, e0), (x1, e1) = result[m[0]][n], result[m[-1]][n]
        print(f"{star} {n}: {m[0][1]} to {m[-1][1]} changes by {(x1 - x0) / np.hypot(e0, e1):+.1f} sigma")
rows = list(csv.DictReader(open(os.path.join(HERE, "exposures.csv"))))
for star, period in PERIOD.items():
    q = [r for r in rows if r["star"] == star]
    t, h, eh, he, ee = (np.array([float(r[x]) for r in q]) for x in ("bjd_tdb", "hydrogen", "hydrogen_error", "helium", "helium_error"))
    print(f"{star}: {len(q)} spectra, correlation of hydrogen and helium {np.corrcoef(h, he)[0, 1]:+.2f}")
    if len(q) < 10:
        continue
    for name, y, e in (("hydrogen", h, eh), ("helium", he, ee)):
        p = 2 * np.pi * (t - 2459200) * 24 / period
        A = np.c_[np.ones(len(t)), np.cos(p), np.sin(p)] / e[:, None]
        s = np.linalg.lstsq(A, y / e, rcond=None)[0]
        flat = (((y - np.average(y, weights=e ** -2)) / e) ** 2).sum()
        print(f"  {name}: half amplitude {100 * np.hypot(s[1], s[2]):.1f} %, highest at phase {np.arctan2(s[2], s[1]) / 2 / np.pi % 1:.2f}, chi2 {flat:.0f} constant, {((y / e - A @ s) ** 2).sum():.0f} with rotation")
