#!/usr/bin/env python3
"""HD 80960 (TIC 423274720): a transit candidate every 14.319 days. Rebuilds the numbers in the report from light_curve.csv,
which make_light_curve.py makes from the raw TESS images.   usage: python3 analyze.py [--search]
--search adds the blind period search, on the real light curve and on the same light curve upside down (about 2 minutes). Needs numpy."""
import argparse, csv, json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ap = argparse.ArgumentParser(); ap.add_argument('--search', action='store_true'); arg = ap.parse_args()
P0, T0, LONG = 14.31932, 2817.0088, 4.3 / 24                                        # starting values: period (d), mid-time (BJD_TDB - 2457000), length of the dip (d)
RSTAR, ASTAR, LIMB, LSTAR = (1.03, 0.05), (24.6, 1.6), (0.28, 0.29), 1.12          # star: TESS Input Catalog; a/R* from its density (1.06 solar masses)
OTHERS = {'G = 13.5 star': (-10.4, 10.0), 'G = 16.5 star': (-8.6, 13.4)}            # neighbours that are bright enough to cause the dip: arcsec east and north (Gaia DR3)
A = np.genfromtxt(os.path.join(HERE, 'light_curve.csv'), delimiter=',', names=True); SECTORS = sorted(set(A['sector'].astype(int))); part = A['sector'] * 100 + A['part']; t = A['time_btjd']; out = {}
SKY = {8: (-0.04560, 0.01524, -0.01607, -0.04557), 35: (-0.04359, 0.01930, -0.01922, -0.04417), 62: (-0.04360, 0.02106, -0.02028, -0.04452), 89: (-0.04352, 0.02166, -0.02069, -0.04442), 99: (-0.04356, -0.02181, 0.02344, -0.04482)}                         # detector axes on the sky: pixels per arcsec (x east, x north, y east, y north), from the image headers
mad = lambda x: 1.4826 * np.median(np.abs(x - np.median(x))); near = lambda t, P, T: (t - T + P / 2) % P - P / 2
def say(name, text, **k): print('%-14s %s' % (name, text), flush=True); out.update(k)
def mean(d, e): w = np.asarray(e, float)**-2; return (np.asarray(d) * w).sum() / w.sum(), w.sum()**-.5

def fit(v, u, inn, extra=()):
    """Cubic curve in time (plus extra terms) and a flat step during the dip; points more than 3.5 sigma off are left out."""
    M = np.column_stack([np.ones(len(u)), u, u**2, u**3, *extra, inn]); W = np.ones(len(u))
    for _ in range(4): C = np.linalg.pinv((M * W[:, None]).T @ M); b = C @ (M.T @ (W * v)); r = v - M @ b; s = 1.4826 * np.median(np.abs(r[W > 0])); W = (np.abs(r) < 3.5 * s) * 1.
    return b[-1], C[-1, -1]**.5 * s

def moments(y, half=.75, step=.0104):
    """Depth of a flat dip of 4.3 h at every moment of the light curve, with errors scaled to the real scatter of the sector."""
    D = []
    for g in np.unique(part):
        k = part == g; tg, yg = t[k], y[k]
        for c in np.arange(tg[0] + .1, tg[-1] - .1, step):
            j = np.abs(tg - c) < half; u = (tg[j] - c) / half; inn = np.abs(tg[j] - c) < LONG / 2
            if inn.sum() > 4 and (u < -LONG / 2 / half).sum() > 5 and (u > LONG / 2 / half).sum() > 5: d, e = fit(yg[j], u, -1. * inn); D.append((c, d * 1e6, e * 1e6, g // 100))
    D = np.array(D); RED = {}
    for s in SECTORS: k = D[:, 3] == s; RED[s] = max(1, 1.4826 * np.median(np.abs(D[k, 1] / D[k, 2]))); D[k, 2] *= RED[s]
    return D, RED

def blind(D, sign=1, width=.03, need=4):
    """Every period from 5 to 60 d and every phase: joint significance of the dips at equal steps in time."""
    D = D[D[:, 2] < 400]; F = np.arange(1 / 60, 1 / 5, width / np.ptp(D[:, 0])); best = np.zeros((len(F), 4)); order = np.concatenate([np.arange((D[:, 3] == s).sum()) for s in SECTORS])
    for o in range(3):
        d = D[order % 3 == o]; w = d[:, 2]**-2.; wd = sign * d[:, 1] * w
        for h in (0, .5):
            for i, f in enumerate(F):
                n = int(1 / f / width); b = ((((d[:, 0] * f) % 1) * n + h) % n).astype(int); a = np.bincount(b, w, n); s = np.bincount(b, wd, n); m = np.bincount(b, minlength=n); v = np.where(m >= need, s / np.sqrt(np.maximum(a, 1e-30)), 0); k = v.argmax()
                if v[k] > best[i, 0]: best[i] = v[k], 1 / f, s[k] / a[k], m[k]
    return best[best[:, 0].argmax()]

DB, _ = moments(A['flux_blind']); D, RED = moments(A['flux']); say('noise', 'half-hour scatter %s ppm; dips scatter more than white noise by %s' % (', '.join('%.0f' % (mad(np.diff(A['flux_blind'][A['sector'] == s])) / 2**.5 * 1e6) for s in SECTORS), ', '.join('%.2f' % RED[s] for s in SECTORS)))
if arg.search:
    r, u = blind(DB), blind(DB, -1); say('blind search', 'strongest period %.4f d at %.1f sigma, %.0f ppm, %d crossings; upside down %.4f d at %.1f sigma' % (r[1], r[0], r[2], r[3], u[1], u[0]), blind_period_d=round(r[1], 4), blind_sigma=round(r[0], 1), upside_down_sigma=round(u[0], 1))

# ---- shape and clock: limb-darkened star, round orbit, own cubic curve for every crossing
DX, DY = [np.outer(np.sqrt((np.arange(10) + .5) / 10), h(2 * np.pi * (np.arange(20) + .5) / 20)).ravel() for h in (np.cos, np.sin)]      # points spread evenly over a disc
def dip(z, k, lo=0.):
    """Share of the starlight hidden by a disc of radius k (star = 1) at distance z from its centre; quadratic limb darkening."""
    grid = np.linspace(lo, 1 + k, 80); m2 = 1 - (grid[:, None] + k * DX)**2 - (k * DY)**2; m = np.sqrt(np.clip(m2, 0, None)); light = np.where(m2 > 0, 1 - LIMB[0] * (1 - m) - LIMB[1] * (1 - m)**2, 0).mean(1); return np.interp(z, grid, k * k * light / (1 - LIMB[0] / 3 - LIMB[1] / 6), right=0.)
def model(t, k, b, a, P, T, width=.0208):
    q = 2 * np.pi * near(t[:, None] + (np.arange(7) - 3) / 7 * width, P, T) / P; return dip(np.sqrt((a * np.sin(q))**2 + (b * np.cos(q))**2), k, min(b, 1.) * .98).mean(1)
N = [n for n in range(-200, 200) if (np.abs(t - T0 - n * P0) < LONG / 2).sum() > 5 and (np.abs(near(t, 1e9, T0 + n * P0)) < .75).sum() > 30]; TW, YW, EW, U = [], [], [], []
for n in N:
    c = T0 + n * P0; j = np.abs(t - c) < .75; j &= part == part[np.argmin(np.abs(t - c))]; tw, yw = t[j], A['flux'][j] - 1; g = (tw - c) / .75; M = np.column_stack([np.ones(j.sum()), g, g**2, g**3]); o = np.abs(tw - c) > LONG / 2 + .02; r = yw - M @ np.linalg.lstsq(M[o], yw[o], rcond=None)[0]; s = mad(r[o]); ok = np.abs(r - np.where(o, 0, np.median(r[~o]))) < 4 * s; TW.append(tw[ok]); YW.append(yw[ok]); EW.append(np.full(ok.sum(), s * RED[int(A['sector'][j][0])])); U.append(np.linalg.qr(M[ok] / EW[-1][:, None])[0])
cut = np.r_[0, np.cumsum([len(x) for x in TW])]; TT, YY, EE = map(np.concatenate, (TW, YW, EW))
def misfit(p):
    k, b, a, P, T = p; r = (YY + model(TT, k, b, a, P, T)) / EE; return ((a - ASTAR[0]) / ASTAR[1])**2 + r @ r - sum(((u.T @ r[i:j])**2).sum() for u, i, j in zip(U, cut[:-1], cut[1:]))
def chain(seed, n=9000):
    g = np.random.default_rng(seed); p = np.array([.0205, .2 + .5 * g.random(), ASTAR[0], P0, T0]); cov = np.diag(np.array([.0008, .15, 1.2, 4e-5, 3e-3])**2) * .2; x = misfit(p); L = []
    for i in range(n):
        if i in (1500, 3000): cov = np.cov(np.array(L[i // 3:]).T) * 1.1 + np.diag(np.array([1e-5, 3e-3, .03, 1e-6, 5e-5])**2)
        q = g.multivariate_normal(p, cov)
        if 0 < q[0] < .2 and 0 <= q[1] < 1 + q[0]:
            v = misfit(q)
            if np.log(g.random()) < (x - v) / 2: p, x = q, v
        L.append(p)
    return np.array(L[3000:])
C = [chain(s) for s in range(4)]; M = np.concatenate(C); agree = max(np.sqrt(np.var([c[:, j].mean() for c in C], ddof=1) / np.mean([c[:, j].var() for c in C]) + 1) for j in range(5)); k, b, a, P, T = M.T; mid = np.median(M, 0)
rad = k * np.random.default_rng(2).normal(*RSTAR, len(k)) * 109.08; dur = P / np.pi * 24 * np.arcsin(np.sqrt(np.clip((1 + k)**2 - b**2, 0, None)) / a / np.sin(np.arccos(b / a))); au = a * RSTAR[0] / 215.03; q3 = lambda x: [float('%.4g' % v) for v in np.percentile(x, [50, 15.9, 84.1])]
for nm, x in (('radius_earth', rad), ('radius_ratio', k), ('duration_h', dur), ('impact', b), ('a_over_rstar', a), ('distance_au', au), ('light_earth', LSTAR / au**2)): say(nm, 'middle %s, 68 %% range %s to %s' % tuple(q3(x)), **{nm: q3(x)})
say('clock', 'period %.5f +- %.5f d; mid-time BJD_TDB %.4f +- %.4f; 4 chains agree to %.3f' % (np.median(P), P.std(), np.median(T) + 2457000, T.std(), agree), period_d=[round(np.median(P), 5), round(P.std(), 5)], mid_time_bjd_tdb=[round(np.median(T) + 2457000, 4), round(T.std(), 4)], chain_agreement=round(agree, 3))
say('fit', 'planet better than no planet by %.0f in chi2; depth in the middle %.0f ppm' % (misfit([1e-6, *mid[1:]]) - misfit(mid), dip(mid[1], mid[0]) * 1e6), chi2_gain=round(misfit([1e-6, *mid[1:]]) - misfit(mid)), centre_depth_ppm=round(float(dip(mid[1], mid[0])) * 1e6))
F = np.arange(0, 400); mids = T[:, None] + P[:, None] * F; use = [f for f in F if 4405.5 < np.median(mids[:, f]) < 4470]; say('next', '; '.join('%.4f +- %.4f' % (np.median(mids[:, f]) + 2457000, mids[:, f].std()) for f in use), next_mid_times_bjd_tdb=[[round(np.median(mids[:, f]) + 2457000, 4), round(mids[:, f].std(), 4)] for f in use])

# ---- every crossing by itself: depth, and the shift of the centre of light during the dip after the field's motion is taken out
rows = [['sector', 'crossing', 'predicted_mid_bjd_tdb', 'depth_ppm', 'error_ppm', 'shift_east_mas', 'error_mas', 'shift_north_mas', 'error_mas']]; X = []
for n in N:
    c = mid[4] + n * mid[3]; j = (np.abs(t - c) < 1.) & (part == part[np.argmin(np.abs(t - c))]); s = int(A['sector'][j][0]); u = t[j] - c; inn = (np.abs(u) < LONG / 2) * 1.; w = np.abs(u) < .75; d, e = fit(A['flux'][j][w], u[w] / .75, -inn[w]); field = [A[f][j] - A[f][j].mean() for f in ('field_x', 'field_y')]
    sx, ex = fit(A['star_x'][j], u, inn, field); sy, ey = fit(A['star_y'][j], u, inn, field); I = np.linalg.inv(np.array(SKY[s]).reshape(2, 2)); en = I @ [sx, sy] * 1e3; ee = np.sqrt(I**2 @ [ex**2, ey**2]) * 1e3; X.append((d * 1e6, e * 1e6 * RED[s], en[0], ee[0], en[1], ee[1], n, s)); rows.append(['S%d' % s, n, '%.4f' % (c + 2457000), *['%.0f' % v for v in X[-1][:2]], *['%.2f' % v for v in X[-1][2:6]]]); print('   ', *rows[-1])
csv.writer(open(os.path.join(HERE, 'transits.csv'), 'w', newline='')).writerows(rows); X = np.array(X); m = mean(X[:, 0], X[:, 1]); odd = X[:, 6] % 2 == 1; o, v = mean(X[odd, 0], X[odd, 1]), mean(X[~odd, 0], X[~odd, 1])
say('depth', 'mean %.0f +- %.0f ppm (%.1f sigma, red noise included), scatter chi2 %.1f for %d; odd %.0f +- %.0f, even %.0f +- %.0f' % (*m, m[0] / m[1], (((X[:, 0] - m[0]) / X[:, 1])**2).sum(), len(X) - 1, *o, *v), mean_depth_ppm=[round(x) for x in m], crossings=len(X), odd_ppm=[round(x) for x in o], even_ppm=[round(x) for x in v])
for name, sh in (('half', .5), ('quarter', .25), ('three quarters', .75)):
    r = [D[np.argmin(np.abs(D[:, 0] - c)), 1:3] for c in mid[4] + (np.arange(-200, 200) + sh) * mid[3] if np.abs(D[:, 0] - c).min() < .02]; h = mean(*np.array(r).T); say(name, 'of an orbit later: %.0f +- %.0f ppm in %d crossings' % (*h, len(r)), **{'depth_%s_orbit_later_ppm' % name.replace(' ', '_'): [round(x) for x in h]})
for name, (E, Nn) in {'the star': (0, 0), **OTHERS}.items(): chi = (((X[:, 2] + m[0] * 1e-3 * E) / X[:, 3])**2 + ((X[:, 4] + m[0] * 1e-3 * Nn) / X[:, 5])**2).sum(); say('place', 'if %s dims: misfit %.0f for %d numbers' % (name, chi, 2 * len(X)), **{'place_misfit_' + name.replace(' ', '_').replace('=_', ''): round(chi)})
e, n = mean(X[:, 2], X[:, 3]), mean(X[:, 4], X[:, 5]); say('place', 'missing light lies %.1f +- %.1f arcsec east and %.1f +- %.1f arcsec north of the star' % (-e[0] / m[0] * 1e3, e[1] / m[0] * 1e3, -n[0] / m[0] * 1e3, n[1] / m[0] * 1e3), place_arcsec=[round(float(x), 1) for x in (-e[0] / m[0] * 1e3, e[1] / m[0] * 1e3, -n[0] / m[0] * 1e3, n[1] / m[0] * 1e3)])

# ---- folded light curve for the figure
fold = [['series', 'hours_from_mid_transit', 'relative_flux', 'error']]; q, y, e = [], [], []
for tw, yw, ew in zip(TW, YW, EW): g = (tw - T0) / 1.; c = mid[4] + np.round((tw.mean() - mid[4]) / mid[3]) * mid[3]; g = (tw - c) / .75; H = np.column_stack([np.ones(len(g)), g, g**2, g**3]); mo = model(tw, *mid); co = np.linalg.lstsq(H, yw + mo, rcond=None)[0]; q += list((tw - c) * 24); y += list(yw - H @ co); e += list(ew)
q, y, e = map(np.array, (q, y, e))
for lo in np.arange(-12, 12, .5):
    j = (q >= lo) & (q < lo + .5)
    if j.sum() > 2: fold.append(['TESS', '%.3f' % q[j].mean(), '%.6f' % (1 + np.average(y[j], weights=e[j]**-2)), '%.6f' % (e[j]**-2.).sum()**-.5])
for x in sorted(set(np.r_[np.arange(-12, 12.1, 1), np.arange(-3, 3.01, .1)].round(2))): fold.append(['model', '%.2f' % x, '%.6f' % (1 - model(np.array([mid[4] + x / 24]), *mid)[0]), ''])
csv.writer(open(os.path.join(HERE, 'folded_light_curve.csv'), 'w', newline='')).writerows(fold); json.dump(out, open(os.path.join(HERE, 'results.json'), 'w'), indent=1)
