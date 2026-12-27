#!/usr/bin/env python3
"""Stacks the [O III] line flux in SDSS spectra of unrelated objects around two hot stars. Needs numpy."""
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); rows = list(csv.DictReader(open(os.path.join(H, "sdss_fibres.csv"))))
STAR = {r["name"]: (float(r["ra_deg"]), float(r["dec_deg"])) for r in csv.DictReader(open(os.path.join(H, "catalog.csv")))}
def stack(v, e):
    k = (e > 0) & (e < 3 * np.median(e)) & (abs(v) < 6 * np.median(e) + 3 * e); w = 1 / e[k] ** 2
    m, s = (v[k] * w).sum() / w.sum(), w.sum() ** -0.5
    return f"{m:.2f} +- {s:.2f} ({m / s:.1f} sigma)"
for field in ("KUV 03459+0037", "GD 300"):
    a = np.array([[float(r[k]) for k in ("ra_deg", "dec_deg", "f5007", "e5007", "f4959", "e4959")] for r in rows if r["field"] == field])
    ra, de = STAR[field]; x = (a[:, 0] - ra) * np.cos(np.radians(de)) * 60; y = (a[:, 1] - de) * 60; d = np.hypot(x, y); pa = np.degrees(np.arctan2(x, y)) % 360
    if field == "GD 300": sel = [("trail, position angle 7 to 97", (d < 24) & (pa > 7) & (pa <= 97))] + [(f"position angle {b} to {(b + 90) % 360}", (d < 24) & ((pa - b) % 360 > 0) & ((pa - b) % 360 <= 90)) for b in (97, 187, 277)] + [("beyond 24 arcmin", d >= 24)]
    else: sel = [(f"{lo} to {hi} arcmin", (d >= lo) & (d < hi)) for lo, hi in ((0, 9), (9, 16), (16, 30), (30, 60))]
    for name, q in sel: print(f"{field} | {name} | {q.sum()} spectra | 5007 {stack(a[q, 2], a[q, 3])} | 4959 {stack(a[q, 4], a[q, 5])}")
