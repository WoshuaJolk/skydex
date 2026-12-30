"""ZTF-only test for TIC 130157843: does ZTF by itself prefer the eclipse-time swing?
Compares ZTF season timings with (a) a straight line (steady clock) and (b) the TESS+ZTF orbit
shape with only its zero point refitted, and (c) the orbit shape fitted to TESS only with P, e fixed
to the author's 7.1 yr, 0.6 (w, tp, K free), then compared with ZTF.
Usage: python ztfonly130.py <outdir>"""
import sys, os, json
import numpy as np
from scipy.optimize import least_squares
D = sys.argv[1]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fit130.py')).read()
exec('def ltte(' + src.split('def ltte(')[1].split('def model(')[0])
F = json.load(open(os.path.join(D, 'fit130.json')))['tess_ztf']
Z = [r for r in json.load(open(os.path.join(D, 'ztf130.json'))) if not r['edge'] and r['depth_scale'] > 0.3]
T = json.load(open(os.path.join(D, 'tim130_r2.0.json')))['rows']
tz, yz, ez = (np.array([r[k] for r in Z]) for k in ('t_mid', 'shift', 'err'))
tt, yt, et = (np.array([r[k] for r in T]) for k in ('t_mid', 'comb', 'ecomb'))
sz = np.hypot(ez, F['jitter_ztf'])
def chi_lin(y, s, X):
    c, *_ = np.linalg.lstsq(X / s[:, None], y / s, rcond=None); return float(np.sum(((y - X @ c) / s) ** 2))
X = np.c_[np.ones_like(tz), (tz - 3000) / 1000]
lin = chi_lin(yz, sz, X)
shape = ltte(tz, F['P_d'], F['e'], F['w'], F['tp'], F['K_min'])
orb = chi_lin(yz, sz, np.c_[X, shape])
# (c) TESS-only with author's P, e
P, e = 7.1 * 365.25, 0.6; st = np.hypot(et, 0.7)
best = None
for w in np.linspace(-3, 3, 7):
    for tp in np.linspace(1500, 1500 + P, 8):
        u = least_squares(lambda q: (yt - q[3] - q[4] * (tt - 3000) / 1000 - ltte(tt, P, e, q[0], q[1], q[2])) / st, [w, tp, 12, 0, 0])
        if best is None or u.cost < best.cost: best = u
w, tp, K, c0, c1 = best.x
pred = c0 + c1 * (tz - 3000) / 1000 + ltte(tz, P, e, w, tp, K)
chi_c = float(np.sum(((yz - pred - np.average(yz - pred, weights=sz ** -2)) / sz) ** 2))
sw = float((ltte(np.array([5060.]), P, e, w, tp, K) - ltte(np.array([4405.]), P, e, w, tp, K))[0] + c1 * 0.655)
res = dict(n_ztf=len(tz), jitter=F['jitter_ztf'], chi2_steady_clock=lin, chi2_orbit_shape=orb, dchi2=lin - orb,
           tess_only_authorPe=dict(w=w, tp=tp, K=K, chi2_tess=2 * best.cost, chi2_ztf_pred=chi_c, swing_4405_5060=sw))
print(json.dumps(res, indent=1, default=float))
json.dump(res, open(os.path.join(D, 'ztfonly130.json'), 'w'), indent=1, default=float)
