"""Recomputes the numbers quoted for Gaia DR4 5279415444251353344 from the tables next to this file.
Usage: uv run --with numpy,pandas,scipy,astropy python check_star.py        (under a minute)"""
import os, numpy as np, pandas as pd
from scipy.optimize import minimize
from astropy.coordinates import get_body_barycentric; from astropy.time import Time
D = os.path.dirname(os.path.abspath(__file__)) + '/'; read = lambda f: pd.read_csv(D + f)
day = lambda mjd: (pd.Timestamp('1858-11-17') + pd.Timedelta(days=float(mjd))).strftime('%Y-%m-%d'); year = lambda mjd: 2010 + (np.asarray(mjd) - 55197)/365.25
robust = lambda x: 1.4826*np.median(np.abs(x - np.median(x)))
QUIET = 58380; AFTER = 58700     # MJD: DECam nights before the rise and after it set the usual level
FLOOR = .005                     # added to every Gaia visit and DECam night, in magnitudes

# ---------------------------------------------------------------- Gaia: passes less than a day apart are one visit
gaia = read('gaia.csv'); g = gaia[(gaia.band == 'G') & (gaia.used == 1)]; usual = g.mag[g.mjd < 58200].median(); visit = np.cumsum(np.r_[0, np.diff(g.mjd) > 1]); rows = []
for v in np.unique(visit):
    k = g[visit == v]; w = 1/k.mag_error**2; rows.append((k.mjd.mean(), usual - (w*k.mag).sum()/w.sum(), np.hypot(w.sum()**-.5, FLOOR)))
G = pd.DataFrame(rows, columns=['mjd', 'up', 'err'])

# ---------------------------------------------------------------- DECam: each exposure is compared with the stars around the target (star 0)
meas = read('decam_measurements.csv'); stars = read('decam_stars.csv'); N = {}; field = {}
for band in 'gri':
    m = meas[meas.band == band]; t = m.groupby('exposure').mjd.mean(); M = m.pivot_table(index='star', columns='exposure', values='mag'); M = M[M.columns[M.loc[0].notna() & (M.notna().sum() >= 20)]]
    quiet = [e for e in M if t[e] < QUIET or t[e] > AFTER]; level = M.median(axis=1)
    for _ in range(10): C = M - (M.sub(level, axis=0)).drop(index=0).median(); level = C[quiet].median(axis=1)
    up = -(C.sub(level, axis=0)); scatter = up.drop(index=0).apply(lambda x: robust(x.dropna()))
    q = pd.DataFrame(dict(night=np.floor(t[M.columns] - .5), mjd=t[M.columns], up=up.loc[0], s=scatter)); n = q.groupby('night').agg(mjd=('mjd', 'mean'), up=('up', 'mean'), s=('s', 'median'), k=('up', 'size'))
    n['err'] = np.hypot(n.s/np.sqrt(n.k), FLOOR); N[band] = n; field[band] = up[[e for e in M if 58520 < t[e] < 58560]].median(axis=1).dropna()

SERIES = [(x.mjd.values, 10**(.4*x.up.values), .921*x.err.values*10**(.4*x.up.values)) for x in (G, N['g'], N['r'], N['i'])]     # brightness, usual level near 1

# ---------------------------------------------------------------- shapes, as extra light in units of the star's usual light
magnify = lambda u: (u*u + 2)/(u*np.sqrt(u*u + 4))
def lens(p, t): return magnify(np.hypot(p[1], (t - p[0])/p[2])) - 1                           # peak date, closest approach, Einstein time
def part(p, t): return p[3]*lens(p, t)                                                        # the same, but only a share p[3] of the light is lensed
def pointed(p, t): return p[3]*np.exp(-np.abs(t - p[0])/np.where(t < p[0], p[1], p[2]))       # exponential rise and fall: no lens does this
REF = 58540.; ra, dec = np.radians([90.11427, -70.480822]); EAST = np.array([-np.sin(ra), np.cos(ra), 0]); NORTH = np.array([-np.sin(dec)*np.cos(ra), -np.sin(dec)*np.sin(ra), np.cos(dec)])
def sun(t):                                                                                   # direction to the Sun on the sky, astronomical units, north and east
    t = Time(np.atleast_1d(t), format='mjd'); x = (get_body_barycentric('sun', t) - get_body_barycentric('earth', t)).xyz.to_value('AU').T; return np.array([x @ NORTH, x @ EAST])
S0 = sun(REF); V0 = (sun(REF + 1) - sun(REF - 1))/2; OFFSET = {len(t): sun(t) - S0 - V0*(t - REF) for t, _, _ in SERIES}
def moving(p, t):                                                                             # the simple lens seen from the moving Earth: two more numbers
    n, e = OFFSET[len(t)]; return magnify(np.hypot(p[1] + p[3]*e - p[4]*n, (t - p[0])/p[2] + p[3]*n + p[4]*e)) - 1
def bell(p, t): return p[2]*np.exp(-.5*((t - p[0])/p[1])**2)
def chi2(shape, p, each=False, gaia=1.):                                                      # gaia: how many times higher Gaia may read the rise than DECam
    out = []
    for j, (t, f, e) in enumerate(SERIES): m = 1 + (gaia if j == 0 else 1)*shape(p, t); b = (f*m/e**2).sum()/(m*m/e**2).sum(); out.append((((f - b*m)/e)**2).sum())     # one usual level per series
    return out if each else sum(out)
def fit(shape, starts, ok): return min((minimize(lambda p: chi2(shape, p) if ok(p) else 1e9, x, method='Nelder-Mead', options=dict(xatol=1e-4, fatol=1e-4, maxiter=5000)) for x in starts), key=lambda r: r.fun)
LENS = fit(lens, [[a, u, b] for a in (58520, 58550) for u in (1.2, 1.5) for b in (60, 90)], lambda p: p[1] > 0 and p[2] > 5)
PART = fit(part, [[58540, 1.2, 75, .9], [58540, .4, 150, .15], [58540, .2, 250, .06]], lambda p: p[1] > .001 and p[2] > 5 and 0 < p[3] <= 1)
MOVING = fit(moving, [[58540, s*1.3, 72, a, b] for s in (1, -1) for a in (-.2, .2) for b in (-.2, .2)], lambda p: abs(p[1]) > .001 and p[2] > 5)
POINT = fit(pointed, [[a, b, c, .2] for a in (58520, 58545) for b in (60, 100) for c in (60, 100)], lambda p: min(p[1:]) > 0)

def spread(j, step, lim):
    """range of parameter j of the simple lens whose chi-square is within 1 of the best"""
    ok = []
    for d in np.arange(-lim, lim + step/2, step):
        o = [k for k in range(3) if k != j]; full = lambda q: np.insert(np.array(q, float), j, LENS.x[j] + d); r = minimize(lambda q: chi2(lens, full(q)) if full(q)[1] > 0 and full(q)[2] > 5 else 1e9, LENS.x[o], method='Nelder-Mead', options=dict(xatol=1e-3, fatol=1e-3))
        if r.fun < LENS.fun + 1: ok.append(d)
    return (ok[-1] - ok[0])/2

if __name__ == '__main__':
    q = G[(G.mjd < 58200)]; i = G.up.idxmax()
    print(f'Gaia: usual level G = {usual:.2f}; {len(q)} visits before April 2018 scatter by {q.up.std():.3f} mag, highest {q.up.max():+.3f}')
    print('  visits from August 2018 (mag above the usual level):', '; '.join(f'{day(r.mjd)} {r.up:+.3f} +- {r.err:.3f}' for r in G[G.mjd > 58350].itertuples()))
    x = gaia[(gaia.mjd.sub(G.mjd[i]).abs() < .1) & (gaia.band != 'G')]; print('  same pass in', '; '.join(f"{r.band} {gaia[(gaia.band == r.band) & (gaia.mjd < 58200)].mag.median() - r.mag:+.2f} +- {r.mag_error:.2f}" for r in x.itertuples()))
    f = read('gaia_field_stars.csv'); o = f[f.is_target == 0]; print(f'  {len(o)} neighbours on 2019-02-25: median {o.up_2019_02_25.median():+.3f}, highest {o.up_2019_02_25.max():+.3f}; on the two dropped passes of 10-11 May 2015 they read {o.up_2015_05_10.median():+.3f} and {o.up_2015_05_11.median():+.3f}, the star', *f[f.is_target == 1][['up_2015_05_10', 'up_2015_05_11']].values[0])
    x = o.up_2018_12_26.dropna(); print(f'  {len(x)} neighbours on 2018-12-26: median {x.median():+.3f}, highest {x.max():+.3f}, {(x >= f[f.is_target == 1].up_2018_12_26.values[0]).sum()} above the star')
    print('\nDECam (mag above the usual level):')
    for b in 'gri': print(f'  {b}:', '; '.join(f'{day(r.mjd)} {r.up:+.3f} +- {r.err:.3f}' for r in N[b].itertuples()))
    for b in 'gr': o = field[b].drop(0); print(f'  February and March 2019 in {b}: star {field[b][0]:.3f}; {(o >= field[b][0]).sum()} of {len(o)} stars around it rise as much, highest {o.max():.3f}')
    for a, b in ('gr', 'ir'):
        k = pd.concat([N[a].add_suffix('1'), N[b].add_suffix('2')], axis=1, join='inner'); y1, y2 = 10**(.4*k.up1) - 1, 10**(.4*k.up2) - 1; e1, e2 = .921*k.err1*(1 + y1), .921*k.err2*(1 + y2); s = np.linspace(.5, 1.6, 2201); c = np.array([((y1 - z*y2)**2/(e1**2 + (z*e2)**2)).sum() for z in s]); r = s[c < c.min() + 1]; h = 10**(.4*field['r'][0]) - 1
        print(f'  height in {a} over height in r, {len(k)} nights: {s[c.argmin()]:.2f} ({r[0]:.2f} to {r[-1]:.2f}); change of {a} - r at the peak {-2.5*np.log10((1 + s[c.argmin()]*h)/(1 + h)):+.3f} mag ({-2.5*np.log10((1 + r[0]*h)/(1 + h)):+.3f} to {-2.5*np.log10((1 + r[-1]*h)/(1 + h)):+.3f})')
    for axis in ('east_mas', 'north_mas'):
        m = meas[meas.band.isin(['g', 'r'])]; t = m.groupby('exposure').mjd.mean(); P = m.pivot_table(index='star', columns='exposure', values=axis); P = P[P.columns[P.loc[0].notna() & (P.notna().sum() > 25)]]; P = P - P.drop(index=0).median(); s = P[[e for e in P if 58520 < t[e] < 58560]].median(axis=1) - P[[e for e in P if t[e] < QUIET or t[e] > AFTER]].median(axis=1); o = s.drop(0).dropna(); print(f'  shift of the star when bright, {axis}: {s[0]:+.0f} (stars around it scatter by {robust(o):.0f}); the added light then lies {s[0]*(1 + 1/h):+.0f} +- {robust(o)*(1 + 1/h):.0f} from it')
    n = sum(len(s[0]) for s in SERIES); print(f'\nFits to {n} points (Gaia G visits; DECam g, r, i nights), chi-square: constant {chi2(lambda p, t: 0*t, None):.0f}')
    print(f'  lens, all the light: {LENS.fun:.0f} (Gaia, g, r, i: {", ".join(f"{c:.0f}" for c in chi2(lens, LENS.x, True))}); peak {day(LENS.x[0])} +- {spread(0, .5, 8):.1f} days, height {2.5*np.log10(magnify(LENS.x[1])):.3f} mag, Einstein time {LENS.x[2]:.0f} +- {spread(2, .5, 10):.1f} days, closest approach {LENS.x[1]:.2f}')
    t, f, e = SERIES[0]; m = 1 + lens(LENS.x, t); b = (f*m/e**2).sum()/(m*m/e**2).sum(); print('    Gaia visits against this lens (lens in mag; difference in errors):', '; '.join(f'{day(x)} {2.5*np.log10(y):.3f}; {z:+.1f}' for x, y, z in zip(t, m, (f - b*m)/e) if x > 58350))
    print(f'  lens, part of the light: {PART.fun:.0f}; peak {day(PART.x[0])}, share of the light {PART.x[3]:.3f}, Einstein time {PART.x[2]:.0f} days')
    print(f'  lens, all the light, seen from the moving Earth: {MOVING.fun:.0f}; peak {day(MOVING.x[0])}, Einstein time {MOVING.x[2]:.0f} days')
    print(f'  pointed bump: {POINT.fun:.0f}; peak {day(POINT.x[0])}, height {2.5*np.log10(1 + POINT.x[3]):.3f} mag, e-folding times {POINT.x[1]:.0f} days up and {POINT.x[2]:.0f} days down')
    b = fit(bell, [[58540, 60, .18], [58540, 80, .16]], lambda p: p[1] > 0); print(f'  bell curve: {b.fun:.0f}')
    print('  the same shapes when Gaia may read the rise higher than DECam by a free factor:')
    for name, shape, r, ok in (('lens, all the light', lens, LENS, lambda p: p[1] > 0 and p[2] > 5), ('lens, part of the light', part, PART, lambda p: p[1] > .001 and p[2] > 5 and 0 < p[3] <= 1), ('lens from the moving Earth', moving, MOVING, lambda p: abs(p[1]) > .001 and p[2] > 5), ('pointed bump', pointed, POINT, lambda p: min(p[1:]) > 0)):
        t, f, e = SERIES[0]; m = 1 + shape(r.x, t); b = (f*m/e**2).sum()/(m*m/e**2).sum(); k = np.argmin(np.abs(t - 58479)); z = ((f - b*m)/e)[k]
        a = min((minimize(lambda q: chi2(shape, q[:-1], gaia=q[-1]) if ok(q[:-1]) and q[-1] > 0 else 1e9, np.r_[r.x[0], r.x[1:]*s, 1.2], method='Nelder-Mead', options=dict(xatol=1e-4, fatol=1e-4, maxiter=8000)) for s in (.9, 1, 1.1)), key=lambda x: x.fun); print(f'    {name}: factor {a.x[-1]:.2f}, chi-square {r.fun:.0f} becomes {a.fun:.0f}, peak {day(a.x[0])}; without the factor Gaia on {day(t[k])} lies {z:.1f} errors above the curve')
    print('  Einstein time fixed, share of the light free:', ', '.join(f'{T} d {min(minimize(lambda p: chi2(part, [p[0], p[1], T, p[2]]) if p[1] > .001 and 0 < p[2] <= 1 else 1e9, [58540, u, h], method="Nelder-Mead", options=dict(maxiter=3000)).fun for u, h in ((1.3, .9), (.8, .4), (.4, .12), (.15, .04))):.0f}' for T in (50, 60, 70, 100, 150, 200, 300, 500)))
    print('\nEROS-2: a rise with the shape and height of the simple lens, tried every 10 days where 6 or more nights lie within 60 days')
    e = read('eros.csv'); H = magnify(LENS.x[1]) - 1
    for band in 'RB':
        k = e[(e.band == band) & (e.mag_error < .15)]; t, m = k.mjd.values, k.mag.values; s = robust(m); up = np.median(m) - m; ok = np.abs(up) < 4*s; f = 10**(.4*up); er = .921*np.maximum(k.mag_error, .8*s).values*f; out = []
        for t0 in np.arange(t.min(), t.max(), 10):
            if (np.abs(t - t0) < 60).sum() < 6: continue
            A = np.c_[np.ones(ok.sum()), lens([t0, *LENS.x[1:]], t[ok])/H]; W = 1/er[ok]**2; V = np.linalg.inv((A*W[:, None]).T @ A); c = V @ (A*W[:, None]).T @ f[ok]; z = max(1, (((f[ok] - A @ c)**2*W).sum()/(ok.sum() - 2))**.5); out.append((t0, c[1], z*V[1, 1]**.5))
        out = np.array(out); j = np.argmax(out[:, 1]/out[:, 2]); gap = np.where(np.diff(out[:, 0]) > 11)[0]
        print(f'  {band}: {len(k)} nights, {day(t.min())} to {day(t.max())}, usual level {np.median(m):.2f}, scatter {s:.3f}; {len(out)} dates, excluded at 5 sigma at {(out[:, 1] + 5*out[:, 2] < H).sum()}; largest {out[j, 1]:.3f} +- {out[j, 2]:.3f} (the 2019 rise: {H:.3f}); dates without enough nights: ' + ', '.join(f'{year(out[a, 0]):.1f}-{year(out[a + 1, 0]):.1f}' for a in gap))
