"""Recomputes the numbers of the page from photons.csv, exposure.csv, gaia.csv and the ZTF table attached to the parent entry. -> numbers.json   (blind.py does the search over all periods)
Eclipse score: log-likelihood of a complete eclipse (no flux inside a window of width h, steady flux outside) minus that of a steady source; Clark et al. 2023, their equation 1."""
import csv, json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ZTF = os.path.join(HERE, '../../../../code/psr-j1904-0708-black-widow-counterpart/ztf_spider.csv')
rng = np.random.default_rng(1); R = {}
def show(k, v): R[k] = v; print(f'{k}: {v}', flush=True)
def table(name): return list(csv.DictReader(open(os.path.join(HERE, name))))
def turn(x): return (x + .5) % 1 - .5

# ---- gamma rays: period, centre and width of the dip
p = np.array([[float(v) for v in r.values()] for r in table('photons.csv')]); t, w, e, d = p[:, 0], p[:, 1], p[:, 2], p[:, 3]
use = w > .08; T, V = t[use], w[use]
def grid(T, V, Ps, t0, centres, widths):
    out = []
    for P in Ps:
        q = turn((T - t0) / P); o = np.argsort(q); q = q[o]; v = V[o]; A = np.r_[0, np.cumsum(np.log1p(-v))]
        for h in widths:
            B = np.r_[0, np.cumsum(np.log1p(v * h / (1 - h)))]; i, j = np.searchsorted(q, centres - h / 2), np.searchsorted(q, centres + h / 2)
            out += [(s, P, c, h) for s, c in zip(A[j] - A[i] + B[-1] - B[j] + B[i], centres)]
    return np.array(out)
t0 = 57805.4777; G = grid(T, V, .2280618 + np.arange(-30, 31) * 1e-8, t0, np.arange(-.02, .0201, .001), np.arange(.05, .1101, .002)); b = G[G[:, 0].argmax()]; near = G[G[:, 0] > b[0] - 1.92]
pr = np.exp(G[:, 0] - b[0]); pr /= pr.sum(); mean = pr @ G[:, 1:]; sd = np.sqrt(pr @ (G[:, 1:] - mean)**2)
P, C, H = b[1], t0 + b[2] * b[1], b[3]
show('photons used', int(use.sum())); show('eclipse score', round(b[0], 1)); show('period, days', f'{mean[0]:.8f} +- {sd[0]:.8f}'); show('period, hours', f'{mean[0] * 24:.6f} +- {sd[0] * 24:.6f}')
show('mid-eclipse, MJD TDB', f'{t0 + mean[1] * P:.4f} +- {sd[1] * P:.4f}'); show('duration, minutes', f'best {H * P * 1440:.1f}, 95% {near[:, 3].min() * P * 1440:.1f} to {near[:, 3].max() * P * 1440:.1f}')

# ---- flux inside the window relative to outside, all photons and subsets
A = np.linspace(0, 2, 401); cyc = np.round((t - C) / P); inside = np.abs(turn((t - C) / P)) < H / 2
def flux(s):
    i, v = inside[s], w[s]; n = A * H + 1 - H; L = np.array([np.log(1 - v[i] + v[i] * a / k).sum() + np.log(1 - v[~i] + v[~i] / k).sum() for a, k in zip(A, n)]); return f'{A[L.argmax()]:.2f}, below {A[L > L.max() - 1.92].max():.2f} at 95%; gain over no dip {L.max() - L[200]:.1f}'
mid = np.interp(.5, np.cumsum(w**2) / np.sum(w**2), t)
for lab, s in (('all', use), ('first half of the mission', use & (t < mid)), ('second half', use & (t >= mid)), ('even cycles', use & (cyc % 2 == 0)), ('odd cycles', use & (cyc % 2 == 1)), ('above 1 GeV', use & (e > 1000)), ('below 1 GeV', use & (e <= 1000))): show(f'flux in the window / outside, {lab}', flux(s))
a = (e > 1000) & (d < .35); n = int((a & inside).sum()); f = H / (1 - H); show('plain count above 1 GeV within 0.35 degrees', f'{n} in the window, {(a & ~inside).sum() * f:.0f} expected without an eclipse, {(1 - w[a & ~inside]).sum() * f:.0f} from the background alone')
x = np.array([[float(v) for v in r.values()] for r in table('exposure.csv')]); show('exposure in the window / average', round(float(x[np.abs(x[:, 0]) < H / 2, 1].mean()), 3))

# ---- the star: phase of minimum light (one wave), its own period, and the eclipse score with the star's ephemeris taken as given
z = list(csv.DictReader(open(ZTF))); S = {k: np.array([[float(r['mjd']) + 69.184 / 86400, float(r['mag']), float(r['magerr'])] for r in z if r['filter'] == k]) for k in ('zr', 'zg')}      # SNAD times: UTC, already corrected to the Sun
g = table('gaia.csv'); S['Gaia'] = np.array([[float(r['mjd_tdb']), float(r['g_mag']), float(r['g_err'])] for r in g if r['g_mag']]); r_ = S['zr']; tz = 58500.
def wave(X, P, t0):
    q = 2 * np.pi * (X[:, 0] - t0) / P; M = np.c_[np.ones(len(q)), np.cos(q), np.sin(q)]; s = np.hypot(X[:, 2], .15); c = np.linalg.lstsq(M / s[:, None], X[:, 1] / s, rcond=None)[0]; return np.arctan2(c[2], c[1]) / 2 / np.pi, 2 * np.hypot(c[1], c[2]), (((X[:, 1] - M @ c) / s)**2).sum()
def draw(X): return X[rng.integers(0, len(X), len(X))]
for lab, X in (('ZTF r', r_), ('ZTF g', S['zg']), ('Gaia G', S['Gaia']), ('ZTF r 2018 to May 2020', r_[r_[:, 0] < 59000]), ('ZTF r later', r_[r_[:, 0] >= 59000])):
    m, k, _ = wave(X, P, C); s = np.std([turn(wave(draw(X), P, C)[0] - m) for _ in range(400)]); show(f'eclipse after minimum light, {lab}', f'{-m:+.3f} +- {s:.3f} orbit = {-m * P * 1440:+.1f} +- {s * P * 1440:.1f} min ({len(X)} points)')
gr = .228062 + np.arange(-150, 151) * 1e-8; per = lambda X: gr[np.argmin([wave(X, q, tz)[2] for q in gr])]; Po = per(r_); so = np.std([per(draw(r_)) for _ in range(200)]); show('period of the star, ZTF r alone', f'{Po:.8f} +- {so:.8f} d'); show('differs from the gamma-ray period by', f'{(Po / P - 1) * 1e6:.1f} parts in a million; parent entry (5.4735024 h) {(5.4735024 / 24 / P - 1) * 1e6:.1f}')
rn = np.random.default_rng(2); day_ = np.floor(r_[:, 0]); full = [r_[day_ == x] for x in np.unique(day_)]; sn = np.std([per(np.vstack([full[i] for i in rn.integers(0, len(full), len(full))])) for _ in range(400)]); top = sorted(full, key=len)[-3:]
show('the star\'s period is longer than the gamma-ray period by', f'{(Po - mean[0]) / so:.1f} times its error; {(Po - mean[0]) / sn:.1f} times if whole nights are drawn instead of single points'); show('ZTF r points on the three fullest nights', f'{sum(map(len, top))} of {len(r_)} (MJD {", ".join(sorted(str(int(x[0, 0])) for x in top))})')
r4 = np.random.default_rng(4); so_ = [turn(wave(np.vstack([full[i] for i in r4.integers(0, len(full), len(full))]), P, C)[0] - wave(r_, P, C)[0]) for _ in range(400)]; show('eclipse after minimum light, ZTF r, error with whole nights', f'+- {np.std(so_) * P * 1440:.1f} min')
lo, hi = 24 / 250, 24 / .85; show('chance that an unrelated best frequency (0.85 to 250 h) lies this close to that of the parent entry', f'{2 * abs(24 / 5.4735024 - 1 / P) / (hi - lo):.1e}')
to = tz + wave(r_, Po, tz)[0] * Po; to += np.round((np.median(r_[:, 0]) - to) / Po) * Po; centres, widths = np.arange(-.05, .0501, .005), np.arange(.02, .121, .01); l0, lh = np.log1p(-V), [np.log1p(V * h / (1 - h)) for h in widths]; K = []
for q in Po + np.linspace(-3, 3, 25) * so: f = turn((T - to) / q); o = np.argsort(f); o = o[np.abs(f[o]) < .12]; K.append((o, [(np.searchsorted(f[o], centres - h / 2), np.searchsorted(f[o], centres + h / 2)) for h in widths]))
def score(m):
    """highest score over 25 periods, 21 centres and 11 widths; m gives each photon the weight of another one"""
    a, c, best = l0[m], [x[m] for x in lh], -9.
    for o, J in K:
        A = np.r_[0, np.cumsum(a[o])]
        for (i, j), x, y in zip(J, c, lh): B = np.r_[0, np.cumsum(x[o])]; best = max(best, (A[j] - A[i] - B[j] + B[i]).max() + y.sum())
    return best
real = score(np.arange(len(V))); fake = np.array([score(rng.permutation(len(V))) for _ in range(4000)]); show("best score within 3 sigma of the star's period and 0.05 orbit of its minimum light", f'{real:.1f}; 4000 copies with shuffled weights: median {np.median(fake):.1f}, 1 in 1000 above {np.quantile(fake, .999):.1f}, highest {fake.max():.1f}')
q = np.array([abs(turn((float(r['mjd_tdb']) - C) / P)) for r in g]); seen = np.array([bool(r['g_mag']) for r in g]); show('Gaia recorded the star', f'in {(seen & (q < .15)).sum()} of {(q < .15).sum()} passes within 0.15 orbit of the eclipse, in {(seen & (q >= .15)).sum()} of {(q >= .15).sum()} others')
G_ = S['Gaia']; day = np.abs(turn((G_[:, 0] - C) / P)) > .35; show('Gaia, bright side', f'median G {np.median(G_[day, 1]):.2f}; brightest ' + ', '.join(f'{v[1]:.2f} (MJD {v[0]:.2f})' for v in sorted(G_.tolist(), key=lambda v: v[1])[:3]))

# ---- geometry: longest eclipse of a point by a star that fills its Roche lobe, seen edge-on
def width(q, tilt=90.):
    pot = lambda x, y, z: 1 / np.sqrt(x*x + y*y + z*z) + q / np.sqrt((x-1)**2 + y*y + z*z) + .5 * (1+q) * ((x - q/(1+q))**2 + y*y); a, b = .02, .98
    for _ in range(80): m = (a + b) / 2; a, b = (m, b) if -1/m**2 + q/(1-m)**2 + (1+q)*m - q < 0 else (a, m)
    x1, o, i, s = a, pot(a, 0, 0), np.radians(tilt), np.linspace(a, 1.5, 4000)
    def hit(f): X, Y, Z = s*np.sin(i)*np.cos(f), s*np.sin(i)*np.sin(f), s*np.cos(i); k = (X > x1) & ((X-1)**2 + Y**2 + Z**2 < (1-x1)**2 * 1.0001); return (pot(X[k], Y[k], Z[k]) > o).any()
    if not hit(0.): return 0.
    a, b = 0., 1.
    for _ in range(45): m = (a + b) / 2; a, b = (m, b) if hit(m) else (a, m)
    return a / np.pi
qs = np.geomspace(.02, 1, 100); ws = np.array([width(q) for q in qs]); h = near[:, 3].min(); ql = np.interp(h, ws, qs)
show('smallest companion for the shortest allowed eclipse', f'mass ratio {ql:.3f}: {1.4 * ql:.2f} solar masses for a primary of 1.4, {2 * ql:.2f} for 2.0'); show('longest eclipse by a companion of 0.05 solar masses (primary 1.4)', f'{width(.05 / 1.4) * P * 1440:.0f} min')
show('smallest tilt of the orbit for that eclipse', ', '.join(f'{min(i for i in np.arange(60, 90.1, .5) if width(q, i) >= h):.0f} degrees (mass ratio {q})' for q in (.2, .3, .5)))
json.dump(R, open(os.path.join(HERE, 'numbers.json'), 'w'), indent=1)
