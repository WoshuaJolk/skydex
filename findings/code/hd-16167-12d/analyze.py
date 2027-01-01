#!/usr/bin/env python3
"""HD 16167: rebuilds the numbers of the page from light_curve.csv (official TESS light) and light_curve_pixels.csv (measured from the raw images).
Sectors 97 and 104 to 107 have no official light curve; there the light from the raw images is used throughout ('official_light' in results.json = official light plus these sectors).

The star's own changes are described by a Gaussian process, fitted to every sector separately: two smooth terms (Matern 3/2 and 5/2) plus white noise. A dip of given length then has
one best detection strength, S/N = N / sqrt(D), with N = -d'C^-1 y and D = d'C^-1 d (d = shape of the dip, C = covariance, y = light). Nothing is smoothed away beforehand and the
predicted dips are NOT treated differently from any other moment. Points more than 3.8 sigma too bright (and up to two points after them) and lone points 6.5 sigma too faint are left out.
usage: python3 analyze.py   (a few minutes; writes results.json, transits.csv, folded_light_curve.csv; needs numpy and scipy)"""
import csv, json, os
from multiprocessing import Pool
import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__)); DT = 1 / 144.; LENGTHS = (20, 25, 30, 36)                # lengths of a dip in steps of 10 minutes
P0, T0 = 12.42104, 4201.1917                                   # start values of period and mid-time (BTJD); the search itself is in blind_search.py
STAR = dict(radius=(1.27, .05), mass=(1.04, .08), light=(1.73, .08), dark=(.29, .26))           # radius, mass, light (Sun = 1) with errors; limb darkening in the TESS band
SIZE, EARLY = 0.0175, 97                                      # planet/star size ratio used for the shape; sectors up to this number predict the later ones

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

def table(name):
    """A light curve; sectors that did not fit into one file go on in name_2.csv."""
    return np.concatenate([np.genfromtxt(os.path.join(HERE, f), delimiter=',', names=True) for f in (name, name.replace('.csv', '_2.csv'), name.replace('.csv', '_3.csv')) if os.path.exists(os.path.join(HERE, f))])

def read(name, sector):
    A = table(name); A = A[(A['sector'] == sector) & (A['covered'] > 3)]; i = np.floor(A['btjd'] * 144).astype(int); part = np.split(np.arange(len(i)), np.where(np.diff(i) > 72)[0] + 1)
    part = [x[(i[x] >= i[x[0]] + 30) & (i[x] <= i[x[-1]] - 30)] for x in part if i[x[-1]] - i[x[0]] > 200]                 # the first and the last 5 hours of every stretch are left out
    return i, A['flux_ppm'] / 1e3, A['covered'] / 10, [x for x in part if len(x) > 60]

def sectors(name): return sorted({int(v) for v in table(name)['sector']})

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

def crossings(S, P, T, m):
    """N and D of every predicted dip."""
    r = []
    for s in S:
        N, D = s['stat'][m]; a = s['first'] * DT
        for n in range(int(np.ceil((a - T) / P)), int(np.floor((a + s['size'] * DT - T) / P)) + 1):
            j = int(round((T + n * P) / DT - s['first'] + m // 2 - m / 2))
            if 0 <= j < s['size'] and D[j] > 0: r.append((n, s['sector'], N[j], D[j]))
    return np.array(r).reshape(-1, 4)

mean = lambda r: [round(1e3 * r[:, 2].sum() / r[:, 3].sum()), round(1e3 / r[:, 3].sum()**.5)] if len(r) else None; sn = lambda r: float(r[:, 2].sum() / r[:, 3].sum()**.5) if len(r) else 0.

def transit(x, P, aR, b, k, u=STAR['dark']):
    """Light lost by a small planet in front of a limb-darkened star (as a multiple of the undarkened loss k^2), averaged over 10 minutes; circular orbit."""
    out = 0
    for o in (np.arange(5) - 2) / 5 * DT:
        w = 2 * np.pi * (x + o) / P; d = np.where(np.cos(w) > 0, np.sqrt((aR * np.sin(w))**2 + (b * np.cos(w))**2), 9.); mu = np.sqrt(np.clip(1 - np.clip(d, 0, 1)**2, 0, 1)); flat = 1 - u[0] / 3 - u[1] / 6; I = np.where(d < 1, 1 - u[0] * (1 - mu) - u[1] * (1 - mu)**2, 1 - u[0] - u[1]) / flat
        q = np.sqrt(np.clip((k + 1 - d) * (d + k - 1) * (d - k + 1) * (d + k + 1), 0, None)) / 2; edge = (k * k * np.arccos(np.clip((d * d + k * k - 1) / (2 * d * k + 1e-12), -1, 1)) + np.arccos(np.clip((d * d + 1 - k * k) / (2 * d + 1e-12), -1, 1)) - q) / (np.pi * k * k); out = out + np.where(d <= 1 - k, 1., np.where(d < 1 + k, edge, 0.)) * I / 5
    return -out

def windows(S, P, T, half=.9):
    """Light around every predicted dip with the inverse covariance of its noise (unknown level projected out). Dips without light in the 3.4 hours before their start or after their end are left out: there a slow change cannot be told from a dip."""
    E = []
    for s in S:
        t, y, c, good = s['light']; q0 = int(np.floor((t[0] - T) / P)) - 1
        for n in range(q0, int(np.ceil((t[-1] - T) / P)) + 2):
            q = good & (np.abs(t - T - n * P) < half)
            x = t[q] - T - n * P
            if (q * c).sum() < 60 or (c[q] * (np.abs(x) < .06)).sum() < 9 or min(c[q][(x > -.25) & (x < -.11)].sum(), c[q][(x > .11) & (x < .25)].sum()) < 4: continue
            C = kernel(np.abs(t[q][:, None] - t[q]), s['p']); C[np.diag_indices(q.sum())] += np.exp(2 * s['p'][4]) / c[q]; I = np.linalg.inv(C); u = I.sum(1); E.append((t[q] - T - n * P, y[q], I - np.outer(u, u) / u.sum(), n, s))
    return E

def amplitude(E, model, dt=0., dP=0.): V = [(I @ m, y, m) for x, y, I, n, s in E for m in (model(x - dt - n * dP),)]; return sum(v @ y for v, y, m in V), sum(v @ m for v, y, m in V)

def clock(E, wide=.1):
    """Shift of the mid-time (cycle 0) and of the period against T0 and P0, with errors and covariance. Every pair of shifts is weighed by how well one dip shape then fits all dips together. The grid starts wide and is then laid over +-5 errors."""
    n = np.array([w[3] for w in E], float); mid = n.mean(); far = max(np.abs(n - mid).max(), .5); h = np.arange(-.3, .3001, .002); G = [np.array([amplitude([w], lambda v: transit(v, P0, SHAPE, .3, SIZE), s) for s in h]) for w in E]; at = np.zeros(2); half = np.array([wide, wide])
    for step in range(6):
        x, z = np.meshgrid(at[0] + half[0] * np.linspace(-1, 1, 81), at[1] + half[1] * np.linspace(-1, 1, 81), indexing='ij'); N = D = 0.          # x: shift in the middle of the dips, z: extra shift at the farthest dip
        for g, c in zip(G, (n - mid) / far): N = N + np.interp(x + c * z, h, g[:, 0]); D = D + np.interp(x + c * z, h, g[:, 1])
        w = np.where(N > 0, N * N / D / 2, 0.); w = np.exp(w - w.max()); w /= w.sum(); at = np.array([(w * x).sum(), (w * z).sum()]); half = np.minimum(5 * np.sqrt([(w * (x - at[0])**2).sum(), (w * (z - at[1])**2).sum()]), wide)
    dP = z / far; dt = x - mid * dP; m = np.array([(w * dt).sum(), (w * dP).sum()])
    return m[0], m[1], np.sqrt([(w * (dt - m[0])**2).sum(), (w * (dP - m[1])**2).sum()]), (w * (dt - m[0]) * (dP - m[1])).sum()

def single_times(E, P, T, wide=.17):
    """Mid-time of every dip on its own (all other dips are not used), and how far it lies from the common clock."""
    out = []; h = np.arange(-wide, wide + 1e-9, .002)
    for w in E:
        g = np.array([(lambda N, D: N * abs(N) / D / 2)(*amplitude([w], lambda v: transit(v, P, SHAPE, .3, SIZE), x)) for x in h]); p = np.exp(g - g.max()); p /= p.sum(); m = float(p @ h); N, D = amplitude([w], lambda v: transit(v, P, SHAPE, .3, SIZE), m); out.append(dict(sector=w[4]['sector'], cycle=int(w[3]), mid_btjd=round(T + w[3] * P + m, 3), error_minutes=round(1440 * float(np.sqrt(p @ (h - m)**2)), 1), minutes_late=round(1440 * m, 1), sigma=round(float(N / D**.5), 1)))
    return out

def strongest_elsewhere(S, P, T, m):
    """The five strongest single dips and brightenings of the same length at all moments that do not belong to the signal."""
    v = []
    for s in S:
        N, D = s['stat'][m]; k = np.where(D > 0)[0]; t = (s['first'] + k + .5) * DT; far = np.abs((t - T + P / 2) % P - P / 2) > .25; v += [(float(N[j] / D[j]**.5), round(float(x), 2), s['sector']) for j, x in zip(k[far], t[far])]
    out = {}
    for name, sign in (('dips', 1), ('brightenings', -1)):
        best = []
        for q in sorted(v, key=lambda q: -sign * q[0]):
            if all(abs(q[1] - b[1]) > .3 for b in best): best.append(q)
            if len(best) == 5: break
        out[name] = [[round(q[0], 1), q[1], q[2]] for q in best]
    return out

SHAPE = (STAR['mass'][0] * (P0 / 365.25)**2)**(1 / 3) * 215.03 / STAR['radius'][0]                     # distance of the planet in star radii, circular orbit

def main():
    names = ('light_curve.csv', 'light_curve_pixels.csv'); J = [(n, s) for n in names for s in sectors(n)]
    with Pool(int(os.environ.get('JOBS', min(8, os.cpu_count() or 4)))) as pool: F = pool.map(filtered, J, chunksize=1)
    S, X = [f for f, j in zip(F, J) if j[0] == names[0]], [f for f, j in zip(F, J) if j[0] == names[1]]; OFF = {s['sector'] for s in S}; S = S + [s for s in X if s['sector'] not in OFF]          # sectors 97 and 104 to 107: no official light curve yet, the one from the raw images takes its place
    R = dict(noise={str(s['sector']): dict(white_ppm=round(1e3 * s['noise'][4]), fast_ppm=round(1e3 * s['noise'][0]), fast_days=round(s['noise'][1], 2), slow_ppm=round(1e3 * s['noise'][2]), slow_days=round(s['noise'][3], 2), points_left_out=s['left_out']) for s in S})
    dt, dP, e, cov = clock(windows(S, P0, T0)); P, T = P0 + dP, T0 + dt; n0 = round(-cov / e[1]**2); mid = lambda n: [2457000 + T + n * P, float(np.sqrt(e[0]**2 + 2 * n * cov + n * n * e[1]**2))]
    R.update(period_d=[round(P, 5), round(float(e[1]), 5)], mid_time_bjd_tdb=[round(mid(n0)[0], 4), round(mid(n0)[1], 4)], next_dips=[[n] + [round(v, 4) for v in mid(n)] for n in range(int((4400 - T) / P), int((5150 - T) / P))]); print('clock', R['period_d'], R['mid_time_bjd_tdb'], flush=True)
    for key, A in (('official_light', S), ('pixel_light', X)):                                             # flat dips at the fitted times
        v, m = max((sn(crossings(A, P, T, m)), m) for m in LENGTHS); r = crossings(A, P, T, m); er = 1e3 / r[:, 3]**.5; d = 1e3 * r[:, 2] / r[:, 3]; o = r[:, 0] % 2 == 1; ph = np.arange(.25, P - .25, 1 / 24); y = np.array([sn(crossings(A, P, T + a, m)) for a in ph]); D = mean(r); sh = {}
        for f in (2, 3, 4, 5): c = crossings(A, P / f, T, m); c = c[c[:, 0] % f != 0]; sh['1/%d' % f] = [round(P / f, 3), len(c)] + (mean(c) or [None, None])
        R[key] = dict(sigma=round(v, 2), length_h=round(m / 6, 1), dips=len(r), depth_ppm=D, sigma_of_each=[round(float(a), 1) for a in d / er], chi2_of_single_depths=[round(float((((d - D[0]) / er)**2).sum()), 1), len(r) - 1], sigma_without_strongest=round(sn(np.delete(r, np.argmax(d / er), 0)), 2), odd_ppm=mean(r[o]), even_ppm=mean(r[~o]), half_orbit_later=[len(crossings(A, P, T + P / 2, m)), mean(crossings(A, P, T + P / 2, m))],
                      extra_dips_if_the_period_were_shorter=sh, other_phases=dict(scatter=round(float(y.std()), 2), deepest_dip_sigma=round(float(y.max()), 2), highest_bump_sigma=round(float(-y.min()), 2)), strongest_single_events_elsewhere=strongest_elsewhere(A, P, T, m))
        print(key, R[key], flush=True)
        if A is S: rows = [[int(a[1]), int(a[0]), '%.3f' % (2457000 + T + a[0] * P), round(b), round(c), 'official' if a[1] in OFF else 'raw images'] for a, b, c in zip(r, d, er)]; seen = {int(a[0]) for a in r}
        else: rows += [[int(a[1]), int(a[0]), '%.3f' % (2457000 + T + a[0] * P), round(b), round(c), 'raw images'] for a, b, c in zip(r, d, er) if a[1] in OFF]
    csv.writer(open(os.path.join(HERE, 'transits.csv'), 'w', newline='')).writerows([['sector', 'cycle', 'mid_time_bjd_tdb', 'depth_ppm', 'error_ppm', 'light']] + rows)
    R['single_dips'] = single_times(windows(S, P, T), P, T); [print(v, flush=True) for v in R['single_dips']]
    # the oldest dip against the clock of all later ones
    E = windows(S, P0, T0); old = min(E, key=lambda w: w[3]); q = clock([w for w in E if w is not old]); W = windows([old[4]], P0 + q[1], T0 + q[0]); n, h = old[3], np.arange(-150, 151, 5) / 1440; W = [w for w in W if w[3] == n]; g = [(lambda N, D: (round(float(N / D**.5), 2), round(1e3 * N / D), round(1e3 / D**.5)))(*amplitude(W, lambda v: transit(v, P0, SHAPE, .3, SIZE), x)) for x in h]; k = int(np.argmax([v[0] for v in g]))
    R['oldest_dip_predicted_by_the_others'] = dict(sector=old[4]['sector'], cycle=int(n), years_before_the_next=round(float((min(w[3] for w in E if w is not old) - n) * P0 / 365.25), 2), predicted_btjd=round(float(T0 + q[0] + n * (P0 + q[1])), 3), error_minutes=round(1440 * float(np.sqrt(q[2][0]**2 + 2 * n * q[3] + (n * q[2][1])**2))), at_predicted_time_sigma_depth_error=list(g[30]), best_sigma_depth_error=list(g[k]), best_minutes_late=round(1440 * float(h[k]))); print('oldest dip', R['oldest_dip_predicted_by_the_others'], flush=True)
    # do the early dips predict the late ones? (only asked if there are at least three early ones)
    a, b = [s for s in S if s['sector'] <= EARLY], [s for s in S if s['sector'] > EARLY]
    if len(windows(a, P0, T0)) > 2:
        q = clock(windows(a, P0, T0)); L = windows(b, P0 + q[1], T0 + q[0]); z = lambda W, h=0.: (lambda N, D: [round(N / D**.5, 2), round(1e3 * N / D), round(1e3 / D**.5)])(*amplitude(W, lambda v: transit(v, P0, SHAPE, .3, SIZE), h)); h = np.arange(-180, 181, 5) / 1440
        R['prediction'] = dict(early_dips=len(windows(a, P0, T0)), period_d=[round(P0 + q[1], 4), round(float(q[2][1]), 4)], late_dips=len(L), error_minutes=[round(1440 * float(np.sqrt(q[2][0]**2 + 2 * w[3] * q[3] + (w[3] * q[2][1])**2))) for w in L], sigma_at_predicted_times=z(L) if L else None, best_sigma_and_minutes_late=list(max((z(L, k)[0], round(k * 1440)) for k in h)) if L else None); print('prediction', R['prediction'], flush=True)
    # size and path of the planet, with the star's known density; then the same with a free length
    E = windows(S, P, T); rs, ers = STAR['radius']; ms, ems = STAR['mass']; a = (ms * (P / 365.25)**2)**(1 / 3); aR = a * 215.03 / rs; bs, fs = np.linspace(0, .98, 34), np.linspace(-2, 2, 9); er = np.hypot(3 * ers / rs, ems / ms); L, A, D = np.zeros((3, len(bs), len(fs)))
    for i, b in enumerate(bs):
        for j, f in enumerate(fs): N, D[i, j] = amplitude(E, lambda x: transit(x, P, aR * max(1 + f * er, .2)**(1 / 3), b, SIZE)); L[i, j] = N * abs(N) / D[i, j] / 2; A[i, j] = N / D[i, j]
    w = np.exp(L - L.max()) * np.exp(-fs**2 / 2) / np.sqrt(D); w /= w.sum(); pb = np.cumsum(w.sum(1)); q = [float(np.interp(v, pb, bs)) for v in (.5, .16, .84)]; dep = float((w * A).sum()); ed = float(np.sqrt((w * (A**2 + 1 / D)).sum() - dep**2)); k = (dep / 1e3)**.5; rp = k * rs * 109.08; hours = lambda b, x=aR: P * 24 / np.pi * float(np.arcsin(np.sqrt((1 + k)**2 - b * b) / x)); g = np.exp(np.linspace(np.log(.4), np.log(2.5), 60)); G = []
    for x in g: N, d_ = amplitude(E, lambda v: transit(v, P, aR / x, .3, SIZE)); G.append(N * abs(N) / d_ / 2)
    G = np.array(G); u = np.exp(G - G.max()); u /= u.sum(); mg = float(u @ g); sg = float(np.sqrt(u @ (g - mg)**2)); best = np.unravel_index(L.argmax(), L.shape)
    R['planet'] = dict(sigma=round(float((2 * L.max())**.5), 2), radius_ratio=[round(k, 4), round(k * ed / dep / 2, 4)], radius_earth=[round(rp, 2), round(rp * float(np.hypot(ed / dep / 2, ers / rs)), 2)], impact=[round(v, 2) for v in q], length_h=[round(hours(q[0]), 2), round(hours(q[2]), 2), round(hours(q[1]), 2)], length_h_if_free=[round(mg * hours(.3), 2), round(sg * hours(.3), 2)], length_h_expected_central=round(hours(0), 2), distance_au=round(a, 4), distance_star_radii=round(aR, 1), light_earth=[round(STAR['light'][0] / a**2, 2), round(STAR['light'][1] / a**2, 2)], temperature_K=round(278.3 * (STAR['light'][0] / a**2)**.25)); print('planet', R['planet'], flush=True)
    model = lambda x: transit(x, P, aR * max(1 + fs[best[1]] * er, .2)**(1 / 3), bs[best[0]], SIZE) * A[best]; edge = np.arange(-10, 10.01, .5); num, den = np.zeros(len(edge) - 1), np.zeros(len(edge) - 1)
    for x, y, I, n, s in E:                                                                                 # folded light: the star's own changes are predicted from the light outside the dip
        t, yy, c, good = s['light']; q = good & (np.abs(t - T - n * P) < .9); o = np.abs(x) > .62 * hours(0) / 24; K = kernel(np.abs(x[:, None] - x), s['p']); W = np.diag(np.exp(2 * s['p'][4]) / c[q]); J = np.linalg.inv(K[np.ix_(o, o)] + W[np.ix_(o, o)]); u = J.sum(1); level = u @ y[o] / u.sum(); r = y - level - K[:, o] @ (J @ (y[o] - level)); C = K - K[:, o] @ J @ K[o] + W
        for j in range(len(edge) - 1):
            a = (x * 24 >= edge[j]) & (x * 24 < edge[j + 1])
            if a.sum(): v = C[np.ix_(a, a)].mean(); num[j] += r[a].mean() / v; den[j] += 1 / v
    xs = np.unique(np.round(np.concatenate([np.arange(-10, 10.01, 1), np.arange(-2.6, 2.601, .1)]), 2)); rows = [['series', 'hours_from_mid_transit', 'relative_flux', 'error']] + [['TESS', '%.3f' % ((a + b) / 2), '%.6f' % (1 + n / d / 1e3), '%.6f' % (d**-.5 / 1e3)] for a, b, n, d in zip(edge, edge[1:], num, den) if d > 0] + [['model', '%.2f' % a, '%.6f' % (1 + b / 1e3), ''] for a, b in zip(xs, model(xs / 24))]
    csv.writer(open(os.path.join(HERE, 'folded_light_curve.csv'), 'w', newline='')).writerows(rows); json.dump(R, open(os.path.join(HERE, 'results.json'), 'w'), indent=1, default=float)

if __name__ == '__main__': main()
