#!/usr/bin/env python3
"""Outer planets of TOI-2000 and Kepler-91: velocities plus Gaia DR4 positions.

  python3 orbit.py drift   toi2000|kepler91      long-term drift, BIC, leave one night out
  python3 orbit.py gaia    toi2000|kepler91      does the velocity orbit fit Gaia's positions? noise and shuffle trials
  python3 orbit.py joint   toi2000|kepler91 [steps] [walkers]   joint orbit fit (emcee)
  python3 orbit.py spots   0|1 0|1 [live]        TOI-2000: star spots (quasi-periodic noise) with or without
                                                 a planet, without or with Gaia (needs dynesty)

Needs numpy, scipy, pandas, emcee. Reads the CSV files beside this script.
Velocities in m/s, times BJD (TDB); Gaia columns: years from 2017.5, scan angle, parallax factor,
position along the scan in mas and its error (one row per passage over Gaia's detectors).
Licence: MIT.
"""
import os, sys
os.environ.setdefault('OMP_NUM_THREADS', '1')
from multiprocessing import Pool
import numpy as np, pandas as pd
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__))
HOST = {  # star mass (Sun), parallax (mas), inner planets: period, transit time, e, omega (deg), speed (m/s)
    'toi2000': dict(M=1.08, plx=5.696, inner=[(3.09833, 2458855.2442, 0, 90., 4.59), (9.127055, 2459110.06588, .063, 196., 23.7)]),
    'kepler91': dict(M=1.31, plx=.775, inner=[(6.24668005, 2454969.38661, .0519, -57.2, 65.)])}


def anomaly(M, e):
    M = np.mod(M, 2 * np.pi); E = M + e * np.sin(M)
    for _ in range(30): E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return E


def true_anomaly(t, P, tp, e):
    E = anomaly(2 * np.pi * (t - tp) / P, e)
    return 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))


class Data:
    """Zero point of every spectrograph and the inner planets are linear terms, solved exactly each time."""
    def __init__(s, name, drop_night=None, drop_inst=None):
        s.name = name; s.h = HOST[name]; g = pd.read_csv(f'{HERE}/{name}_velocities.csv')
        if drop_night is not None: g = g[np.floor(g.bjd) != drop_night]
        if drop_inst: g = g[g.instrument != drop_inst]
        s.t = g.bjd.values; s.y = g.velocity.values; s.e2 = g.error.values**2; s.t0 = s.t.mean(); s.nights = np.unique(np.floor(s.t))
        s.ins = list(g.instrument.value_counts().index); s.ii = np.array([s.ins.index(i) for i in g.instrument]); s.nj = len(s.ins)
        X = [(s.ii == i).astype(float) for i in range(s.nj)]; pr = [0.] * s.nj
        for P, T, e, w, K in s.h['inner']:
            a = 2 * np.pi * (s.t - T) / P
            X += [np.sin(a), np.cos(a), np.sin(2 * a), np.cos(2 * a)]; pr += [0, 0, max(.03, e if e > .08 else 0) * K, max(.03, e if e > .08 else 0) * K]
        s.A = np.column_stack(X); s.prior = np.array([1 / p**2 if p else 0. for p in pr])
        a = pd.read_csv(f'{HERE}/{name}_gaia_transits.csv'); ty = a.years_from_2017p5.values
        s.at = ty * 365.25 + 2457936.875; s.sn, s.cs = np.sin(a.scan_angle_rad.values), np.cos(a.scan_angle_rad.values)
        s.B = np.c_[s.sn, s.cs, s.sn * ty, s.cs * ty, a.parallax_factor]; s.ay = a.position_mas.values; s.ae2 = a.error_mas.values**2

    def linear(s, y, v, extra=None, wide=300.):
        """log-likelihood with the linear terms marginalised under very wide priors"""
        A = s.A if extra is None else np.column_stack([s.A, *extra])
        N = (A.T / v) @ A + np.diag(np.r_[s.prior, np.zeros(A.shape[1] - len(s.prior))] + 1 / wide**2); b = (A.T / v) @ y
        L = np.linalg.cholesky(N); z = np.linalg.solve(L, b)
        return -.5 * ((y * y / v).sum() - z @ z) - .5 * np.log(v).sum() - np.log(np.diag(L)).sum()

    def best(s, extra=()):
        """best fit with extra linear terms: returns ln(likelihood), values, errors"""
        A = np.column_stack([s.A, *extra]); p = np.r_[s.prior, np.zeros(len(extra))] + 1e-12
        def f(lj, full=False):
            v = s.e2 + np.exp(2 * lj)[s.ii]; N = (A.T / v) @ A + np.diag(p); x = np.linalg.solve(N, (A.T / v) @ s.y); r = s.y - A @ x
            L = -.5 * (r * r / v).sum() - .5 * (p * x * x).sum() - .5 * np.log(v).sum() - .5 * (((lj - np.log(8)) / 1.2)**2).sum()
            return (L, x, np.sqrt(np.diag(np.linalg.inv(N)))) if full else -L
        return f(minimize(f, np.full(s.nj, np.log(8.)), method='L-BFGS-B', bounds=[(-2, 7)] * s.nj).x, True)

    def drift(s):
        t = (s.t - s.t0) / 365.25; n = np.log(len(s.nights)); L0 = s.best()[0]; a = s.best([t]); b = s.best([t, t * t])
        return 2 * (a[0] - L0) - n, 2 * (b[0] - L0) - 2 * n, a[1][-1], a[2][-1]

    def sky(s, P, e, w, tp, K, ci, O):
        """star's motion along Gaia's scan direction (mas) for one orbit"""
        E = anomaly(2 * np.pi * (s.at - tp) / P, e); X = np.cos(E) - e; Y = np.sqrt(1 - e * e) * np.sin(E)
        a0 = K * P * 86400 * np.sqrt(1 - e * e) / (2 * np.pi) / 1.495978707e11 / np.sqrt(1 - ci * ci) * s.h['plx']
        cw, sw, cO, sO = np.cos(w), np.sin(w), np.cos(O), np.sin(O)
        return a0 * (((cw * sO + sw * cO * ci) * X + (-sw * sO + cw * cO * ci) * Y) * s.sn + ((cw * cO - sw * sO * ci) * X + (-sw * cO - cw * sO * ci) * Y) * s.cs)

    def gaia(s, ja, move=0.):
        va = s.ae2 + ja**2; r = s.ay - move; N = (s.B.T / va) @ s.B; b = (s.B.T / va) @ r
        return -.5 * ((r * r / va).sum() - b @ np.linalg.solve(N, b)) - .5 * np.log(va).sum() - .5 * np.linalg.slogdet(N)[1]

    # x: ln P, sqrt(e) cos w, sqrt(e) sin w, mean anomaly, ln K, cos i, node, ln(Gaia scatter), ln(scatter of each spectrograph)
    def lnpost(s, x, use_gaia=True):
        lP, h, k, M0, lK, ci, O, lja = x[:8]; lj = x[8:]; e = h * h + k * k
        if not (np.log(60) < lP < np.log(30000) and e < .95 and abs(ci) < 1 and -1 < lK < 6.5 and -8 < lja < 0 and np.all(lj > -1.5) and np.all(lj < 4)): return -np.inf
        P = np.exp(lP); w = np.arctan2(k, h); K = np.exp(lK); tp = s.t0 - M0 / (2 * np.pi) * P; f = true_anomaly(s.t, P, tp, e)
        l = s.linear(s.y - K * (np.cos(f + w) + e * np.cos(w)), s.e2 + np.exp(2 * lj)[s.ii]) - .5 * ((lj - np.log(5))**2).sum()
        if use_gaia: l += s.gaia(np.exp(lja), s.sky(P, e, w, tp, K, ci, O)) - .5 * (lja - np.log(.02))**2
        return l


def masses(P, e, K, inc, Ms):
    si = np.sin(np.radians(inc)); f = K**3 * P * 86400 * (1 - e * e)**1.5 / (2 * np.pi * 1.32712440018e20) / si**3; m = .001 * np.ones(len(P))
    for _ in range(50): m = (f * (Ms + m)**2)**(1 / 3)
    return m * 1047.57, ((Ms + m) * (P / 365.25)**2)**(1 / 3)


def _lp(x): return D.lnpost(x)
def _drift(n): return Data(D.name, drop_night=n).drift()[1]


def start(d, rng, n=60000):
    """random orbits with the best amplitude for each, so the walkers begin on every period the data allow"""
    X = np.zeros((n, 8 + d.nj)); lj = np.full(d.nj, np.log(5.)); v = d.e2 + np.exp(2 * lj)[d.ii]; L = np.full(n, -np.inf)
    P = np.exp(rng.uniform(np.log(100), np.log(20000), n)); e = rng.uniform(0, .9, n); M0 = rng.uniform(0, 2 * np.pi, n)
    for i in range(n):
        f = true_anomaly(d.t, P[i], d.t0 - M0[i] / (2 * np.pi) * P[i], e[i]); A = np.column_stack([d.A, np.cos(f) + e[i], -np.sin(f)])
        N = (A.T / v) @ A + np.diag(np.r_[d.prior, 1e-4, 1e-4] + 1e-9); b = (A.T / v) @ d.y; c = np.linalg.solve(N, b); w = np.arctan2(c[-1], c[-2]); K = np.hypot(c[-1], c[-2])
        X[i] = np.r_[np.log(P[i]), np.sqrt(e[i]) * np.cos(w), np.sqrt(e[i]) * np.sin(w), M0[i], np.log(K), rng.uniform(-1, 1), rng.uniform(0, 2 * np.pi), np.log(.015), lj]; L[i] = .5 * b @ c
    return X[np.argsort(-L)[:4000]]


def joint(name, steps, walkers):
    global D; import emcee; D = Data(name); rng = np.random.default_rng(2); X = start(D, rng)
    with Pool() as p:
        L = np.array(p.map(_lp, X, chunksize=50)); q = np.exp((L - L.max()) / 2); x0 = X[rng.choice(len(X), walkers, p=q / q.sum())] + rng.normal(size=(walkers, X.shape[1])) * 1e-2
        S = emcee.EnsembleSampler(walkers, X.shape[1], _lp, pool=p, moves=[(emcee.moves.DEMove(), .7), (emcee.moves.DESnookerMove(), .1), (emcee.moves.StretchMove(), .2)]); S.run_mcmc(x0, steps)
    f = S.get_chain(discard=steps // 3, thin=10, flat=True); P = np.exp(f[:, 0]); e = f[:, 1]**2 + f[:, 2]**2; K = np.exp(f[:, 4]); i = np.degrees(np.arccos(f[:, 5])); m, a = masses(P, e, K, i, D.h['M'])
    print('autocorrelation time', S.get_autocorr_time(tol=0).max().round(), 'steps', steps, 'acceptance', S.acceptance_fraction.mean().round(3))
    for n, x in [('period (d)', P), ('eccentricity', e), ('speed (m/s)', K), ('inclination (deg)', i), ('mass (Jupiter)', m), ('distance (au)', a), ('nearest approach (au)', a * (1 - e))]:
        print(f'  {n:22s} 2.5/16/50/84/97.5%:', np.percentile(x, [2.5, 16, 50, 84, 97.5]).round(3))
    j = rng.choice(len(P), 1000, replace=False)
    pd.DataFrame(dict(period_d=P, e=e, omega_deg=np.degrees(np.arctan2(f[:, 2], f[:, 1])) % 360, periastron_bjd=D.t0 - f[:, 3] / (2 * np.pi) * P, K_ms=K, inclination_deg=i, node_deg=np.degrees(f[:, 6]) % 360, mass_mjup=m, a_au=a)).iloc[j].round(5).to_csv(f'{name}_orbit_draws_new.csv', index=False)


def gaia_test(name, norb=80, ntrial=1500):
    """orbits allowed by the velocities alone, turned every way on the sky, against Gaia; then the same on noise"""
    d = Data(name); rng = np.random.default_rng(4); q = pd.read_csv(f'{HERE}/{name}_velocity_only_draws.csv'); U = []
    for r in q.itertuples():
        for ci, O in zip(rng.uniform(-1, 1, norb), rng.uniform(0, 2 * np.pi, norb)): U.append(d.sky(r.period_d, r.e, np.radians(r.omega_deg), r.periastron_bjd, r.K_ms, ci, O))
    va = d.ae2; 
    for _ in range(30):  # scatter that makes the no-planet fit consistent
        r = d.ay - d.B @ np.linalg.solve((d.B.T / va) @ d.B, (d.B.T / va) @ d.ay); va = va * max((r * r / va).sum() / (len(r) - 5), 1.) if (r * r / va).sum() > len(r) - 5 else va
    s = 1 / np.sqrt(va); Q, _ = np.linalg.qr(d.B * s[:, None]); U = np.array(U) * s; U -= (U @ Q) @ Q.T; u2 = (U**2).sum(1); real = d.ay * s; real = real - Q @ (Q.T @ real)
    stat = lambda Y: (u2[:, None] - 2 * U @ Y.T).min(0)
    x = stat(real[None])[0]; print(f'{name}: {len(U)} orbits; best improves Gaia chi2 by {-x:.1f}')
    for nm in ('gaussian noise', 'real residuals shuffled'):
        out = []
        for _ in range(ntrial // 100):
            Y = rng.normal(size=(100, len(real))) if nm[0] == 'g' else np.array([rng.permutation(real) for _ in range(100)]) * np.sqrt(len(real) / (len(real) - 5))
            out.append(stat(Y - (Y @ Q) @ Q.T))
        out = np.concatenate(out); print(f'  {nm}: median {-np.median(out):.1f}, best of {len(out)} {-out.min():.1f}, as good as the real data {(out <= x).sum()}')


def spots(planet, gaia, live):
    """evidence for star spots (quasi-periodic Gaussian process, rotation 10 to 70 d, memory 10 to 1000 d) with or without a planet"""
    import dynesty; from scipy.linalg import cho_factor, cho_solve
    d = Data('toi2000'); dt = d.t[:, None] - d.t[None]; nj = d.nj; lg = np.log
    lo = [lg(.3)] * nj + [lg(.3), lg(10), 10, lg(.1)] + [-7] * gaia + ([lg(60), 0, 0, 0, 0] + [-1, 0] * gaia) * planet
    hi = [lg(30)] * nj + [lg(90), lg(1000), 70, lg(2)] + [0] * gaia + ([lg(30000), .95, 2 * np.pi, 2 * np.pi, lg(500)] + [1, 2 * np.pi] * gaia) * planet
    lo, hi = np.array(lo), np.array(hi)
    def like(x):
        a, l, pr, w = x[nj:nj + 4]; j = nj + 4; C = np.exp(2 * a - dt**2 / (2 * np.exp(2 * l)) - np.sin(np.pi * dt / pr)**2 / (2 * np.exp(2 * w))); C[np.diag_indices(len(C))] += d.e2 + np.exp(2 * x[:nj])[d.ii]
        ja = np.exp(x[j]) if gaia else 0; j += gaia; y = d.y; mv = 0.
        if planet:
            P, e, om, M0, K = np.exp(x[j]), x[j + 1], x[j + 2], x[j + 3], np.exp(x[j + 4]); tp = d.t0 - M0 / (2 * np.pi) * P; f = true_anomaly(d.t, P, tp, e); y = y - K * (np.cos(f + om) + e * np.cos(om))
            if gaia: mv = d.sky(P, e, om, tp, K, x[j + 5] * .999999, x[j + 6])
        try: c = cho_factor(C, lower=True)
        except np.linalg.LinAlgError: return -1e10
        CA = cho_solve(c, d.A); N = np.diag(d.prior + 1 / 300**2) + d.A.T @ CA; L = np.linalg.cholesky(N); z = np.linalg.solve(L, CA.T @ y)
        r = -.5 * (y @ cho_solve(c, y) - z @ z) - np.log(np.diag(c[0])).sum() - np.log(np.diag(L)).sum() + (d.gaia(ja, mv) if gaia else 0)
        return r if np.isfinite(r) else -1e10
    S = dynesty.NestedSampler(like, lambda u: lo + u * (hi - lo), len(lo), nlive=live, sample='rwalk', walks=40, rstate=np.random.default_rng(4)); S.run_nested(dlogz=.3, print_progress=False); r = S.results
    X = r.samples_equal(np.random.default_rng(1)); print(f'planet={planet} gaia={gaia}: ln evidence {r.logz[-1]:.2f} +- {r.logzerr[-1]:.2f}; spot speed {np.exp(np.median(X[:, nj])):.1f} m/s, memory {np.exp(np.median(X[:, nj + 1])):.0f} d')


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    if a[0] == 'drift':
        D = Data(a[1]); l, c, sl, se = D.drift(); print(f'{a[1]}: {len(D.t)} spectra, {len(D.nights)} nights; BIC gain line {l:.1f} (slope {sl:.1f} +- {se:.1f} m/s a year), curve {c:.1f}')
        with Pool() as p: v = p.map(_drift, D.nights)
        print(f'  leave one night out: curve gain {min(v):.1f} to {max(v):.1f}')
        for i in D.ins: print(f'  without {i}: {Data(a[1], drop_inst=i).drift()[1]:.1f}')
    if a[0] == 'gaia': gaia_test(a[1])
    if a[0] == 'joint': joint(a[1], int(a[2]) if len(a) > 2 else 24000, int(a[3]) if len(a) > 3 else 160)
    if a[0] == 'spots': spots(int(a[1]), int(a[2]), int(a[3]) if len(a) > 3 else 300)
