#!/usr/bin/env python3
# Change of the Zeeman pattern between single SDSS exposures, and the field of J1034+0327. Needs numpy and scipy.
import csv, os, numpy as np
from scipy.optimize import curve_fit
R = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "spectra.csv"))))
L = {"Hb": (4862.7, 300), "blank": (5400, 250), "Ha": (6564.6, 380)}
def get(s, a, t): return np.array([[float(r[k]) for k in ("wavelength_a", "flux_1e-17", "err")] for r in R if r["star"] == s and r["arm"] == a and r["mjd_start"] == t]).T
def times(s): return sorted({r["mjd_start"] for r in R if r["star"] == s}, key=float)
def comp(s, a, t0, t1):
    p, q = get(s, a, t0), get(s, a, t1); m = np.intersect1d(p[0], q[0]); p, q = p[:, np.isin(p[0], m)], q[:, np.isin(q[0], m)]
    l0, h = L[a]; x = (p[0] - l0) / h; c = abs(x) > .75
    k = np.linalg.lstsq(np.stack([q[1], q[1] * x], 1)[c] / p[2][c][:, None], p[1][c] / p[2][c], rcond=None)[0]
    z = (p[1] - q[1] * (k[0] + k[1] * x)) ** 2 / (p[2] ** 2 + (k[0] * q[2]) ** 2); return z[~c].sum(), (~c).sum()
for s, i, j in (("J0914+0544", 1, 2), ("J0914+0544", 0, 2), ("J0752+1725", 0, 3), ("J0752+1725", 0, 5), ("J1034+0327", 0, 2), ("J1034+0327", 0, 3)):
    T = times(s); print(f"{s}: {T[i]} and {T[j]}:", ", ".join("%s chi2 %.0f for %d bins" % ((a,) + comp(s, a, T[i], T[j])) for a in L))
def model(w, l0, h, a, b, c, A1, A2, A3, s, B, d, e, W, D):
    k = 4.67e-7 * l0 ** 2 * B; g = lambda m, s: np.exp(-.5 * ((w - l0 - m) / s) ** 2); x = (w - l0) / h
    return a + b * x + c * x * x - A1 * g(d - k - e, s) - A2 * g(d, .8 * s) - A3 * g(d + k - e, s) - D * g(0, W)
for t in times("J1034+0327"):
    o = []
    for a in ("Hb", "Ha"):
        l0, h = L[a]; w, y, e = get("J1034+0327", a, t); m = np.median(y)
        P, V = curve_fit(lambda w, *p: model(w, l0, h, *p), w, y, sigma=e, p0=[m, 0, 0, .25 * m, .35 * m, .25 * m, 15, 6.9, 0, 3, 90, .1 * m],
                         bounds=([0, -9 * m, -9 * m, 0, 0, 0, 6, 5, -12, -3, 50, 0], [9 * m, 9 * m, 9 * m, m, m, m, 30, 9, 12, 14, 200, m]), maxfev=20000); o.append(f"{a} {P[7]:.2f} +- {V[7, 7] ** .5:.2f} MG")
    print("J1034+0327", t, ", ".join(o))
