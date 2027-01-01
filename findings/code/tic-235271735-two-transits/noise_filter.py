#!/usr/bin/env python3
"""TIC 235271735: the two dips measured with a stricter filter, a statistical model of the star's noise (Gaussian process) that treats the dips like all other moments.
It is fitted to each sector of light_curve.csv: two smooth terms (Matern 3/2 and 5/2) plus white noise. A flat dip of given length then has one best strength N / sqrt(D), with N = -d'C^-1 y and D = d'C^-1 d (d = shape of
the dip, C = covariance, y = light). This star drifts slowly, and such a model takes part of a dip of six hours for drift.
usage: python3 noise_filter.py   (about 2 minutes; writes noise_filter.json; needs numpy and scipy)"""
import json, os
from multiprocessing import Pool
import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__)); DT = 1 / 144.; LENGTHS = (20, 28, 37)                # lengths of a dip in steps of 10 minutes
DIPS = {71: 3257.7534, 87: 3685.6103}

def kernel(dt, p): a, t, b, u = np.exp(p[:4]); r, q = 3**.5 * dt / t, 5**.5 * dt / u; return a * a * (1 + r) * np.exp(-r) + b * b * (1 + q + q * q / 3) * np.exp(-q)

def cost(p, parts):
    """Minus log likelihood of the light of one sector, with weak preferences for time scales near 0.15 and 1.2 days."""
    v = ((p[1] - np.log(.15)) / .8)**2 / 2 + ((p[3] - np.log(1.2)) / .7)**2 / 2
    for t, y, c in parts:
        C = kernel(np.abs(t[:, None] - t), p); C[np.diag_indices(len(t))] += np.exp(2 * p[4]) / c
        try: L = np.linalg.cholesky(C)
        except np.linalg.LinAlgError: return 1e10
        z, o = np.linalg.solve(L, np.column_stack([y, np.ones(len(y))])).T; r = z - (z @ o) / (o @ o) * o; v += r @ r / 2 + np.log(np.diag(L)).sum()
    return v

def table(name): return np.genfromtxt(os.path.join(HERE, name), delimiter=',', names=True)

def read(name, sector):
    A = table(name); A = A[(A['sector'] == sector) & (A['covered'] > 3)]; i = np.floor(A['btjd'] * 144).astype(int); part = np.split(np.arange(len(i)), np.where(np.diff(i) > 72)[0] + 1)
    part = [x[(i[x] >= i[x[0]] + 30) & (i[x] <= i[x[-1]] - 12)] for x in part if i[x[-1]] - i[x[0]] > 200]                 # the first 5 and the last 2 hours of every stretch are left out
    return i, A['flux_ppm'] / 1e3, A['covered'] / 10, [x for x in part if len(x) > 60]

def filtered(job):
    """Fits the noise of one sector and returns N and D for every moment and every length."""
    name, sector = job; i, y, c, part = read(name, sector); good = np.zeros(len(i), bool); good[np.concatenate(part)] = True; p = None; thin = 2 if c.max() < 2 else 1
    for turn in range(4):
        few = [x[good[x]][::thin + 1 if turn < 2 and thin > 1 else thin] for x in part]; few = [(i[k] * DT, y[k], c[k]) for k in few]
        if p is None: s = 1.4826 * np.median(np.abs(np.diff(y[good]))) / 1.41; a = max(np.std(y[good]), s); p = np.log([max(.3 * a, .3 * s), .15, a, 1.2, s])
        if turn < 3: p = minimize(cost, p, args=(few,), method='Nelder-Mead', options=dict(maxfev=90 if turn else 140, xatol=.03, fatol=.3)).x
        new = good.copy(); inv = []
        for x in part:
            k = x[good[x]]; C = kernel(np.abs(i[k][:, None] - i[k]) * DT, p); C[np.diag_indices(len(k))] += np.exp(2 * p[4]) / c[k]; I = np.linalg.inv(C); u = I.sum(1); z = I @ (y[k] - (u @ y[k]) / u.sum()); r = z / np.sqrt(np.diag(I)); bad = (r > 3.8) | (r < -6.5)
            for q in np.where(r > 3.8)[0]:
                for w in (1, 2):
                    if q + w < len(r) and r[q + w] > 1.5: bad[q + w] = True
            new[k[bad]] = False; inv.append((x, k, I, u, z))
        if (new == good).all() and turn >= 2: break
        if turn < 3: good = new
    first = i[part[0][0]]; size = i[part[-1][-1]] - first + 1; out = {}
    for m in LENGTHS:
        N, D = np.zeros(size), np.zeros(size)
        for x, k, I, u, z in inv:
            a, n = i[x[0]] - first, i[x[-1]] - i[x[0]] + 1; j = i[k] - i[x[0]]; total = lambda v: np.concatenate([[0], np.cumsum(np.bincount(j, v, n))]); run = lambda v: (lambda s: s[m:] - s[:-m])(total(v)); G = np.zeros((n + 1, n + 1)); G[np.ix_(j + 1, j + 1)] = I; G = G.cumsum(0).cumsum(1); b = np.arange(n - m + 1)
            dd = G[b + m, b + m] - G[b, b + m] - G[b + m, b] + G[b, b] - run(u)**2 / u.sum(); ok = (run(c[k]) >= .6 * m) & (dd > 0); N[a + b + m // 2] = np.where(ok, -run(z), 0); D[a + b + m // 2] = np.where(ok, dd, 0)
        q = N[D > 0] / np.sqrt(D[D > 0]); b = max(1., 1.4826 * np.median(np.abs(q - np.median(q)))); out[m] = N / b, D / b**2     # errors are never made smaller than the real scatter
    return dict(sector=sector, first=int(first), size=int(size), stat=out, noise=[float(v) for v in np.exp(p)], left_out=int((~good[np.concatenate(part)]).sum()), light=(i * DT + DT / 2, y, c, good), p=p)

def both(job):
    """Strength and depth at the middle of the dip for every length, and the best within 1.4 hours of it."""
    s, mid = job; r = filtered(('light_curve.csv', s)); out = {}
    for m in LENGTHS:
        N, D = r['stat'][m]; t = (r['first'] + np.arange(len(N)) + .5 * (m % 2)) * DT; i = int(np.abs(t - mid).argmin()); k = np.where((D > 0) & (np.abs(t - mid) < .06))[0]; b = k[(N[k] / D[k]**.5).argmax()]; f = lambda i: dict(sigma=round(float(N[i] / D[i]**.5), 1), depth_ppm=[round(1e3 * N[i] / D[i]), round(1e3 / D[i]**.5)]); out['%.1f h' % (m / 6)] = dict(at_the_middle=f(i), best_within_1_4_h=f(b))
    return s, out, [round(v, 3) for v in r['noise']]

if __name__ == '__main__':
    with Pool(int(os.environ.get('JOBS', 2))) as p: L = p.map(both, DIPS.items())
    for s, o, n in L: print('S%d' % s, 'noise (fast size, days, slow size, days, white; parts per thousand)', n); [print('   ', k, v) for k, v in o.items()]
    json.dump({'S%d' % s: o for s, o, _ in L}, open(os.path.join(HERE, 'noise_filter.json'), 'w'), indent=1)
