"""Light-travel-time orbit fitted to my own TESS + ZTF eclipse timings of TIC 130157843.

Model: minutes_late = c0 + c1*(t-3000)/1000 + K*[(1-e^2)/(1+e cos v) sin(v+w) + e sin w].
A jitter term is added in quadrature to each data set so that reduced chi2 = 1.
Also: same fit with TESS only, and the forecast swing 4405 -> 5060 BTJD
(Jan 2027 -> Oct 2028), which Zenodo 25774252 gives as about -24 min (10 to 28 min early).
Usage: python fit130.py <outdir with tim130_r2.0.json and ztf130.json>
"""
import sys, os, json
import numpy as np
from scipy.optimize import least_squares

D = sys.argv[1]
T = json.load(open(os.path.join(D, 'tim130_r2.0.json')))['rows']
Z = [r for r in json.load(open(os.path.join(D, 'ztf130.json'))) if not r['edge'] and r['depth_scale'] > 0.3]
tt, yt, et = (np.array([r[k] for r in T]) for k in ('t_mid', 'comb', 'ecomb'))
tz, yz, ez = (np.array([r[k] for r in Z]) for k in ('t_mid', 'shift', 'err'))


def ltte(t, P, e, w, tp, K):
    M = 2 * np.pi * (t - tp) / P; E = M.copy()
    for _ in range(50):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    v = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))
    return K * ((1 - e * e) / (1 + e * np.cos(v)) * np.sin(v + w) + e * np.sin(w))


def model(q, t):
    P, e, w, tp, K, c0, c1 = q
    return c0 + c1 * (t - 3000) / 1000 + ltte(t, P, e, w, tp, K)


def fit(t, y, s, starts):
    best = None
    for st in starts:
        try:
            u = least_squares(lambda q: (y - model(q, t)) / s, st,
                              bounds=([1200, 0, -10, 0, 0, -100, -100], [6000, .9, 10, 9000, 100, 100, 100]))
        except Exception:
            continue
        if best is None or u.cost < best.cost:
            best = u
    return best


starts = [[P, e, w, tp, 12, 0, 0] for P in (2000, 2400, 2800, 3300) for e in (.1, .4, .7)
          for w in (-2, 0, 2) for tp in (3000, 3700)]
out = {}
for name, use_z in (('tess_only', False), ('tess_ztf', True)):
    jt, jz = 0.0, 0.0
    for it in range(6):                      # iterate jitter
        st = np.hypot(et, jt); sz = np.hypot(ez, jz)
        t = np.r_[tt, tz] if use_z else tt; y = np.r_[yt, yz] if use_z else yt
        s = np.r_[st, sz] if use_z else st
        b = fit(t, y, s, starts)
        rt = yt - model(b.x, tt); rz = yz - model(b.x, tz)
        n = 7
        jt = np.sqrt(max(np.sum(rt ** 2) / max(len(rt) - n * len(rt) / len(t), 1) - np.mean(et ** 2), 0))
        if use_z:
            jz = np.sqrt(max(np.sum(rz ** 2) / max(len(rz) - n * len(rz) / len(t), 1) - np.mean(ez ** 2), 0))
    P, e, w, tp, K, c0, c1 = b.x
    sw = float(model(b.x, np.array([5060.]))[0] - model(b.x, np.array([4405.]))[0])
    # crude spread: refit on resampled data (bootstrap with jitter)
    rng = np.random.default_rng(1); sws, Ps, es = [], [], []
    for k in range(60):
        yb = model(b.x, t) + rng.normal(0, 1, len(t)) * s
        bb = fit(t, yb, s, [b.x] + starts[::9])
        sws.append(model(bb.x, np.array([5060.]))[0] - model(bb.x, np.array([4405.]))[0]); Ps.append(bb.x[0]); es.append(bb.x[1])
    out[name] = dict(P_d=P, P_yr=P / 365.25, e=e, w=w, tp=tp, K_min=K, c0=c0, c1=c1, jitter_tess=jt, jitter_ztf=jz,
                     chi2=2 * b.cost, n=len(t), swing_4405_5060=sw,
                     swing_95=list(np.percentile(sws, [2.5, 97.5])), P_yr_95=list(np.percentile(Ps, [2.5, 97.5]) / 365.25),
                     e_95=list(np.percentile(es, [2.5, 97.5])),
                     ztf_resid=[float(x) for x in rz], tess_resid=[float(x) for x in rt])
    print(name, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in out[name].items() if 'resid' not in k})
json.dump(out, open(os.path.join(D, 'fit130.json'), 'w'), indent=1, default=float)
