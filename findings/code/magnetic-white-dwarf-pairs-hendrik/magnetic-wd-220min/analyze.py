#!/usr/bin/env python3
# Eclipses and the i band hump of Rubin 313862203195261039. Needs numpy.
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = list(csv.DictReader(open(os.path.join(H, "rubin_lightcurve.csv"))))
t = np.array([float(x["bjd_tdb_minus_2400000.5"]) for x in R]); b = np.array([x["band"] for x in R]); F = np.array([float(x["flux_over_median"]) for x in R]); S = np.array([float(x["err"]) for x in R])
T0 = 61200.070239; P = 0.15307953
def box(p, w=0.036):
    ph = (t / p) % 1; o = np.argsort(ph); q = np.r_[ph[o], ph[o] + 1]; W = 1 / (S ** 2 + 0.05 ** 2); y = ((1 - F) * W)[o]; W = W[o]; n = len(t)
    cy, cw = np.r_[0, np.cumsum(np.r_[y, y])], np.r_[0, np.cumsum(np.r_[W, W])]; k = np.searchsorted(q, q[:n] + w)
    return ((cy[k] - cy[:n]) / np.sqrt(cw[k] - cw[:n])).max()
g = P * (1 + np.linspace(-1e-4, 1e-4, 4001)); s = np.array([box(x) for x in g]); print(f"Box search around the period: best {g[s.argmax()] * 1440:.4f} min, score {s.max():.1f}")
E = np.round((t - T0) / P); ph = (t - T0) / P - E; e = abs(ph) < 0.017
print(f"Exposures {len(t)} on {len(np.unique(np.floor(t)))} nights; eclipses covered: {len(np.unique(E[e]))}")
for k in "griz":
    v = e & (b == k); print(f"Flux in eclipse, {k}: {np.median(F[v]) / np.median(F[(b == k) & (ph < -0.03) & (ph > -0.3)]):.2f} of the level before eclipse (n={v.sum()})")
v = (b == "g") & (abs(ph) < 0.05) | (b == "i") & (abs(ph) < 0.05); d = ph * P * 1440
for k in "griz":
    a = [np.median(F[(b == k) & (ph > x) & (ph < y)]) for x, y in ((-0.3, -0.05), (0.15, 0.3))]; print(f"Phase 0.15 to 0.30 against -0.30 to -0.05, {k}: {a[1] / a[0]:.3f}")
for n, x, y in (("before MJD 61150", 0, 61150), ("after MJD 61330", 61330, 70000)):
    m = (b == "i") & (t > x) & (t < y); print(f"i band hump {n}: {np.median(F[m & (ph > 0.15) & (ph < 0.3)]) / np.median(F[m & (ph > -0.3) & (ph < -0.05)]):.3f} (n={m.sum()})")
D = list(csv.DictReader(open(os.path.join(H, "desi_spectra.csv"))))
def sp(k, l, h):
    v = np.array([(float(x["flux_1e-17"]), float(x["err"])) for x in D if x["exposure"] == k and l < float(x["wavelength_a"]) < h]); w = 1 / v[:, 1] ** 2; return (v[:, 0] * w).sum() / w.sum(), w.sum() ** -0.5
for k, n in (("sv3dark", "phase 0.04"), ("sv3bright", "phase 0.47")):
    for l, h in ((7000, 7600), (7800, 8500), (8700, 9300)):
        a, c = sp(k, l, h), sp("maindark", l, h); print(f"DESI {l} to {h} A, {n} minus phase -0.19: {a[0] - c[0]:.3f} +- {(a[1] ** 2 + c[1] ** 2) ** 0.5:.3f} (level {c[0]:.2f}, 1e-17 erg/s/cm2/A)")
print("Field for a hump at 8210 A: " + ", ".join(f"{1.071e4 / 8210 / n * 100:.0f} MG (harmonic {n})" for n in (1, 2, 3)))
