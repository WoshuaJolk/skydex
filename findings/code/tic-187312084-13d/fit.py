"""Planet fit to TIC 187312084 = Gaia DR3 3613987041375567232 in K2 campaigns 6 and 17 together, with the full noise model (star, telescope and dip in one step).
Star 0.80 +- 0.04 Suns in size, 0.80 +- 0.06 in mass (TIC, Gaia FLAME). Free: P, T0, size ratio k, b, density of the star; circular orbit; dark edge of a 4850 K dwarf (u 0.52, 0.18)."""
import os; [os.environ.setdefault(k, '1') for k in ('OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS')]
import sys, json, numpy as np; H = './'; sys.path[:0] = [H + 'faint', H]; import phot, run, second
from scipy.optimize import minimize
gaia, ra, dec, g = '3613987041375567232', 207.2374, -10.477922, 14.074; U = (.52, .18); B = []
for c in (6, 17):
    Z, O, off = second.cube(gaia, ra, dec, g, c, 212604839); S = phot.Star(Z, O, off); lev = S.level
    for (t, y, *_), K in zip(S.L, S.K): B.append((c, t, y, K, K @ y)); 
    print(f'C{c}: light of the star in the weights {S.level:.2f} x Gaia ({S.Ffit / S.F:.2f} in the image fit)', flush=True)
def dip(t, P, T0, k, b, rho): rs = 1.; ar = 4.2083 * (P * P * rho) ** (1 / 3); return f(t, P, T0, k, b, ar)
def f(t, P, T0, k, b, ar):
    s = (np.arange(9) - 4) / 9 * .02043; ph = 2 * np.pi * ((t[:, None] + s - T0) / P); x = ar * np.sin(ph); z = np.hypot(x, b * np.cos(ph)); z = np.where(np.cos(ph) > 0, z, 9.); m = np.sqrt(np.clip(1 - np.minimum(z, 1) ** 2, 0, 1)); return (run.overlap(z, k) / np.pi * (1 - U[0] * (1 - m) - U[1] * (1 - m) ** 2) / (1 - U[0] / 3 - U[1] / 6)).mean(1)
def gain(q, only=None):
    """chi2 gained by the dip (negative = better), depth fixed by k"""
    P, T0, k, b, rho = q; v = 0
    for c, t, y, K, z in B:
        if only and c != only: continue
        ph = (t - T0 + P / 2) % P - P / 2; w = np.flatnonzero(abs(ph) < .4)
        if not len(w): continue
        h = -dip(t[w], P, T0, k, b, rho); v += h @ K[np.ix_(w, w)] @ h - 2 * h @ z[w]
    return v
def post(q):
    P, T0, k, b, rho = q
    if not (0 < k < .2 and 0 <= b < 1 + k and .3 < rho < 6): return 1e9
    return gain(q) + ((rho - .80 / .80 ** 3) / .30) ** 2
best = min((minimize(post, [13.4725, 3379.332, .034, b, 1.56], method='Nelder-Mead', options=dict(maxfev=1500, xatol=1e-5, fatol=.01, initial_simplex=np.array([[13.4725, 3379.332, .034, b, 1.56]] + [[13.4725 + a, 3379.332 + d, .034 + e, b + h, 1.56 + r] for a, d, e, h, r in ((.0008, 0, 0, 0, 0), (0, .02, 0, 0, 0), (0, 0, .004, 0, 0), (0, 0, 0, .1, 0), (0, 0, 0, 0, .3))]))) for b in (.2, .5, .75)), key=lambda r: r.fun); q = best.x; print('best', q.round(5), 'chi2 gained', round(gain(q), 1), 'C6', round(gain(q, 6), 1), 'C17', round(gain(q, 17), 1), flush=True)
rng = np.random.default_rng(1); step = np.array([3e-4, .006, .0015, .12, .25]); W = np.array([q + step * rng.normal(size=5) * .5 for _ in range(24)]); L = np.array([post(w) for w in W]); C = []
for it in range(1400):                                              # small walkers' ensemble (stretch move)
    for half in (0, 1):
        me, ot = np.arange(half, 24, 2), np.arange(1 - half, 24, 2); zz = (1 + rng.uniform(size=12)) ** 2 / 2; j = rng.choice(ot, 12); N = W[j] + zz[:, None] * (W[me] - W[j]); l = np.array([post(n) for n in N]); ok = np.log(rng.uniform(size=12)) < 4 * np.log(zz) - .5 * (l - L[me]); W[me[ok]] = N[ok]; L[me[ok]] = l[ok]
    if it >= 400: C.append(W.copy())
C = np.concatenate(C); np.savez('chain.npz', C=C); r = lambda x: '%.5g  (%.5g to %.5g)' % tuple(np.percentile(x, (50, 16, 84))); n = len(C); Rs = np.random.default_rng(2).normal(.80, .04, n); P, T0, k, b, rho = C.T; ar = 4.2083 * (P * P * rho) ** (1 / 3); T = P / np.pi * np.arcsin(np.sqrt(np.clip((1 + k) ** 2 - b * b, 0, None)) / ar) * 24
a = .80 ** (1 / 3) * (P / 365.25) ** (2 / 3); 
for nm, x in (('P (d)', P), ('T0 (BJD_TDB)', T0 + 2454833), ('k', k), ('b', b), ('density (Suns)', rho), ('length first to last contact (h)', T), ('size (Earth)', k * Rs * 109.2), ('light received (Earth = 1)', .32 / a ** 2), ('deepest point (ppm)', np.array([1e6 * f(np.array([z[1]]), *z[:4], 4.2083 * (z[0] ** 2 * z[4]) ** (1 / 3))[0] for z in C[::40]]))): print(f'{nm}: {r(x)}')
