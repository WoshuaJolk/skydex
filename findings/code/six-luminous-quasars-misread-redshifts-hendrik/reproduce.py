"""Fits the H alpha line in the SPHEREx photometry of six quasars, for all data and per pass."""
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
# name, rough line position in micrometers, first day of the second pass (MJD), catalog redshift
LIST = [("J1506+2759", 2.70, 60950, 0.96), ("J0235-6052", 3.29, 60914, 0.58), ("J1300-0158", 2.39, 60950, 1.26),
        ("J1433+0852", 3.13, 60970, 1.69), ("J1231-0819", 2.70, 60950, 0.49), ("J1608-0000", 2.94, 60980, 0.86)]


def fit(w, f, e, w0):
    k = (w > 0.85 * w0) & (w < 1.18 * w0)
    w, f, e = w[k], f[k], np.hypot(e[k], 0.05 * f[k])
    cont = np.array([np.ones(k.sum()), w - w0]).T
    best = None
    for c in np.arange(0.96 * w0, 1.04 * w0, 0.002):
        for s in np.arange(0.02, 0.09, 0.005):
            a = np.c_[cont, np.exp(-0.5 * ((w - c) / s) ** 2)]
            p = np.linalg.lstsq(a / e[:, None], f / e, rcond=None)[0]
            x = (((f - a @ p) / e) ** 2).sum()
            if best is None or x < best[0]:
                best = (x, c, p[2] / p[0])
    p = np.linalg.lstsq(cont / e[:, None], f / e, rcond=None)[0]
    return best, (((f - cont @ p) / e) ** 2).sum(), k.sum()


for name, w0, split, zcat in LIST:
    w, f, e, t = np.loadtxt(os.path.join(HERE, f"infrared_{name}.csv"), delimiter=",", skiprows=1).T
    for label, k in (("both passes", t > 0), ("first pass", t < split), ("second pass", t > split)):
        (x, c, h), x0, n = fit(w[k], f[k], e[k], w0)
        print(f"{name} {label:12s} line {c:.3f} um  z = {c / 0.65646 - 1:.2f} (catalog {zcat})  height {h:.1f} x continuum  chi2 {x:.0f}, without line {x0:.0f}, {n} points")
