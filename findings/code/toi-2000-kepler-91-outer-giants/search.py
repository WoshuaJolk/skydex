#!/usr/bin/env python3
"""Search many stars for slow velocity changes caused by an outer companion.

  python3 search.py velocities.csv inner_planets.csv [out.csv]

velocities.csv: host, bjd, velocity (m/s), error, instrument (one label per spectrograph, era and mask)
inner_planets.csv: host, period_d, transit_bjd, e, omega_deg, K_ms (known planets; leave a star out if it has none)
Input comes from the public ESO, TNG and DACE archives (see README.md); the results of the
real runs are host_search.csv (193 hot Jupiter hosts) and control_search.csv (240 ordinary HARPS stars).
Compares: no companion, straight line, curve, circular orbit (20 to 12,000 d) by BIC, counting nights rather than spectra.
Rule fixed before looking: gain above 10 and amplitude above 3 times the extra scatter.
In the real runs, HARPS zero points before and after June 2015 were tied by a shift measured on quiet stars
(+13 to +17 m/s, 5 m/s uncertainty); here every label has its own free zero point.
Licence: MIT.
"""
import sys
from multiprocessing import Pool
import numpy as np, pandas as pd
from scipy.optimize import minimize


def solve(A, p, y, e2, ii, lj):
    v = e2 + np.exp(2 * lj)[ii]; N = (A.T / v) @ A + np.diag(p); x = np.linalg.solve(N, (A.T / v) @ y); r = y - A @ x
    return -.5 * (r * r / v).sum() - .5 * (p * x * x).sum() - .5 * np.log(v).sum() - .5 * (((lj - np.log(8)) / 1.2)**2).sum(), x


def one(job):
    g, pl = job; t = g.bjd.values; nights = len(np.unique(np.floor(t - .2)))
    n = g.groupby('instrument').size(); g = g[g.instrument.isin(n[n >= 2].index)]; t = g.bjd.values
    if nights < 4 or len(t) < 5 or np.ptp(t) < 200: return None
    ins = list(g.instrument.unique()); ii = np.array([ins.index(i) for i in g.instrument]); y = g.velocity.values - np.median(g.velocity); e2 = g.error.values**2
    X = [(ii == i).astype(float) for i in range(len(ins))]; p = [0.] * len(ins)
    for q in pl.itertuples():
        a = 2 * np.pi * (t - q.transit_bjd) / q.period_d; s = max(.05, q.e if q.e > .08 else .03) * q.K_ms; X += [np.sin(a), np.cos(a), np.sin(2 * a), np.cos(2 * a)]; p += [0, 0, 1 / s**2, 1 / s**2]
    X = np.column_stack(X); p = np.array(p)
    def fit(ex):
        A = np.column_stack([X, *ex]); q = np.r_[p, np.zeros(len(ex))] + 1e-12
        r = minimize(lambda l: -solve(A, q, y, e2, ii, l)[0], np.full(len(ins), np.log(8.)), method='L-BFGS-B', bounds=[(-2, 7)] * len(ins)); return (*solve(A, q, y, e2, ii, r.x), r.x)
    L0, _, l0 = fit([]); s = (t - t.mean()) / 365.25; ln = np.log(nights); a = fit([s]); b = fit([s, s * s]); best = (-9e9, 0)
    for P in np.exp(np.arange(np.log(20), np.log(min(12000, 2 * np.ptp(t) + 200)), .03)):
        A = np.column_stack([X, np.sin(2 * np.pi * t / P), np.cos(2 * np.pi * t / P)]); best = max(best, (solve(A, np.r_[p, 0, 0] + 1e-12, y, e2, ii, l0)[0], P))
    P = best[1]; c = fit([np.sin(2 * np.pi * t / P), np.cos(2 * np.pi * t / P)]); K = np.hypot(*c[1][-2:]); gain = [2 * (a[0] - L0) - ln, 2 * (b[0] - L0) - 2 * ln, 2 * (c[0] - L0) - 3 * ln]
    return dict(host=g.host.iloc[0], spectra=len(t), nights=nights, span_yr=np.ptp(t) / 365.25, gain_line=gain[0], gain_curve=gain[1], gain_orbit=gain[2], slope_ms_yr=a[1][-1], period_d=P, amplitude_ms=K, scatter_ms=np.exp(c[2]).max(), passes=max(gain) > 10 and K > 3 * np.exp(c[2]).max())


if __name__ == '__main__':
    if len(sys.argv) < 3: sys.exit(__doc__)
    v = pd.read_csv(sys.argv[1]).sort_values('bjd'); q = pd.read_csv(sys.argv[2])
    with Pool() as p: o = pd.DataFrame([x for x in p.map(one, [(g, q[q.host == h]) for h, g in v.groupby('host')]) if x])
    print(len(o), 'stars searched,', int(o.passes.sum()), 'pass'); o.round(3).to_csv(sys.argv[3] if len(sys.argv) > 3 else 'search_out.csv', index=False)
