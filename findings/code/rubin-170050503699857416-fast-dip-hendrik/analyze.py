#!/usr/bin/env python3
"""Nightly weighted mean fluxes from Rubin photometry. Needs numpy."""
import csv, os
import numpy as np
r = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "photometry.csv"))))
M = {}
for kind in ("diff", "science"):
    for b in "gri":
        v = np.array([(float(x["mjd"]), float(x[kind + "_flux_njy"]), float(x[kind + "_err_njy"])) for x in r if x["band"] == b and x[kind + "_flux_njy"]])
        for n in range(61095, 61099):
            q = v[(v[:, 0] >= n) & (v[:, 0] < n + 1)]
            if not len(q): continue
            w = 1 / q[:, 2] ** 2; m = (q[:, 1] * w).sum() / w.sum(); e = w.sum() ** -.5; c = np.sqrt((w * (q[:, 1] - m) ** 2).sum() / max(1, len(q) - 1))
            M[kind, b, n] = (q[:, 0].mean(), m, e)
            print(f"{kind} {b} MJD {q[:, 0].mean():.2f}: {m:.0f} +- {e:.0f} nJy ({len(q)} images, scatter/error {c:.2f})")
for kind in ("diff", "science"):
    for b in "gi":
        a, c = M[kind, b, 61095], M[kind, b, 61096]; d = M[kind, b, 61098]
        print(f"{kind} {b}: drop to {100 * c[1] / a[1]:.0f} percent in {24 * (c[0] - a[0]):.0f} hours, then up by {100 * (d[1] / c[1] - 1):.0f} percent in {d[0] - c[0]:.1f} days")
