#!/usr/bin/env python3
"""HIP 28304 (TIC 99475498): two equal dips 526.6 days apart. Rebuilds the numbers in the report from light_curve_dips.csv and light_curve_other.csv,
which make_light_curve.py makes from the raw TESS images.   usage: python3 analyze.py   (about 1 minute; needs numpy)"""
import csv, json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); out = {}
B = np.genfromtxt(os.path.join(HERE, 'light_curve_dips.csv'), delimiter=',', names=True); O, F10 = [np.genfromtxt(os.path.join(HERE, f), delimiter=',', names=True) for f in ('light_curve_other.csv', 'light_curve_10min.csv')]
DIPS, LONG, K0, PMIN, NEXT = [(60, 2947.145), (79, 3473.736)], 7.2 / 24, 0.043, 8, (4405.5, 4770)      # sector and middle (BJD_TDB - 2457000) of each dip, length (d), first guess of the size ratio, shortest period tested (d), dates for the forecast
RSTAR, MSTAR, RHO, LSTAR = (0.821, 0.046), 0.88, (1.59, 0.29), 0.437                      # star, from the TESS Input Catalog: radius, mass, density, light (Sun = 1)
SKY = {60: (-0.0489, -0.00871, 0.01013, -0.04789), 79: (0.0501, -0.01369, 0.0096, 0.05128)}      # detector axes on the sky, from the image headers: pixels per arcsec (x east, x north, y east, y north)
CENTRE, OTHERS = (-0.3, -0.2), {'the G = 15.8 star': (14.3, 12.5), 'the G = 14.4 star': (-41.7, -21.4)}      # arcsec east and north of the star: centre of all light within 2.6 pixels, and neighbours that could cause the dip (Gaia DR3)
mad = lambda x: 1.4826 * np.median(np.abs(x - np.median(x))); LIMB = (.36, .22)
def say(name, text, **k): print('%-10s %s' % (name, text), flush=True); out.update(k)
def mean(d, e): w = np.asarray(e, float)**-2; return (np.asarray(d) * w).sum() / w.sum(), w.sum()**-.5

# ---- the two dips: limb-darkened star, straight path; size k, height b, length L, middle T; a straight line under each dip
DX, DY = [np.outer(np.sqrt((np.arange(10) + .5) / 10), h(2 * np.pi * (np.arange(20) + .5) / 20)).ravel() for h in (np.cos, np.sin)]      # points spread evenly over a disc
KS, XS = np.linspace(.4, 2.4, 41) * K0, np.linspace(0, 1, 201)
def share(k):
    g = XS * (1 + k); m2 = 1 - (g[:, None] + k * DX)**2 - (k * DY)**2; m = np.sqrt(np.clip(m2, 0, None)); f = np.where(m2 > 0, 1 - LIMB[0] * (1 - m) - LIMB[1] * (1 - m)**2, 0).mean(1); return f / (1 - LIMB[0] / 3 - LIMB[1] / 6)
TAB = np.array([share(k) for k in KS])
def dark(z, k):
    """Share of the starlight hidden by a disc of radius k (star = 1) at distance z from its centre."""
    i = min(max((k - KS[0]) / (KS[1] - KS[0]), 0), len(KS) - 1.001); j = int(i); return k * k * np.interp(z / (1 + k), XS, TAB[j] * (1 - i + j) + TAB[j + 1] * (i - j), right=0.)
def dip(t, k, b, L, T, width=.00694): x = 2 * (t[:, None] + (np.arange(3) - 1) / 3 * width - T) / L; return dark(np.sqrt(b * b + ((1 + k)**2 - b * b) * x * x), k).mean(1)
W = []
for s, m in DIPS:
    A = F10[F10['sector'] == s]; ta = A['time_btjd']; after = ta[1:][np.diff(ta) > .1]; j = (np.abs(ta - m) < .75) & np.array([not any(0 <= x - a < .1 for a in after) for x in ta]);      # not the first 2.4 h after a pause: the light is disturbed there
    tw, y = A['time_btjd'][j], A['flux'][j] - 1; o = np.abs(tw - m) > LONG / 2 + .03; M = np.column_stack([np.ones(j.sum()), tw - m]); r = y - M @ np.linalg.lstsq(M[o], y[o], rcond=None)[0]; e = mad(r[o]); ok = np.abs(r - np.where(o, 0, np.median(r[~o]))) < 4.5 * e
    q = r[o]; n = 12; red = max(1, np.std([q[i:i + n].mean() for i in range(0, len(q) - n, n)]) * n**.5 / e); W.append((tw[ok], y[ok], np.full(ok.sum(), e * red), M[ok])); say('S%d' % s, 'scatter outside the dip %.0f ppm per 10 minutes, errors enlarged by %.2f for slow noise' % (e * 1e6, red))
W = [(t, y, e, M, np.linalg.qr(M / e[:, None])[0]) for t, y, e, M in W]
def misfit(p, w):
    t, y, e, M, Q = w; r = (y + dip(t, *p)) / e; return r @ r - ((Q.T @ r)**2).sum()
def sample(ws, seed, walkers=16, n=4000):
    """Both dips together (ws = 2 windows): k, b, L shared, own middles; or one dip alone. 16 walkers that step along each other's differences."""
    g = np.random.default_rng(seed); f = lambda p: sum(misfit((*p[:3], p[3 + i]), W[w]) for i, w in enumerate(ws)); d = 3 + len(ws); X = np.array([[K0 * g.uniform(.9, 1.2), g.uniform(0, .95), LONG * g.uniform(.9, 1.15), *[DIPS[w][1] + g.normal(0, .004) for w in ws]] for _ in range(walkers)]); V = np.array([f(p) for p in X]); S = []
    for i in range(n):
        for c in range(walkers):
            a, b = g.choice(walkers - 1, 2, replace=False); a, b = a + (a >= c), b + (b >= c); q = X[c] + (1. if i % 8 == 0 else 2.38 / (2 * d)**.5 * g.uniform(.5, 1.1)) * (X[a] - X[b]) + g.normal(0, 1, d) * np.array([1e-5, 1e-3, 1e-5, *[1e-5] * len(ws)])
            if KS[0] < q[0] < KS[-1] and 0 <= q[1] < 1 and .05 < q[2] < 1:
                v = f(q)
                if np.log(g.random()) < (V[c] - v) / 2: X[c], V[c] = q, v
        S.append(X.copy())
    return np.array(S[n // 4:]), f
q3 = lambda x: [float('%.4g' % v) for v in np.percentile(x, [50, 15.9, 84.1])]; rs = np.random.default_rng(1); own = []
for i in (0, 1):
    S = sample([i], 10 + i)[0].reshape(-1, 4)[::3]; d = np.array([dark(np.array([b]), k)[0] for k, b in S[::40, :2]]) * 1e6; r = S[:, 0] * rs.normal(*RSTAR, len(S)) * 109.08; own.append((d.mean(), d.std(), S[:, 2].mean() * 24, S[:, 2].std() * 24)); say('S%d' % DIPS[i][0], 'middle %.4f +- %.4f, depth %.0f +- %.0f ppm, length %.2f +- %.2f h, %.2f (%.2f to %.2f) Earth radii' % (np.median(S[:, 3]) + 2457000, S[:, 3].std(), *own[-1], *q3(r)), **{'dip%d' % (i + 1): dict(sector=DIPS[i][0], mid_bjd_tdb=[round(np.median(S[:, 3]) + 2457000, 4), round(S[:, 3].std(), 4)], depth_ppm=[round(own[-1][0]), round(own[-1][1])], length_h=[round(own[-1][2], 2), round(own[-1][3], 2)])})
CH, f = sample([0, 1], 1); half = [CH[:len(CH) // 2].reshape(-1, 5), CH[len(CH) // 2:].reshape(-1, 5)]; S = CH.reshape(-1, 5)[::3]; agree = max(abs(half[0][:, j].mean() - half[1][:, j].mean()) / S[:, j].std() for j in range(5)); best = np.median(S, 0); gap = S[:, 4] - S[:, 3]; depth = np.array([dark(np.array([b]), k)[0] for k, b in S[::40, :2]]) * 1e6; none = sum(((w[1] / w[2])**2).sum() - ((w[4].T @ (w[1] / w[2]))**2).sum() for w in W)
say('together', 'one planet for both: depth %.0f +- %.0f ppm; better than no planet by %.0f in chi2; first and second half of the run differ by at most %.2f sigma' % (depth.mean(), depth.std(), none - f(best), agree), depth_ppm=[round(depth.mean()), round(depth.std())], chi2_gain=round(none - f(best)), halves_differ_sigma=round(agree, 2))

# ---- which periods are left? depth at every moment that a period predicts, in the star's own raw light (cubic curve over 1.5 d and a flat step)
def step(t, y, c):
    j = np.abs(t - c) < .75; u = (t[j] - c) / .75; inn = np.abs(t[j] - c) < LONG / 2 * .9
    if inn.sum() < .55 * LONG * .9 / .0208 or (u < -LONG / 1.5).sum() + (u > LONG / 1.5).sum() < 20: return np.nan
    M = np.column_stack([np.ones(j.sum()), u, u**2, u**3, -1. * inn]); w = np.ones(j.sum())
    for _ in range(4): b = np.linalg.lstsq(M * w[:, None], y[j] * w, rcond=None)[0]; r = y[j] - M @ b; w = (np.abs(r) < 4 * mad(r)) * 1.
    return b[-1] * 1e6
L, Z = {}, {}; T1, T2 = np.median(S[:, 3]), np.median(S[:, 4])
for X in (B, O):
    for s in sorted(set(X['sector'].astype(int))):
        A = X[X['sector'] == s]; parts = [(A['time_btjd'][A['part'] == p], A['raw_flux'][A['part'] == p]) for p in sorted(set(A['part']))]; z = np.array([step(t, y, c) for t, y in parts for c in np.arange(t[0] + LONG / 2, t[-1] - LONG / 2, .1) if min(abs(c - T1), abs(c - T2)) > LONG]); z = z[np.isfinite(z)]; L[s] = parts, mad(z)
def rough(s, c): z = np.array([step(t, y, x) for t, y in L[s][0] for x in np.arange(max(t[0], c - 2.5), min(t[-1], c + 2.5), .05) if abs(x - c) > LONG]); return mad(z[np.isfinite(z)])      # scatter of the depth within 2.5 d of a moment
say('raw light', 'scatter of the depth at other moments: ' + ', '.join('S%d %.0f' % (s, L[s][1]) for s in sorted(L)) + ' ppm')
def look(c):
    for s, (parts, e) in L.items():
        for t, y in parts:
            if t[0] - .05 < c < t[-1] + .05: d = [step(t, y, c + o) for o in (-.04, -.02, 0, .02, .04)]; return (s, c, np.nanmax(d), e) if np.isfinite(d).any() else None        # the deepest of five nearby moments counts, in the planet's favour
rows, left, D = [['fraction', 'period_d', 'verdict', 'sector', 'moment_bjd_tdb', 'depth_ppm', 'error_ppm']], [], depth.mean()
for n in range(1, int((T2 - T1) / PMIN) + 1):
    P = (T2 - T1) / n; k = np.arange(int((1300 - T1) / P) - 1, int((4400 - T1) / P) + 2); v = [x for x in (look(T1 + i * P) for i in k if i not in (0, n)) if x]; bad = [x for x in v if (D - x[2]) / x[3] > 4]; left += [] if bad else [n]; rows += [['1/%d' % n, '%.3f' % P, 'ruled out' if bad else 'left', 'S%d' % x[0], '%.3f' % (x[1] + 2457000), '%.0f' % x[2], '%.0f' % x[3]] for x in (sorted(bad, key=lambda x: x[2] - D + 0 * x[3])[:1] or v or [(0, 0, 0, 0)])]
csv.writer(open(os.path.join(HERE, 'periods.csv'), 'w', newline='')).writerows(rows); print('\n'.join('           ' + ' '.join(r) for r in rows[1:] if r[2] == 'left'))
seen = sorted({(r[3], r[4], r[5]) for r in rows[1:] if r[2] == 'left' and r[3] != 'S0'}); [say('covered', 'moment %s in %s that every period left predicts: depth %s ppm; within 2.5 d the depth scatters by %.0f ppm' % (m, s, d, rough(int(s[1:]), float(m) - 2457000)), third=[s, float(m), int(d), round(rough(int(s[1:]), float(m) - 2457000))]) for s, m, d in seen]
weakest = min((D - float(r[5])) / float(r[6]) for r in rows[1:] if r[2] != 'left'); say('periods', 'left: %s d; ruled out: %d, the weakest case by %.1f sigma' % (', '.join('%.3f' % ((T2 - T1) / n) for n in left), int((T2 - T1) / PMIN) - len(left), weakest), periods_left_d=[round((T2 - T1) / n, 3) for n in left], periods_ruled_out=int((T2 - T1) / PMIN) - len(left), weakest_exclusion_sigma=round(weakest, 1))

# ---- how likely is each? Equal numbers of planets per factor in period, chance to cross and chance to catch it (together P^-5/3), and: does the length of the dip fit this star?
g = np.random.default_rng(5); N = 400000; e, w = np.abs(g.normal(0, .2, N)), g.uniform(0, 2 * np.pi, N); ok = e < .8; rho = np.clip(g.normal(*RHO, N), .3, None); lf = np.log(np.sqrt(1 - e**2) / (1 + e * np.sin(w)) * (rho / RHO[0])**(-1 / 3)); pdf, edge = np.histogram(lf[ok], bins=np.arange(-2, 2, .02), weights=((1 + e * np.sin(w)) / (1 - e**2))[ok], density=True); cen = (edge[1:] + edge[:-1]) / 2; K, Bb, Ln = S[:, 0], S[:, 1], S[:, 2]; WT = []
for n in left: P = (T2 - T1) / n; WT.append(P**(-5 / 3) * np.interp(np.log(Ln * np.pi / P * 4.2083 * (P * P * RHO[0])**(1 / 3) / np.sqrt((1 + K)**2 - Bb**2)), cen, pdf, left=0, right=0) / Ln)       # orbits: mild eccentricity (0.2), star's density with its error
WT = np.array(WT); pr = WT.sum(1) / WT.sum(); wt = WT.sum(0) / WT.sum(); wq = lambda x: (lambda o: [float('%.4g' % v) for v in np.interp([.5, .159, .841], np.cumsum(wt[o]), x[o])])(np.argsort(x)); size = K * rs.normal(*RSTAR, len(S)) * 109.08; say('planet', '%.2f (%.2f to %.2f) Earth radii, length %.2f (%.2f to %.2f) h, height %.2f (%.2f to %.2f)' % (*wq(size), *wq(Ln * 24), *wq(Bb)), radius_earth=wq(size), radius_ratio=wq(K), length_h=wq(Ln * 24), impact=wq(Bb)); best[:3] = [wq(x)[0] for x in (K, Bb, Ln)]; S = S[g.choice(len(S), len(S), p=wt)]; gap = S[:, 4] - S[:, 3]; say('times', 'middles %.4f +- %.4f and %.4f +- %.4f, %.4f +- %.4f d apart' % (np.median(S[:, 3]) + 2457000, S[:, 3].std(), np.median(S[:, 4]) + 2457000, S[:, 4].std(), np.median(gap), gap.std()), mid1_bjd_tdb=[round(np.median(S[:, 3]) + 2457000, 4), round(S[:, 3].std(), 4)], mid2_bjd_tdb=[round(np.median(S[:, 4]) + 2457000, 4), round(S[:, 4].std(), 4)], days_between=[round(np.median(gap), 4), round(gap.std(), 4)])      # from here on only solutions that fit the star's density
au = [(((T2 - T1) / n / 365.25)**2 * MSTAR)**(1 / 3) for n in left]
for n, p, a in zip(left, pr, au): print('           %8.3f d: %4.1f %%, %.2f au, %.2f times the light of Earth, %.0f K without greenhouse or reflection' % ((T2 - T1) / n, 100 * p, a, LSTAR / a**2, 278.6 * (LSTAR / a**2)**.25))
out.update(chance_percent=[round(100 * float(p), 1) for p in pr], distance_au=[round(float(a), 3) for a in au], light_earth=[round(float(LSTAR / a**2), 2) for a in au])

# ---- Gaia DR4 speeds of the star: the heaviest companion allowed at each period left (circular orbit, timed by the dips; 3 sigma)
V = np.genfromtxt(os.path.join(HERE, 'gaia_speeds.csv'), delimiter=',', names=True); t, v, w = V['bjd_tdb'] - 2457000, V['speed_km_s'], V['error_km_s']**-2.; chi = (w * (v - (w * v).sum() / w.sum())**2).sum(); mj, heavy = np.logspace(-1, 3, 3000), []
for P in [(T2 - T1) / n for n in left]: A = np.column_stack([np.ones(len(t)), -np.sin(2 * np.pi * (t - T1) / P)]); C = np.linalg.inv((A * w[:, None]).T @ A); K = (C @ (A.T @ (w * v)))[1]; heavy.append(np.interp(max(K, 0) + 3 * C[1, 1]**.5 * max(1, chi / (len(t) - 1))**.5, .0284329 * mj * (MSTAR + mj * 9.546e-4)**(-2 / 3) * (P / 365.25)**(-1 / 3), mj))
say('speeds', '%d Gaia speeds, chi2 %.1f for %d if constant; companion lighter than %s Jupiter masses at the periods left' % (len(t), chi, len(t) - 1, ', '.join('%.0f' % x for x in heavy)), speeds=len(t), speeds_chi2=round(chi, 1), heaviest_companion_jupiter=[round(float(x), 1) for x in heavy])

# ---- where is the light missing? shift of the centre of light in each dip, after the field's motion is taken out
X = []
for (s, m0), m in zip(DIPS, (T1, T2)):
    A = B[B['sector'] == s]; t = A['time_btjd']; I = np.linalg.inv(np.array(SKY[s]).reshape(2, 2)); part = A['part']
    def shift(c, col):
        j = (np.abs(t - c) < 1.) & (part == part[np.argmin(np.abs(t - c))]); u = t[j] - c; inn = np.abs(u) < LONG / 2 * .9
        if inn.sum() < .7 * LONG * .9 / .0208 or j.sum() < 50: return np.nan
        M = np.column_stack([np.ones(j.sum()), u, u**2, u**3, A['field_x'][j] - A['field_x'][j].mean(), A['field_y'][j] - A['field_y'][j].mean(), -1. * inn]); return np.linalg.lstsq(M, A[col][j], rcond=None)[0][-1]
    far = [c for c in np.arange(t[0] + .4, t[-1] - .4, .1) if abs(c - m) > 1.2 * LONG]; ex, ey = [mad(np.array([v for v in (shift(c, q) for c in far) if np.isfinite(v)])) for q in ('star_x', 'star_y')]; en = I @ [shift(m, 'star_x'), shift(m, 'star_y')] / (D * 1e-6); ee = np.sqrt(I**2 @ [ex**2, ey**2]) / (D * 1e-6); X.append((en[0] + CENTRE[0], ee[0], en[1] + CENTRE[1], ee[1])); print('           S%d: missing light %.1f +- %.1f arcsec east, %.1f +- %.1f north of the star' % (s, *X[-1]))
X = np.array(X); E, Nn = mean(X[:, 0], X[:, 1]), mean(X[:, 2], X[:, 3]); chi = lambda a, b: (((X[:, 0] - a) / X[:, 1])**2 + ((X[:, 2] - b) / X[:, 3])**2).sum(); say('place', 'missing light lies %.1f +- %.1f arcsec east and %.1f +- %.1f north of the star; misfit for 4 numbers: star %.1f, %s' % (*E, *Nn, chi(0, 0), ', '.join('%s %.0f' % (k, chi(*v)) for k, v in OTHERS.items())), place_arcsec=[round(float(x), 1) for x in (*E, *Nn)], place_misfit={'the star': round(float(chi(0, 0)), 1), **{k: round(float(chi(*v))) for k, v in OTHERS.items()}})

# ---- next crossings, and the table for the figure
nx = []
for n in left:
    k = np.arange(1, 400); m = S[:, 4][:, None] + (gap / n)[:, None] * k; md, sd = np.median(m, 0), m.std(0); use = (md > NEXT[0]) & (md < NEXT[1]); nx.append(['%.4f +- %.4f' % (a + 2457000, b) for a, b in zip(md[use], sd[use])]); print('           %.3f d, next middles (BJD_TDB): %s' % ((T2 - T1) / n, '; '.join(nx[-1][:6])))
out['next_mid_times_bjd_tdb'] = dict(zip(['%.3f' % ((T2 - T1) / n) for n in left], nx)); fold = [['series', 'hours_from_middle', 'relative_flux', 'error']]      # half-hour averages of both dips and the fitted model
for (s, _), (t, y, e, M, _), m in zip(DIPS, W, (T1, T2)): mo = dip(t, *best[:3], m); c = np.linalg.lstsq(M, y + mo, rcond=None)[0]; r = y - M @ c; bins = [np.abs(t - m - x) < .0104 for x in np.arange(-21, 22) * .0208]; fold += [['S%d' % s, '%.2f' % ((t[j].mean() - m) * 24), '%.6f' % (1 + r[j].mean()), '%.6f' % (e[0] / j.sum()**.5)] for j in bins if j.sum() > 1]
h = sorted(set(np.r_[np.arange(-10.5, 10.6, 1), np.arange(-LONG * 14, LONG * 14, .15)].round(2))); fold += [['model', '%.2f' % x, '%.6f' % (1 - dip(np.array([x / 24]), *best[:3], 0.)[0]), ''] for x in h]; csv.writer(open(os.path.join(HERE, 'dips.csv'), 'w', newline='')).writerows(fold); json.dump(out, open(os.path.join(HERE, 'results.json'), 'w'), indent=1)
