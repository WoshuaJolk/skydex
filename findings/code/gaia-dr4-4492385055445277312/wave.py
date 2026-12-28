"""Search for a regular wave of 0.5 to 60 days on top of the fade, in three stretches of years. Model: one sine for both filters, on a cubic trend for every filter and year.
How often chance does as well: nights shuffled inside each year (300 times), 300 irregularly flickering stars (random walks that forget themselves
after 1.5, 4 or 10 days, with the scatter of the star), and the same search on field stars.

    uv run --with numpy,pandas python wave.py                 the star and the chance tests, from ztf_images.csv (a few minutes)
    uv run --with numpy,pandas python wave.py OUT             the same, and the field stars, from OUT/calibrated.csv made by star_fit.py; writes OUT/field_waves.csv"""
import numpy as np, pandas as pd, os, sys
H = os.path.dirname(os.path.abspath(__file__)) + '/'; T = 4492385055445277312; F = np.arange(1/60, 2.0001, 1/15500); NEAR = np.abs(F - 1/17.55) < .0011
STRETCH = (('2018-20', 0, 59215), ('2021-23', 59215, 60310), ('2024-26', 60310, 1e9)); year = lambda t: np.floor((t - 58119)/365.25).astype(int)


def average(f, e):                                     # mean of one year (weighted, single outliers left out) and its error from the scatter, in magnitudes
    f, e = np.asarray(f, float), np.asarray(e, float); w = 1/(e**2 + (.03*np.median(f))**2); m = np.average(f, weights=w)
    for _ in range(4): k = np.abs(f - m) < 4/np.sqrt(w); m = np.average(f[k], weights=w[k])
    return 23.9 - 2.5*np.log10(m), 1.0857*np.sqrt(np.average((f[k] - m)**2, weights=w[k])/(k.sum() - 1))/m


def basis(t, b):
    C = []
    for f in np.unique(b):
        for y in np.unique(year(t)):
            k = (b == f) & (year(t) == y); n = k.sum()
            if n: x = np.where(k, (t - t[k].mean())/max(np.ptp(t[k]), 1), 0); C += [np.where(k, x**j, 0) for j in range(min(3, n//6) + 1)]
    return np.array(C).T


def nights(d, lo, hi):                                 # one point a night and filter; errors raised to the scatter seen in each filter and year; 4 sigma clipping
    d = d[(d.mjd > lo) & (d.mjd < hi)].copy(); d['y'] = (2000 + (d.mjd - 51544.5)/365.25).astype(int); g = d.groupby(['band', 'y']).ujy; d['mid'] = g.transform('median'); d = d[(d.mid > 0) & (g.transform('size') >= 6)]
    d['m'] = -1.0857*(d.ujy/d.mid - 1); d['w'] = 1/((1.0857*d.ujy_err/d.mid)**2 + 1e-4); d['n'] = np.floor(d.mjd + .2); d['wm'] = d.w*d.m; d['wt'] = d.w*d.mjd; g = d.groupby(['band', 'n'])[['w', 'wm', 'wt']].sum().reset_index()
    t, m, e, b = (g.wt/g.w).values, (g.wm/g.w).values, (g.w**-.5).values, g.band.values.astype(str); E = e.copy(); ok = np.ones(len(t), bool)
    for _ in range(5):
        A = basis(t[ok], b[ok]); P = np.linalg.lstsq(A/E[ok][:, None], m[ok]/E[ok], rcond=None)[0]; r = np.full(len(t), np.nan); r[ok] = m[ok] - A@P; new = ok.copy()
        for f in np.unique(b):
            for y in np.unique(year(t)):
                k = (b == f) & (year(t) == y) & ok
                if k.sum() < 6: new[k] = False; continue
                s = 1.4826*np.median(np.abs(r[k])); E[k] = e[k]*max(s/np.median(e[k]), 1); new[k] &= np.abs(r[k]) < 4*np.maximum(E[k], s)
        if (new == ok).all(): break
        ok = new
    return t[ok], m[ok], E[ok], b[ok]


def search(t, m, e, b, F, shuffles=0, seed=0, more=None):         # power = drop of chi2 for a sine at each frequency, in units of the reduced chi2 without it
    Q, R = np.linalg.qr(basis(t, b)/e[:, None]); D = np.abs(np.diag(R)); Q = Q[:, D > 1e-8*D.max()]; y = m/e; y = y - Q@(Q.T@y); c0 = (y**2).sum(); Y = [y]; rng = np.random.default_rng(seed)
    fs, ns = np.unique(b), np.floor(t + .2); un, inv = np.unique(ns, return_inverse=True); j = np.searchsorted(fs, b); M = np.full((len(un), len(fs)), np.nan); M[inv, j] = y; pat = np.isfinite(M)@(2**np.arange(len(fs))); yu = year(un)
    for _ in range(shuffles):                          # g and r of a night stay together
        S = M.copy()
        for a, c in set(zip(yu, pat)): k = np.where((yu == a) & (pat == c))[0]; S[k] = M[rng.permutation(k)]
        z = S[inv, j]; z = z - Q@(Q.T@z); Y.append(z*np.sqrt(c0/(z**2).sum()))
    if more is not None: Y += [z*np.sqrt(c0/(z**2).sum()) for z in (v/e - Q@(Q.T@(v/e)) for v in more)]
    Y = np.array(Y).T; out = np.empty((len(F), Y.shape[1])); amp = np.empty((len(F), 2))
    for i in range(0, len(F), 400):
        w = 2*np.pi*F[i:i+400, None]*(t - 59500)[None]; c, s = np.cos(w)/e, np.sin(w)/e; c -= (c@Q)@Q.T; s -= (s@Q)@Q.T; cc, ss, cs = (c*c).sum(1), (s*s).sum(1), (c*s).sum(1); u, v = c@Y, s@Y; q = cc*ss - cs**2; q = np.where(q < 1e-6*cc*ss, np.inf, q)
        A, B = (u*ss[:, None] - v*cs[:, None])/q[:, None], (v*cc[:, None] - u*cs[:, None])/q[:, None]; out[i:i+400] = A*u + B*v; amp[i:i+400] = np.c_[A[:, 0], B[:, 0]]
    return out/(c0/(len(t) - Q.shape[1])), amp


if __name__ == '__main__':
    d = pd.read_csv(H + 'ztf_images.csv').rename(columns={'star_ujy': 'ujy', 'star_err_ujy': 'ujy_err'}); out = []
    for name, lo, hi in STRETCH:
        t, m, e, b = nights(d, lo, hi); P, A = search(t, m, e, b, F, 300); p, chance = P[:, 0], P[:, 1:].max(0); k = np.where(NEAR)[0][p[NEAR].argmax()]; z = p.copy(); top = []
        for _ in range(3): i = z.argmax(); top.append(f'{1/F[i]:.3f} d ({z[i]:.0f})'); z[np.abs(F - F[i]) < .002] = 0
        print(f'{name}: {len(t)} nights and filters; highest peaks', ', '.join(top)); print(f'   near 17.5 d: {1/F[k]:.2f} d, power {p[k]:.1f}; 300 shuffles: 99% below {np.percentile(chance, 99):.1f}, highest {chance.max():.1f}, as high as the highest peak of the star: {int((chance >= p.max()).sum())}')
        rng = np.random.default_rng(3); q = np.linalg.qr(basis(t, b)/e[:, None])[0]; r = m/e; r = (r - q@(q.T@r))*e; sd = np.sqrt(max(r.var() - np.median(e)**2, 1e-4)); un, inv = np.unique(np.round(t, 3), return_inverse=True); V = []
        for tau in np.repeat([1.5, 4, 10], 100):
            a = np.r_[0, np.exp(-np.diff(un)/tau)]; x = np.empty(len(un)); y = rng.normal(size=len(un))*sd
            for i in range(len(un)): x[i] = (a[i]*x[i - 1] if i else 0) + np.sqrt(1 - a[i]**2)*y[i]
            V.append(x[inv] + rng.normal(size=len(t))*e)
        slow = F < .35; W = search(t, m, e, b, F[slow], more=V)[0]; print(f'   300 flickering stars, 3 to 60 d: highest {W[:, 1:].max():.1f}, as high as the star: {int((W[:, 1:].max(0) >= W[:, 0].max()).sum())}')
        for f in 'gr': u = b == f; x, a = search(t[u], m[u], e[u], b[u], F[k:k+1]); h = np.hypot(*a[0]); print(f'   {f}: half-size {h:.3f} +- {h/x[0, 0]**.5:.3f} mag, phase {np.arctan2(a[0, 1], a[0, 0])/2/np.pi % 1:.2f}')
    if len(sys.argv) > 1:
        s = pd.read_csv(H + 'field_stars.csv').set_index('source_id'); c = pd.read_csv(sys.argv[1] + '/calibrated.csv'); s = s[s.ps_r.between(17.8, 20.1) & (s.variable == 0)]
        for name, lo, hi in STRETCH:
            need = .6*len(nights(d, lo, hi)[0])
            for i in s.index.intersection(c.source_id.unique()):
                x = nights(c[c.source_id == i], lo, hi) if (c.source_id == i).sum() > 60 else [[]]
                if len(x[0]) >= need: p = search(*x, F)[0][:, 0]; out.append((name, i, round(s.ps_r[i], 2), len(x[0]), round(p.max(), 1), round(1/F[p.argmax()], 3), round(p[NEAR].max(), 1)))
        pd.DataFrame(out, columns='years source_id r nights highest_power at_period_days highest_power_near_17.5_days'.split()).to_csv(sys.argv[1] + '/field_waves.csv', index=False)
    f = pd.read_csv((sys.argv[1] + '/' if len(sys.argv) > 1 else H) + 'field_waves.csv')
    for n, q in f.groupby('years'): print(f'{n}: {len(q)} field stars, highest power anywhere {q.highest_power.max():.1f}, near 17.5 d {q["highest_power_near_17.5_days"].max():.1f}')
