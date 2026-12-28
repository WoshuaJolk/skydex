"""Every number in the follow-up except the row on other white dwarfs (neighbours.csv), from the tables in this folder. Needs numpy and scipy, about a minute.
1. period from the changing spectra alone  2. green minus red at the same moment against the parent's ZTF waves  3. two fixed dips against one moving dip"""
import csv, os
import numpy as np
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__)); P = lambda n: os.path.join(HERE, n)
F0 = 1440 / 117.4054584            # turns per day, the parent's Gaia period
T0 = 58499.5                       # the parent's ZTF time origin (HJD 2458500) as MJD
rng = np.random.default_rng(1)

def table(name):
    r = list(csv.reader(open(P(name)))); x = np.array(r[0][2:], float)
    return x, np.array([q[2:] for q in r[1:] if q[1] == 'flux'], float), np.array([q[2:] for q in r[1:] if q[1] == 'error'], float)

E = np.genfromtxt(P('exposures.csv'), delimiter=',', names=True); t = E['mjd_bjd_tdb']
print('exposures %d, nights %d, MJD %.2f to %.2f' % (len(t), len(np.unique(np.floor(t + .3))), t[0], t[-1]))

# 1. period: divide every exposure by the mean spectrum times a smooth curve, take the main change (first component), fit one wave
x, F, S = table('wide_15A.csv'); V = np.where(S > 0, 1 / np.maximum(S, 1e-9) ** 2, 0)
good = np.median(F * np.sqrt(V), 1) > 8
V = V * ((x < 5560) | (x > 5600)) * ((x < 6860) | (x > 6960)) * ((x < 7590) | (x > 7710))      # beam split, telluric oxygen
F, V, T = F[good], V[good], t[good]
L = np.polynomial.legendre.legvander(2 * (x - x[0]) / (x[-1] - x[0]) - 1, 6); M = (F * V).sum(0) / np.maximum(V.sum(0), 1e-30)
for _ in range(3):
    C = []
    for f, v in zip(F, V):
        A = L * M[:, None]; q = np.sqrt(v); C.append(L @ np.linalg.lstsq(A * q[:, None], f * q, rcond=None)[0])
    C = np.array(C); W = V * C * C; M = np.where(W.sum(0) > 0, (V * C * F).sum(0) / np.maximum(W.sum(0), 1e-30), 0)
m = np.where(M > 0, M, 1); R = np.where(V > 0, F / (C * m) - 1, 0); U = V * (C * m) ** 2
a = R.std(0)
for _ in range(60):
    c = (R * U * a).sum(1) / np.maximum((U * a * a).sum(1), 1e-30); a = (R * U * c[:, None]).sum(0) / np.maximum((U * c[:, None] ** 2).sum(0), 1e-30); a /= np.sqrt((a * a).mean())
c = (R * U * a).sum(1) / (U * a * a).sum(1); e = (U * a * a).sum(1) ** -.5

def gain(y, e, fr):
    q = 1 / e; q2 = q * q; W = q2.sum(); y = y - (y * q2).sum() / W; tot = (y * y * q2).sum(); o = np.empty(len(fr))
    for i, f in enumerate(fr):
        p = 2 * np.pi * f * (T - 59240); A = np.column_stack([np.ones(len(T)), np.cos(p), np.sin(p)]) * q[:, None]
        z = np.linalg.lstsq(A, y * q, rcond=None)[0]; o[i] = tot - ((y * q - A @ z) ** 2).sum()
    return tot, o
grid = np.arange(.2, 50, .002); tot, o = gain(c, e, grid); print('exposures used in the period search', len(T)); print('highest peak %.3f per day, takes away %.1f%% of the change' % (grid[o.argmax()], 100 * o.max() / tot))
fine = np.arange(12.255, 12.275, .00005); _, of = gain(c, e, fine); fb = fine[of.argmax()]; left = (tot - of.max()) / (len(T) - 4)
for al in (fb - 1.0027, fb + 1.0027): _, oa = gain(c, e, np.arange(al - .02, al + .02, .0005)); print('one-day alias near %.2f leaves %.1f times as much' % (al, (tot - oa.max()) / (tot - of.max())))
B = []
nights = np.floor(T + .3); un = np.unique(nights)
for _ in range(100):
    i = np.concatenate([np.where(nights == n)[0] for n in rng.choice(un, len(un))]); q = 1 / e[i]; best = None
    for f in np.arange(12.260, 12.271, .0002):
        p = 2 * np.pi * f * (T[i] - 59240); A = np.column_stack([np.ones(len(i)), np.cos(p), np.sin(p)]) * q[:, None]; z = np.linalg.lstsq(A, c[i] * q, rcond=None)[0]; h = ((c[i] * q - A @ z) ** 2).sum()
        if best is None or h < best[0]: best = (h, f)
    B.append(best[1])
print('period from spectra alone %.4f per day = %.3f min; nights drawn again and again: +- %.4f per day = %.3f min' % (fb, 1440 / fb, np.std(B), 1440 / fb ** 2 * np.std(B)))
sh = [gain(c[j], e[j], np.arange(.2, 50, .01))[1].max() / tot for j in (rng.permutation(len(c)) for _ in range(20))]; print('exposures shuffled 20 times: the highest peak takes away at most %.0f%%' % (100 * max(sh)))

# 2. colour at one moment, against the wave the parent's ZTF table predicts
def wave(time, y, e=None, zero=None):
    p = 2 * np.pi * F0 * (time - T0); Z = np.ones((len(y), 1)) if zero is None else np.stack([zero == q for q in np.unique(zero)], 1).astype(float)
    A = np.column_stack([Z, np.cos(p), np.sin(p)]); q = np.ones(len(y)) if e is None else 1 / e; return np.linalg.lstsq(A * q[:, None], y * q, rcond=None)[0][-2:]
z = list(csv.DictReader(open(P('ztf_parent.csv')))); w = {}
for b in 'gr':
    q = [r for r in z if r['band'] == b]; w[b] = wave(np.array([float(r['hjd_minus_2458500']) for r in q]) + T0, np.array([float(r['mag']) for r in q]), np.array([float(r['err']) for r in q]), np.array([r['oid'] for r in q]))
pol = lambda v: (np.hypot(*v), (np.arctan2(v[1], v[0]) / 2 / np.pi) % 1)
pre = pol(w['g'] - w['r'])
k = good
col = -2.5 * np.log10(E['green_4100_5500'][k] / E['red_5700_7300'][k]); v = wave(t[k], col); s = pol(v)
bs = np.array([pol(wave(t[k][i], col[i])) for i in (rng.integers(0, k.sum(), k.sum()) for _ in range(1000))])
print('green minus red, half range: ZTF predicts %.3f mag, spectra %.3f +- %.3f; reddest at phase %.3f (ZTF) and %.3f +- %.3f (spectra)' % (pre[0], s[0], bs[:, 0].std(), pre[1], s[1], (((bs[:, 1] - s[1] + .5) % 1) - .5).std()))

near = np.abs(col - np.median(col)) < .35; tk, ck = t[k][near], col[near]; s = pol(wave(tk, ck)); bs = np.array([pol(wave(tk[i], ck[i])) for i in (rng.integers(0, len(ck), len(ck)) for _ in range(1000))])
print('without the %d exposures more than 0.35 mag from the middle: %.3f +- %.3f, reddest at phase %.3f +- %.3f' % ((~near).sum(), s[0], bs[:, 0].std(), s[1], (((bs[:, 1] - s[1] + .5) % 1) - .5).std()))

# 3. the dips between 7,080 and 7,600 A in 12 parts of the turn
x, F, S = table('dips_5A.csv'); V = np.where(S > 0, 1 / np.maximum(S, 1e-9) ** 2, 0); n = 12; ph = (F0 * (t - T0)) % 1; j = (ph * n).astype(int); Y = []; I = []
lev = np.median(F, 1)[:, None]; cut = 0        # single bins hit by a cosmic ray: over 5 sigma and 10% away from the middle value of the exposures in the same part of the turn
for b in range(n):
    k = np.where(j == b)[0]; f = F[k] / lev[k]; bad = np.abs(f - np.median(f, 0)) > np.maximum(5 * S[k] / lev[k], .1); V[k] = np.where(bad, 0, V[k]); cut += bad.sum()
print('5 A bins dropped as cosmic rays: %d of %d' % (cut, F.size))
for b in range(n): q = V[j == b].sum(0); Y.append((F[j == b] * V[j == b]).sum(0) / q); I.append(q)
Y, I = np.array(Y), np.array(I); lev = np.median(Y, 1)[:, None]; Y /= lev; I *= lev ** 2; X = (x - 7340) / 260; G = lambda c, s: np.exp(-.5 * ((x - c) / s) ** 2)
H = lambda c, l, r: np.exp(-.5 * ((x - c) / np.where(x < c, l, r)) ** 2)        # lopsided: its own width on each side
def rest(q, mode, out=False):
    r, o = [], []
    for b in range(n):
        s = np.sqrt(I[b]); D = {'two': lambda: [G(q[0], q[1]), G(q[2], q[3])], 'free': lambda: [G(q[b], q[n + b])], 'same': lambda: [G(q[b], q[n])],
                                'two_l': lambda: [H(*q[:3]), H(*q[3:])], 'free_l': lambda: [H(q[b], q[n + b], q[2 * n + b])]}[mode]()
        A = np.stack([np.ones(len(x)), X, X * X] + D, 1); z = np.linalg.lstsq(A * s[:, None], Y[b] * s, rcond=None)[0]; r.append((Y[b] - A @ z) * s)
        if out: K = np.linalg.inv((A * s[:, None] ** 2).T @ A); o.append(np.r_[z[3:], np.sqrt(np.diag(K))[3:]])
    return np.array(o) if out else np.concatenate(r)
fit = lambda p, mode: least_squares(rest, p, args=(mode,), x_scale='jac', diff_step=1e-4)
two = fit([7320, 25, 7410, 25], 'two'); cv = np.sqrt(np.diag(np.linalg.inv(two.jac.T @ two.jac)))
print('two dips at fixed places: %.1f +- %.1f and %.1f +- %.1f A; chi-square %.0f for %d points and 64 free numbers' % (two.x[0], cv[0], two.x[2], cv[2], 2 * two.cost, Y.size))
D = rest(two.x, 'two', True); side = np.where(-D[:, 0] > -D[:, 1], 7320., 7411.)
for mode, extra, free in (('free', [35.] * n, 72), ('same', [35.], 61)):
    b = min((fit(np.r_[p, extra], mode) for p in (side, np.full(n, 7365.), 7365 + (side - 7365) * .6)), key=lambda q: q.cost); print('one dip that moves, %s width: chi-square %.0f with %d free numbers' % (mode, 2 * b.cost, free))
u = fit([7320, 25, 25, 7410, 25, 25], 'two_l'); print('two lopsided dips at fixed places: %.1f and %.1f A; chi-square %.0f with 66 free numbers' % (u.x[0], u.x[3], 2 * u.cost))
b = min((fit(np.r_[p, [l] * n, [r] * n], 'free_l') for p in (side, np.full(n, 7365.), 7365 + (side - 7365) * .6) for l, r in ((35., 35.), (20., 50.), (50., 20.))), key=lambda q: q.cost); print('one lopsided dip, place and shape free in each part: chi-square %.0f with 84 free numbers' % (2 * b.cost))
print('phase, depth at 7,320, error, depth at 7,412, error')
rows = [((b + .5) / n, -D[b, 0], D[b, 2], -D[b, 1], D[b, 3]) for b in range(n)]
for r in rows: print('%.3f %6.3f %.3f %6.3f %.3f' % r)
np.savetxt(P('dip_depths.csv'), rows, delimiter=',', header='phase,depth_7320,error_7320,depth_7412,error_7412', comments='', fmt='%.4f')
np.savetxt(P('dips_by_phase.csv'), np.column_stack([x, Y.T]), delimiter=',', header='wavelength,' + ','.join('%.3f' % ((b + .5) / n) for b in range(n)), comments='', fmt='%.4f')
