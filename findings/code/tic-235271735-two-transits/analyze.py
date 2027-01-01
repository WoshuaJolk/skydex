#!/usr/bin/env python3
"""TIC 235271735: two equal dips 427.85 days apart. Rebuilds the numbers of the report from light_curve.csv, light_curve_checks.csv and gaia_speeds.csv.
usage: python3 analyze.py   (about 1 minute; needs numpy; writes results.json, periods.csv, next_dips.csv and graph.csv)
Steps: depth of both dips in six kinds of light, all measured in the same way; one transit model for both dips together; the orbits that are left; how likely each of them is; heaviest companion allowed by Gaia's speeds; next dips."""
import csv, json, os
from datetime import datetime, timedelta
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); out = {}
DIPS = [(71, 3257.7512), (87, 3685.6029)]                                                     # sector and first guess of the middle (BJD_TDB - 2457000)
RSTAR, MSTAR, LSTAR, LIMB = (0.840, 0.041), (0.907, 0.116), 0.495, (.40, .20)                  # TESS Input Catalog: radius, mass, light (Sun = 1); usual limb darkening for a star of 5283 K in the TESS band
RHO = (MSTAR[0] / RSTAR[0]**3, MSTAR[0] / RSTAR[0]**3 * np.hypot(MSTAR[1] / MSTAR[0], 3 * RSTAR[1] / RSTAR[0])); K0, LONG, PMIN = .047, 6.3 / 24, 5.
mad = lambda x: 1.4826 * np.median(np.abs(x - np.median(x))); read = lambda f: np.genfromtxt(os.path.join(HERE, f), delimiter=',', names=True)
def say(name, text, **k): print('%-10s %s' % (name, text), flush=True); out.update(k)

# ---- depth of each dip: mean of the light within 2.5 hours of the middle against a parabola through the light 4 to 18 hours away; error: scatter of the same measurement at all other moments of the sector
def straight(t, f, e, lo=4., hi=18.):
    h = (t - e) * 24; i = np.abs(h) < hi; h, y = h[i], f[i]; o = np.abs(h) > lo
    if min((h[o] < 0).sum(), (h[o] > 0).sum()) < .35 * (hi - lo) / 24 / np.median(np.diff(t)): return None      # at least a good third of the light on both sides
    for _ in range(3): c = np.polyfit(h[o], y[o], 2); r = 1e6 * (y / np.polyval(c, h) - 1); o = (np.abs(h) > lo) & (np.abs(r) < 4 * mad(r[o]))
    return h, r
def depth(t, f, e, c=0., half=2.5, need=.7):
    q = straight(t, f, e)
    if q is None: return np.nan
    i = np.abs(q[0] - c) < half; return -q[1][i].mean() if i.sum() > need * 12 * half * min(1, .00694 / np.median(np.diff(t))) else np.nan
def measured(t, f, e, c=0.): v = np.array([depth(t, f, x, c) for x in np.arange(t[0] + .5, t[-1] - .5, .1) if all(abs(x - m) > 1.1 for _, m in DIPS)]); v = v[np.isfinite(v)]; return depth(t, f, e, c), mad(v)
A, B = read('light_curve.csv'), read('light_curve_checks.csv'); names = dict(qlp_raw='MIT Quick-Look, raw', qlp_smoothed='MIT Quick-Look, smoothed', circle_11='our images, circle of 1.1 pixels', circle_15='our images, 1.5 pixels', circle_21='our images, 2.1 pixels', circle_29='our images, 2.9 pixels'); D = {}
for k, n in names.items():
    D[k] = []
    for s, m in DIPS: j = (B['sector'] == s) & np.isfinite(B[k]); D[k] += [round(float(x)) for x in measured(B['btjd'][j], B[k][j], m)]
    say('depth', '%-34s S71 %5d +- %3d, S87 %5d +- %3d ppm, difference %+.1f errors' % (n, *D[k], (D[k][2] - D[k][0]) / np.hypot(D[k][1], D[k][3])))
D['light_curve'] = []
for s, m in DIPS: j = A['sector'] == s; D['light_curve'] += [round(float(x)) for x in measured(A['btjd'][j], 1 + A['flux_ppm'][j] / 1e6, m)]
say('depth', '%-34s S71 %5d +- %3d, S87 %5d +- %3d ppm' % ('light_curve.csv', *D['light_curve']), depth_ppm_S71_error_S87_error=D)
for s, m in DIPS:
    j = (B['sector'] == s) & np.isfinite(B['circle_21']); say('beside', 'S%d, 5-hour means of our light (2.1 pixels), plus is brighter: ' % s + ', '.join('%+.1f h %+.0f +- %.0f ppm' % (c, -a, b) for c in (-7.5, -6.5, 6.5, 7.5) for a, b in [measured(B['btjd'][j], B['circle_21'][j], m, c)]))
    for k in ('circle_21', 'qlp_raw'): j = (B['sector'] == s) & np.isfinite(B[k]); h, r = straight(B['btjd'][j], B[k][j], m); print('           %-9s 1-hour means, -6 to +8 h: ' % k + ' '.join('%.0f' % r[np.abs(h - x) < .5].mean() for x in range(-6, 9)))

# ---- one transit for both dips: limb-darkened star, straight path; size k, height b, length L (first to last touch), own middle for each dip; a parabola under each dip
DX, DY = [np.outer(np.sqrt((np.arange(10) + .5) / 10), h(2 * np.pi * (np.arange(20) + .5) / 20)).ravel() for h in (np.cos, np.sin)]      # points spread evenly over a disc
KS, XS = np.linspace(.4, 2.4, 41) * K0, np.linspace(0, 1, 201)
def share(k): g = XS * (1 + k); m2 = 1 - (g[:, None] + k * DX)**2 - (k * DY)**2; m = np.sqrt(np.clip(m2, 0, None)); f = np.where(m2 > 0, 1 - LIMB[0] * (1 - m) - LIMB[1] * (1 - m)**2, 0).mean(1); return f / (1 - LIMB[0] / 3 - LIMB[1] / 6)
TAB = np.array([share(k) for k in KS])
def dark(z, k): i = min(max((k - KS[0]) / (KS[1] - KS[0]), 0), len(KS) - 1.001); j = int(i); return k * k * np.interp(z / (1 + k), XS, TAB[j] * (1 - i + j) + TAB[j + 1] * (i - j), right=0.)      # share of the starlight hidden by a disc of radius k at distance z
def dip(t, k, b, L, T, width=.00694): x = 2 * (t[:, None] + (np.arange(3) - 1) / 3 * width - T) / L; return dark(np.sqrt(b * b + ((1 + k)**2 - b * b) * x * x), k).mean(1)
def window(t, y, m):
    j = np.abs(t - m) < .75; t, y = t[j], y[j]; u = t - m; o = np.abs(u) > LONG / 2 + .04; M = np.column_stack([np.ones(len(t)), u, u * u]); keep = o.copy()
    for _ in range(3): r = y - M @ np.linalg.lstsq(M[keep], y[keep], rcond=None)[0]; e = mad(r[keep]); keep = o & (np.abs(r) < 4 * e)
    ok = np.abs(r - np.where(o, 0, np.median(r[~o]))) < 4.5 * e; q = r[keep]; n = 12; red = max(1, np.std([q[i:i + n].mean() for i in range(0, len(q) - n, n)]) * n**.5 / e); M = M[ok]; return t[ok], y[ok], e * red, M, np.linalg.qr(M / (e * red))[0], red
def misfit(p, w): t, y, e, M, Q, _ = w; r = (y + dip(t, *p)) / e; return r @ r - ((Q.T @ r)**2).sum()
def sample(W, mids, seed, walkers=16, n=3000):
    """Sixteen walkers that step along each other's differences. k, b and L are shared, every dip has its own middle."""
    g = np.random.default_rng(seed); f = lambda p: sum(misfit((*p[:3], p[3 + i]), w) for i, w in enumerate(W)); d = 3 + len(W); X = np.array([[K0 * g.uniform(.9, 1.2), g.uniform(0, .9), LONG * g.uniform(.9, 1.1), *[m + g.normal(0, .004) for m in mids]] for _ in range(walkers)]); V = np.array([f(p) for p in X]); S = []
    for i in range(n):
        for c in range(walkers):
            a, b = g.choice(walkers - 1, 2, replace=False); a, b = a + (a >= c), b + (b >= c); q = X[c] + (1. if i % 8 == 0 else 2.38 / (2 * d)**.5 * g.uniform(.5, 1.1)) * (X[a] - X[b]) + g.normal(0, 1, d) * np.array([1e-5, 1e-3, 1e-5, *[1e-5] * len(W)])
            if KS[0] < q[0] < KS[-1] and 0 <= q[1] < 1 and .05 < q[2] < .6:
                v = f(q)
                if np.log(g.random()) < (V[c] - v) / 2: X[c], V[c] = q, v
        S.append(X.copy())
    return np.array(S[n // 4:]), f
q3 = lambda x: [float('%.4g' % v) for v in np.percentile(x, [50, 15.9, 84.1])]; rs = np.random.default_rng(1); centre = lambda S: np.array([dark(np.array([b]), k)[0] for k, b in S[::40, :2]]) * 1e6; earth = lambda S: S[:, 0] * rs.normal(*RSTAR, len(S)) * 109.08; mids = [m for _, m in DIPS]
def light(k): return [window(B['btjd'][j], B[k][j], m) for s, m in DIPS for j in [(B['sector'] == s) & np.isfinite(B[k])]]
W = [window(A['btjd'][A['sector'] == s], 1 + A['flux_ppm'][A['sector'] == s] / 1e6, m) for s, m in DIPS]; say('light', 'errors per 10 minutes %.0f and %.0f ppm, enlarged by %.2f and %.2f for slow noise' % (W[0][2] * 1e6, W[1][2] * 1e6, W[0][5], W[1][5]))
CH, f = sample(W, mids, 1); half = [CH[:len(CH) // 2].reshape(-1, 5), CH[len(CH) // 2:].reshape(-1, 5)]; S = CH.reshape(-1, 5)[::3]; best = np.median(S, 0); T1, T2 = best[3], best[4]; gap = S[:, 4] - S[:, 3]; d = centre(S); none = sum(((w[1] / w[2])**2).sum() - ((w[4].T @ (w[1] / w[2]))**2).sum() for w in W)
say('together', 'depth %.0f +- %.0f ppm, size %.4f (%.4f to %.4f) of the star, %.2f (%.2f to %.2f) Earth radii, length %.2f (%.2f to %.2f) h, height %.2f (%.2f to %.2f); chi2 better than no dip by %.0f; halves of the run differ by at most %.2f sigma' % (d.mean(), d.std(), *q3(S[:, 0]), *q3(earth(S)), *q3(S[:, 2] * 24), *q3(S[:, 1]), none - f(best), max(abs(half[0][:, j].mean() - half[1][:, j].mean()) / S[:, j].std() for j in range(5))),
    depth_fit_ppm=[round(d.mean()), round(d.std())], size_ratio=q3(S[:, 0]), radius_earth_all_orbits_equal=q3(earth(S)), length_h_all_orbits_equal=q3(S[:, 2] * 24), chi2_gain=round(none - f(best)), middles_bjd_tdb=[[round(T1 + 2457000, 4), round(S[:, 3].std(), 4)], [round(T2 + 2457000, 4), round(S[:, 4].std(), 4)]], gap_d=[round(float(np.median(gap)), 4), round(float(gap.std()), 4)])
say('middles', '%.4f +- %.4f and %.4f +- %.4f, gap %.4f +- %.4f d' % (T1 + 2457000, S[:, 3].std(), T2 + 2457000, S[:, 4].std(), np.median(gap), gap.std()))
single = {}
for i, (s, m) in enumerate(DIPS): X = sample([W[i]], [m], 10 + i, n=2000)[0].reshape(-1, 4)[::3]; c = centre(X); single['S%d' % s] = dict(depth_ppm=[round(c.mean()), round(c.std())], length_h=q3(X[:, 2] * 24), radius_earth=q3(earth(X))); say('S%d alone' % s, 'depth %.0f +- %.0f ppm, length %.2f (%.2f to %.2f) h, %.2f (%.2f to %.2f) Earth radii' % (c.mean(), c.std(), *q3(X[:, 2] * 24), *q3(earth(X))))
out['each_dip_alone'] = single; X = sample(light('qlp_raw'), mids, 3, n=2000)[0].reshape(-1, 5)[::3]; c = centre(X); say('Quick-Look', 'the same fit to both dips in the raw light of MIT: depth %.0f +- %.0f ppm, length %.2f (%.2f to %.2f) h, %.2f (%.2f to %.2f) Earth radii' % (c.mean(), c.std(), *q3(X[:, 2] * 24), *q3(earth(X))), quick_look_fit=dict(depth_ppm=[round(c.mean()), round(c.std())], length_h=q3(X[:, 2] * 24), radius_earth=q3(earth(X))))

# ---- which orbits are left? depth at every moment that an orbit predicts, in our light of all six sectors
L = {}
for s in sorted(set(A['sector'].astype(int))): j = A['sector'] == s; t, y = A['btjd'][j], 1 + A['flux_ppm'][j] / 1e6; v = np.array([depth(t, y, x) for x in np.arange(t[0] + .2, t[-1] - .2, .1) if min(abs(x - T1), abs(x - T2)) > .5]); L[s] = t, y, mad(v[np.isfinite(v)])
say('sectors', 'scatter of the depth at other moments: ' + ', '.join('S%d %.0f' % (s, L[s][2]) for s in L) + ' ppm', depth_scatter_ppm={'S%d' % s: round(float(L[s][2])) for s in L})
def look(c):
    for s, (t, y, e) in L.items():
        if t[0] < c < t[-1]: v = [depth(t, y, c + o) for o in (-.03, 0, .03)]; return (s, c, np.nanmax(v), e) if np.isfinite(v).any() else None      # the deepest of three nearby moments counts, in the planet's favour
rows, left, Dm = [['fraction', 'period_d', 'verdict', 'sector', 'moment_bjd_tdb', 'depth_ppm', 'error_ppm']], [], min(D['light_curve'][0], D['light_curve'][2]); weak = 99
for n in range(1, int((T2 - T1) / PMIN) + 1):
    P = (T2 - T1) / n; k = np.arange(int((1400 - T1) / P) - 1, int((4420 - T1) / P) + 2); v = [x for x in (look(T1 + i * P) for i in k if i not in (0, n)) if x]; bad = sorted([x for x in v if (Dm - x[2]) / x[3] > 4], key=lambda x: (x[2] - Dm) / x[3]); w = bad[:1] or sorted(v, key=lambda x: (x[2] - Dm) / x[3])[:1]; left += [] if bad else [n]; weak = min(weak, (Dm - bad[0][2]) / bad[0][3]) if bad else weak
    rows += [['1/%d' % n, '%.4f' % P, 'ruled out' if bad else 'left'] + (['S%d' % w[0][0], '%.3f' % (w[0][1] + 2457000), '%.0f' % w[0][2], '%.0f' % w[0][3]] if w else ['no light', '', '', ''])]
csv.writer(open(os.path.join(HERE, 'periods.csv'), 'w', newline='')).writerows(rows); [print('           ' + ' '.join(r)) for r in rows[1:] if r[2] == 'left']; PL = [(T2 - T1) / n for n in left]
say('orbits', 'left: %s d; ruled out %d of %d down to %g d, the weakest case by %.1f sigma' % (', '.join('%.3f' % p for p in PL), len(rows) - 1 - len(left), len(rows) - 1, PMIN, weak), periods_left_d=[round(p, 4) for p in PL], periods_error_d=[round(float(gap.std()) / n, 4) for n in left], periods_ruled_out=len(rows) - 1 - len(left), weakest_exclusion_sigma=round(float(weak), 1))

# ---- how likely is each? Equal numbers of planets per factor in period, chance to cross and chance to catch it (together P^-5/3), and: does the length of the dip fit this star?
g = np.random.default_rng(5); N = 400000; e, w = np.abs(g.normal(0, .2, N)), g.uniform(0, 2 * np.pi, N); ok = e < .8; rho = np.clip(g.normal(*RHO, N), .3, None); lf = np.log(np.sqrt(1 - e**2) / (1 + e * np.sin(w)) * (rho / RHO[0])**(-1 / 3)); pdf, edge = np.histogram(lf[ok], bins=np.arange(-2, 2, .02), weights=((1 + e * np.sin(w)) / (1 - e**2))[ok], density=True); cen = (edge[1:] + edge[:-1]) / 2; K, Bb, Ln = S[:, 0], S[:, 1], S[:, 2]
WT = np.array([P**(-5 / 3) * np.interp(np.log(Ln * np.pi / P * 4.2083 * (P * P * RHO[0])**(1 / 3) / np.sqrt((1 + K)**2 - Bb**2)), cen, pdf, left=0, right=0) / Ln for P in PL]); pr = WT.sum(1) / WT.sum(); wt = WT.sum(0) / WT.sum(); wq = lambda x: (lambda o: [float('%.4g' % v) for v in np.interp([.5, .159, .841], np.cumsum(wt[o]), x[o])])(np.argsort(x)); size = earth(S)
say('planet', '%.2f (%.2f to %.2f) Earth radii, length %.2f (%.2f to %.2f) h, height %.2f (%.2f to %.2f)' % (*wq(size), *wq(Ln * 24), *wq(Bb)), radius_earth=wq(size), length_h=wq(Ln * 24), impact=wq(Bb)); au = [((P / 365.25)**2 * MSTAR[0])**(1 / 3) for P in PL]
for P, p, a in zip(PL, pr, au): print('           %8.3f d: %4.1f %%, %.2f au, %.2f times the light of Earth, %.0f K without greenhouse or reflection' % (P, 100 * p, a, LSTAR / a**2, 278.6 * (LSTAR / a**2)**.25))
out.update(chance_percent=[round(100 * float(p), 1) for p in pr], distance_au=[round(float(a), 3) for a in au], light_earth=[round(float(LSTAR / a**2), 2) for a in au], temperature_k=[round(278.6 * (LSTAR / a**2)**.25) for a in au])

# ---- Gaia DR4 speeds of the star: the heaviest companion allowed on each orbit left (circular, timed by the dips; 3 sigma)
V = read('gaia_speeds.csv'); t, v, w = V['bjd'] - 2457000, V['speed_km_s'], V['error_km_s']**-2.; chi = (w * (v - (w * v).sum() / w.sum())**2).sum(); mj, heavy = np.logspace(-1, 3, 3000), []
for P in PL: M = np.column_stack([np.ones(len(t)), -np.sin(2 * np.pi * (t - T1) / P)]); C = np.linalg.inv((M * w[:, None]).T @ M); Kv = (C @ (M.T @ (w * v)))[1]; heavy.append(np.interp(max(Kv, 0) + 3 * C[1, 1]**.5 * max(1, chi / (len(t) - 1))**.5, .0284329 * mj * (MSTAR[0] + mj * 9.546e-4)**(-2 / 3) * (P / 365.25)**(-1 / 3), mj))
say('speeds', '%d Gaia speeds, scatter %.2f km/s, typical error %.2f, chi2 %.1f for %d if constant; companion lighter than %s Jupiter masses on the orbits left' % (len(t), v.std(ddof=1), np.median(V['error_km_s']), chi, len(t) - 1, ', '.join('%.0f' % x for x in heavy)), speeds=len(t), speeds_scatter_km_s=round(float(v.std(ddof=1)), 2), speeds_error_km_s=round(float(np.median(V['error_km_s'])), 2), speeds_chi2=round(float(chi), 1), heaviest_companion_jupiter=[round(float(x), 1) for x in heavy])

# ---- next dips (from 1 January 2027; BJD_TDB is taken as it is, it differs from UT at Earth by less than 10 minutes) and the table for the graph
nx = {}
for n, P in zip(left, PL):
    for k in range(1, 200):
        m = T2 + k * P
        if 4406.5 < m < 4800: j = [x for x in nx if abs(x - m) < .02]; nx.setdefault(j[0] if j else m, []).append((P, (S[:, 4] + k * gap / n).std()))
rows = [['bjd_tdb', 'error_d', 'date_ut', 'orbits_d']] + [['%.3f' % (m + 2457000), '%.3f' % max(e for _, e in nx[m]), (datetime(2014, 12, 8, 12) + timedelta(days=float(m))).strftime('%Y-%m-%d %H:%M'), ' '.join('%.1f' % p for p, _ in nx[m])] for m in sorted(nx)]
csv.writer(open(os.path.join(HERE, 'next_dips.csv'), 'w', newline='')).writerows(rows); [print('           ' + ' | '.join(r)) for r in rows[:12]]
model = lambda h: 1 - dip(np.array([h / 24]), *best[:3], 0.)[0]; G = [['hours_from_middle', 'dip_november_2023', 'dip_january_2025', 'error', 'transit_model']]
for i, (w, m) in enumerate(zip(W, (T1, T2))):
    t, y, e, M, *_ = w; c = np.linalg.lstsq(M, y + dip(t, *best[:3], m), rcond=None)[0]; r = y - M @ c
    for x in np.arange(-11.75, 12, .5): j = np.abs((t - m) * 24 - x) < .25; G += [['%.2f' % ((t[j].mean() - m) * 24)] + [('%.6f' % (1 + r[j].mean())) if i == q else '' for q in (0, 1)] + ['%.6f' % (e / j.sum()**.5), '']] if j.sum() > 1 else []
for h in sorted(set(np.r_[-12, 12, np.arange(-3.6, 3.61, .15)].round(2))): G += [['%.2f' % h, '', '', '', '%.6f' % model(h)]]
csv.writer(open(os.path.join(HERE, 'graph.csv'), 'w', newline='')).writerows(G); json.dump(out, open(os.path.join(HERE, 'results.json'), 'w'), indent=1)
