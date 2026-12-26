"""Which period fits planet c? Two circular planets plus star activity (quasi-periodic Gaussian process).
Needs numpy, scipy. Runs in under a minute. Data: CARMENES DR1 velocities (Ribas et al. 2023), column AVC."""
import csv, os
import numpy as np
from scipy.linalg import cholesky, solve_triangular
from scipy.optimize import minimize
H = os.path.dirname(os.path.abspath(__file__))
R = np.array([[float(r[k]) for k in ("BJD", "AVC", "E_AVC")] for r in csv.DictReader(open(os.path.join(H, "carmenes_rv.csv")))])
t, y, e = R[:, 0] - 2458000, R[:, 1], R[:, 2]
DT = np.abs(t[:, None] - t)
LO, HI = np.log([.05, 70, 20, .1, .05]), np.log([15, 130, 3000, 5, 8])
START = np.log([[3, 95, 150, .5, 1.], [2, 92, 600, .8, 1.5], [2.5, 100, 50, .4, 1.]])

def cov(p):
    h, P, le, w, s = np.exp(np.clip(p, LO, HI))
    return h * h * np.exp(-DT**2 / 2 / le**2 - np.sin(np.pi * DT / P)**2 / 2 / w**2) + np.diag(e * e + s * s)

def like(p, periods):
    B = [np.ones(len(t))]
    for P in periods:
        a = 2 * np.pi * t / P
        B += [np.cos(a), np.sin(a)]
    C = cholesky(cov(p), lower=True)
    Y = solve_triangular(C, np.c_[y, np.array(B).T], lower=True)
    q = np.linalg.lstsq(Y[:, 1:], Y[:, 0], rcond=None)[0]
    r = Y[:, 0] - Y[:, 1:] @ q
    return -.5 * r @ r - np.log(np.diag(C)).sum() - .5 * len(y) * np.log(2 * np.pi), q

def fit(periods):
    pen = lambda p: 1e3 * np.sum(np.clip(LO - p, 0, None)**2 + np.clip(p - HI, 0, None)**2)
    best = min((minimize(lambda p: -like(p, periods)[0] + pen(p), s, method="L-BFGS-B") for s in START), key=lambda r: r.fun)
    return like(best.x, periods)

out = {}
for name, Pb, Pc in (("no planet c", 2.30516, None), ("c at 8.0515 d (published)", 2.30537, 8.05153), ("c at 0.88949 d (this work)", 2.30516, 0.889488)):
    l, q = fit([Pb] + ([Pc] if Pc else []))
    out[name] = l
    print("%-28s ln L = %.1f%s" % (name, l, "" if Pc is None else "   K = %.2f m/s" % np.hypot(q[3], q[4])))
v = list(out.values())
print("0.8895 d beats 8.05 d by %.1f in ln L" % (v[2] - v[1]))
