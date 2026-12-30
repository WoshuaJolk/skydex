"""Search the orbit in the velocity table and check half and twice the period."""
import csv, os
import numpy as np
D = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(D, "velocities.csv"))))
def fit(t, y, e, P):
    a = 2 * np.pi * t / P; A = np.c_[np.ones(len(t)), np.sin(a), np.cos(a)] / e[:, None]
    b = np.linalg.lstsq(A, y / e, rcond=None)[0]
    return (((A @ b) - y / e) ** 2).sum(), np.hypot(b[1], b[2])
for s in dict.fromkeys(r["star"] for r in rows):
    q = [r for r in rows if r["star"] == s]; t, v, e = (np.array([float(r[k]) for r in q]) for k in ("mjd", "velocity_km_s", "error_km_s"))
    f = np.arange(1 / 400, 1 / 10, 2e-6); c = np.array([fit(t, v, e, 1 / x)[0] for x in f]); P = 1 / f[c.argmin()]
    print(s, "visits", len(t))
    for p, n in ((P, "best"), (P / 2, "half"), (2 * P, "double")):
        x, K = fit(t, v, e, p); print("  %-6s %8.2f days  chi2 %7.1f  K %.1f km/s  mass function %.2f Msun" % (n, p, x, K, 1.036e-7 * K ** 3 * p))
p = os.path.join(D, "photometry.csv")
if os.path.exists(p):
    rows = list(csv.DictReader(open(p)))
    for b in dict.fromkeys(r["band"] for r in rows):
        q = [r for r in rows if r["band"] == b]; t, m = (np.array([float(r[k]) for r in q]) for k in ("mjd", "mag"))
        f = np.arange(1 / 150, 1 / 5, 5e-6); c = np.array([fit(t, m, np.ones(len(t)), 1 / x)[0] for x in f]); i = c.argmin()
        print("  brightness %-7s best period %.2f days, half amplitude %.3f mag" % (b, 1 / f[i], fit(t, m, np.ones(len(t)), 1 / f[i])[1]))
