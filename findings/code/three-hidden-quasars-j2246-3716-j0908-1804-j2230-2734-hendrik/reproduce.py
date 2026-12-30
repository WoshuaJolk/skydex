"""Fits the H alpha line in the SPHEREx photometry of three quasars, for all data and per pass, and estimates the infrared luminosity."""
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
# name, rough line position in micrometers, days (MJD) that separate the passes, WISE W3 and W4 (Vega magnitudes, AllWISE)
LIST = [("J2246-3716", 2.60, [60900], 7.019, 4.634), ("J0908-1804", 2.61, [60900, 61100], 7.042, 4.916), ("J2230+2734", 2.94, [60950], 8.362, 5.898)]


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


def distance_cm(z, h=67.66, om=0.3097):
    x = np.linspace(0, z, 4000)
    y = 1 / np.sqrt(om * (1 + x) ** 3 + 1 - om)
    return (1 + z) * 299792.458 / h * ((y[1:] + y[:-1]) / 2 * np.diff(x)).sum() * 3.0857e24


for name, w0, split, w3, w4 in LIST:
    w, f, e, t = np.loadtxt(os.path.join(HERE, f"infrared_{name}.csv"), delimiter=",", skiprows=1).T
    n_pass = np.searchsorted(split, t)
    for j in [None, *range(len(split) + 1)]:
        k = t > 0 if j is None else n_pass == j
        near = k & (abs(w - w0) < 0.12)
        if near.sum() < 3:
            print(f"{name} pass {j + 1}: too few points at the line")
            continue
        (x, c, h), x0, n = fit(w[k], f[k], e[k], w0)
        z = c / 0.65646 - 1
        if j is None:
            z_all = z
        print(f"{name} {'all passes' if j is None else 'pass ' + str(j + 1):10s} line {c:.3f} um  z = {z:.2f}  height {h:.1f} x continuum  chi2 {x:.0f}, without line {x0:.0f}, {n} points")
    d = distance_cm(z_all)
    lum = [np.log10(4 * np.pi * d ** 2 * 2.998e14 / u * zero * 1e-23 * 10 ** (-0.4 * m)) for u, zero, m in ((11.56, 31.674, w3), (22.09, 8.363, w4))]
    x3, x4 = np.log(11.56 / (1 + z_all)), np.log(22.09 / (1 + z_all))
    print(f"   log nu L_nu at 3 um rest = {lum[0] + (lum[1] - lum[0]) * (np.log(3) - x3) / (x4 - x3):.2f}, at {np.exp(x4):.1f} um rest = {lum[1]:.2f} (erg/s)")
