#!/usr/bin/env python3
"""TIC 394350365: rebuilds the numbers of the page from light_curve.csv (official TESS light) and light_curve_pixels.csv (measured from the raw pixels).

The two stars spin fast and flare. Their own changes are described by a Gaussian process, fitted to every sector separately: two smooth terms (Matern 3/2 and 5/2)
plus white noise. A dip of given length then has one best detection strength, S/N = N / sqrt(D), with N = -d'C^-1 y and D = d'C^-1 d (d = shape of the dip, C = covariance,
y = light). Nothing is smoothed away beforehand and the predicted dips are NOT treated differently from any other moment.
Flares (points more than 3.8 sigma too bright, and up to two points after them) and lone points 6.5 sigma too faint are left out.
usage: python3 analyze.py   (about 10 minutes; writes results.json, transits.csv, folded_light_curve.csv; needs numpy and scipy)"""
import csv, json, os
from multiprocessing import Pool
import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__)); DT = 1 / 144.; LENGTHS = (6, 8, 11, 15)                 # lengths of a dip in steps of 10 minutes
SECTORS = {11: (1590, 1624.4), 12: (1624.4, 1653.4), 13: (1653.4, 1690), 38: (2330, 2361.2), 39: (2361.2, 2395), 65: (3060, 3096.6), 66: (3096.6, 3130), 93: (3825, 3860)}
SEASON = {11: 0, 12: 0, 13: 0, 38: 1, 39: 1, 65: 2, 66: 2, 93: 3}; P0, T0 = 14.3188, 2493.972              # start values; the search itself is in blind_search.py
# star: radius, error, mass, error (Sun = 1), light (Sun = 1), share of the light that TESS sees from the pair (TIC magnitudes 10.181 and 12.237)
STARS = dict(A=(.437, .020, .43, .03, .0266, .869), B=(.243, .020, .21, .02, .0054, .131))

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

def read(name, sector):
    A = np.genfromtxt(os.path.join(HERE, name), delimiter=',', names=True); a, b = SECTORS[sector]; A = A[(A['btjd'] > a) & (A['btjd'] < b) & (A['covered'] > 3)]; i = np.floor(A['btjd'] * 144).astype(int); part = np.split(np.arange(len(i)), np.where(np.diff(i) > 72)[0] + 1)
    part = [x[(i[x] >= i[x[0]] + 30) & (i[x] <= i[x[-1]] - 12)] for x in part if i[x[-1]] - i[x[0]] > 200]                 # the first 5 and the last 2 hours of every stretch are left out
    return i, A['flux_ppm'] / 1e3, A['covered'] / 10, [x for x in part if len(x) > 150]

def filtered(job):
    """Fits the noise of one sector and returns N and D for every moment and every length."""
    name, sector = job; i, y, c, part = read(name, sector); good = np.zeros(len(i), bool); good[np.concatenate(part)] = True; p = None
    for turn in range(4):
        few = [x[good[x]][::3 if turn < 2 else 2] for x in part]; few = [(i[k] * DT, y[k], c[k]) for k in few]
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

mean = lambda r: [round(1e3 * r[:, 2].sum() / r[:, 3].sum()), round(1e3 / r[:, 3].sum()**.5)]; sn = lambda r: float(r[:, 2].sum() / r[:, 3].sum()**.5) if len(r) else 0.

def transit(x, P, aR, b, k, u=(.25, .30)):
    """Light lost by a small planet in front of a limb-darkened star (as a multiple of the undarkened loss k^2), averaged over 10 minutes; circular orbit."""
    out = 0
    for o in (np.arange(5) - 2) / 5 * DT:
        w = 2 * np.pi * (x + o) / P; d = np.where(np.cos(w) > 0, np.sqrt((aR * np.sin(w))**2 + (b * np.cos(w))**2), 9.); mu = np.sqrt(np.clip(1 - np.clip(d, 0, 1)**2, 0, 1)); flat = 1 - u[0] / 3 - u[1] / 6; I = np.where(d < 1, 1 - u[0] * (1 - mu) - u[1] * (1 - mu)**2, 1 - u[0] - u[1]) / flat
        q = np.sqrt(np.clip((k + 1 - d) * (d + k - 1) * (d - k + 1) * (d + k + 1), 0, None)) / 2; edge = (k * k * np.arccos(np.clip((d * d + k * k - 1) / (2 * d * k + 1e-12), -1, 1)) + np.arccos(np.clip((d * d + 1 - k * k) / (2 * d + 1e-12), -1, 1)) - q) / (np.pi * k * k); out = out + np.where(d <= 1 - k, 1., np.where(d < 1 + k, edge, 0.)) * I / 5
    return -out

def windows(S, P, T, half=.9):
    """Light around every predicted dip with the inverse covariance of its noise (unknown level projected out)."""
    E = []
    for s in S:
        t, y, c, good = s['light']
        for n in range(-70, 110):
            q = good & (np.abs(t - T - n * P) < half)
            if q.sum() < 60 or (np.abs(t[q] - T - n * P) < .03).sum() < 5: continue
            C = kernel(np.abs(t[q][:, None] - t[q]), s['p']); C[np.diag_indices(q.sum())] += np.exp(2 * s['p'][4]) / c[q]; I = np.linalg.inv(C); u = I.sum(1); E.append((t[q] - T - n * P, y[q], I - np.outer(u, u) / u.sum(), n, s))
    return E

def amplitude(E, model, P, dt=0., dP=0.): V = [(I @ m, y, m) for x, y, I, n, s in E for m in (model(x - dt - n * dP),)]; return sum(v @ y for v, y, m in V), sum(v @ m for v, y, m in V)

def clock(E):
    """Shift of the mid-time (cycle 0) and of the period against T0 and P0 (coarse grid, then a fine one), with errors and covariance."""
    dt = dP = 0.
    for wide, fine in (((.03, 8e-4), (.003, 5e-5)), ((.02, 4e-4), (.001, 1.6e-5))):
        k = np.array([(x, y) for x in np.arange(dt - wide[0], dt + wide[0] + 1e-9, fine[0]) for y in np.arange(dP - wide[1], dP + wide[1] + 1e-9, fine[1])]); w = []
        for x, y in k: N, D = amplitude(E, lambda z: transit(z, P0, 60, .3, .06), P0, x, y); w.append(N * N / D / 2 if N > 0 else 0)
        w = np.exp(np.array(w) - max(w)); w /= w.sum(); dt, dP = w @ k
    return dt, dP, np.sqrt(w @ (k - [dt, dP])**2), w @ ((k[:, 0] - dt) * (k[:, 1] - dP))

def random_moments(late, dt, dP, limit, m=11):
    """The four late dips moved to all other moments, the pair of 2023 and the pair of 2025 each by its own amount: how often is chance as strong as the dip at the predicted times?"""
    k = round(P0 / DT); pairs = []
    for year in (2, 3):
        A = [s for s in late if SEASON[s['sector']] == year]; a = min(s['first'] for s in A); N, D = np.zeros((2, max(s['first'] + s['size'] for s in A) - a))
        for s in A: x = s['first'] - a; N[x:x + s['size']], D[x:x + s['size']] = s['stat'][m]
        P = P0 + dP; off = np.abs(((np.arange(len(N) - k) + a + .5) * DT - T0 - dt + P / 2) % P - P / 2); q = (D[:-k] > 0) & (D[k:] > 0) & (off > .1); pairs.append((N[:-k][q] + N[k:][q], D[:-k][q] + D[k:][q]))
    (n1, d1), (n2, d2) = pairs; z = (n1[:, None] + n2) / np.sqrt(d1[:, None] + d2); return dict(combinations=int(z.size), share_as_strong_as_predicted=float('%.2g' % (z >= limit).mean()), scatter=round(float(z.std()), 2), largest_sigma=round(float(z.max()), 2))

def prediction(S):
    """Do the dips of 2023 and 2025 come when the data up to 2021 say? The clock is fitted to sectors 11 to 39 only, or taken from the report of NASA's pipeline of 2021 (sectors 1 to 39)."""
    early, late = [s for s in S if s['sector'] < 50], [s for s in S if s['sector'] > 50]; dt, dP, e, cov = clock(windows(early, P0, T0)); L = windows(late, P0, T0); out = dict(dips_used=len(windows(early, P0, T0)), dips_tested=len(L))
    for name, x, y in (('own_clock', dt, dP), ('nasa_clock', 1606.2117 + 62 * 14.318885 - T0, 14.318885 - P0)):
        z = lambda q, h=0.: (lambda N, D: [round(N / D**.5, 2), round(1e3 * N / D), round(1e3 / D**.5)])(*amplitude(q, lambda v: transit(v, P0, 60, .3, .06), P0, x + h, y)); shift = np.arange(-60, 61, 5) / 1440; best = max((z(L, h)[0], round(h * 1440)) for h in shift)
        out[name] = dict(period_d=round(P0 + y, 5), sigma_depth_error=z(L), sigma_of_each=[z([q])[0] for q in L], best_sigma_and_minutes=list(best))
    out['own_clock']['error_minutes'] = [round(1440 * float(np.sqrt(e[0]**2 + 2 * q[3] * cov + (q[3] * e[1])**2))) for q in L]; other = np.arange(.15, P0 - .15, 1 / 24); v = np.array([(lambda q: amplitude(q, lambda u: transit(u, P0, 60, .3, .06), P0, dt, dP) if len(q) >= 3 else (0., 1.))(windows(late, P0, T0 + h)) for h in other]); v = v[v[:, 0] != 0]; v = v[:, 0] / v[:, 1]**.5; out['other_phases'] = dict(tested=len(v), scatter=round(float(v.std()), 2), largest_sigma=round(float(v.max()), 2)); out['random_moments'] = random_moments(late, dt, dP, out['own_clock']['sigma_depth_error'][0]); return out

def main():
    with Pool(int(os.environ.get('JOBS', min(8, os.cpu_count() or 4)))) as pool: F = pool.map(filtered, [(n, s) for n in ('light_curve.csv', 'light_curve_pixels.csv') for s in SECTORS], chunksize=1)
    S, X = F[:len(SECTORS)], F[len(SECTORS):]; R = dict(noise={str(s['sector']): dict(white_ppm=round(1e3 * s['noise'][4]), fast_ppm=round(1e3 * s['noise'][0]), fast_days=round(s['noise'][1], 2), slow_ppm=round(1e3 * s['noise'][2]), slow_days=round(s['noise'][3], 2), points_left_out=s['left_out']) for s in S})
    for key, A in (('official_light', S), ('pixel_light', X)):                                             # flat dips
        v, P, T, m = max((sn(crossings(A, P, T, m)), P, T, m) for m in LENGTHS for P in np.arange(P0 - .004, P0 + .0041, .0002) for T in T0 + np.arange(-.08, .0801, DT / 2)); r = crossings(A, P, T, m); e = 1e3 / r[:, 3]**.5; d = 1e3 * r[:, 2] / r[:, 3]; o = r[:, 0] % 2 == 1; ph = np.arange(.15, P - .15, 1 / 48); y = np.array([sn(crossings(A, P, T + a, m)) for a in ph]); D = mean(r)
        R[key] = dict(sigma=round(v, 2), period_d=round(P, 4), mid_btjd=round(T, 3), length_h=round(m / 6, 1), dips=len(r), depth_ppm=D, chi2_of_single_depths=[round(float((((d - D[0]) / e)**2).sum()), 1), len(r) - 1], sigma_without_strongest=round(sn(np.delete(r, np.argmax(d / e), 0)), 2), odd_ppm=mean(r[o]), even_ppm=mean(r[~o]),
                      seasons_ppm=[mean(r[[SEASON[int(s)] == k for s in r[:, 1]]]) for k in range(4)], half_orbit_later_sigma=round(sn(crossings(A, P, T + P / 2, m)), 2), other_phases=dict(scatter=round(float(y.std()), 2), deepest_dip_sigma=round(float(y.max()), 2), highest_bump_sigma=round(float(-y.min()), 2)))
        print(key, R[key], flush=True)
        if A is S: csv.writer(open(os.path.join(HERE, 'transits.csv'), 'w', newline='')).writerows([['sector', 'cycle', 'mid_time_bjd_tdb', 'depth_ppm', 'error_ppm']] + [[int(a[1]), int(a[0]), '%.3f' % (2457000 + T + a[0] * P), round(b), round(c)] for a, b, c in zip(r, d, e)])
    # the clock, with the real shape of a transit; then both stars
    dt, dP, e, cov = clock(windows(S, P0, T0)); P = P0 + dP; n0 = round(-cov / e[1]**2); mid = lambda n: [2457000 + T0 + dt + n * P, float(np.sqrt(e[0]**2 + 2 * n * cov + n * n * e[1]**2))]
    R.update(period_d=[round(P, 5), round(float(e[1]), 5)], mid_time_bjd_tdb=[round(mid(n0)[0], 4), round(mid(n0)[1], 4)], next_dips=[[n] + [round(v, 4) for v in mid(n)] for n in range(134, 162)]); print('clock', R['period_d'], R['mid_time_bjd_tdb'], flush=True); E = windows(S, P, T0 + dt); fit = {}
    for star, (rs, ers, ms, ems, light, share) in STARS.items():
        a = (ms * (P / 365.25)**2)**(1 / 3); aR = a * 215.03 / rs; bs, fs = np.linspace(0, .99, 34), np.linspace(-2, 2, 9); er = np.hypot(3 * ers / rs, ems / ms); L, A, D = np.zeros((3, len(bs), len(fs))); size = .0267 if star == 'A' else .064
        for i, b in enumerate(bs):
            for j, f in enumerate(fs): N, D[i, j] = amplitude(E, lambda x: transit(x, P, aR * max(1 + f * er, .2)**(1 / 3), b, size), P); L[i, j] = N * abs(N) / D[i, j] / 2; A[i, j] = N / D[i, j]
        w = np.exp(L - L.max()) * np.exp(-fs**2 / 2) / np.sqrt(D); ev = float(np.log((w / np.exp(-fs**2 / 2).sum()).sum() / len(bs)) + L.max()); w /= w.sum(); pb = np.cumsum(w.sum(1)); q = [float(np.interp(v, pb, bs)) for v in (.5, .16, .84)]; dep = float((w * A).sum()); edep = float(np.sqrt((w * (A**2 + 1 / D)).sum() - dep**2)); loss = STARS['A'][5] / share * dep / 1e3; kk = loss**.5; rp = kk * rs * 109.08; hours = [P * 24 / np.pi * float(np.arcsin(np.sqrt((1 + kk)**2 - b * b) / aR)) for b in q]
        fit[star] = dict(sigma=round(float((2 * L.max())**.5), 2), impact=[round(v, 2) for v in q], length_h=[round(hours[0], 2), round(hours[2], 2), round(hours[1], 2)], loss_of_this_star_ppm=[round(1e6 * loss), round(1e6 * loss * edep / dep)], radius_earth=[round(rp, 2), round(rp * float(np.hypot(edep / dep / 2, ers / rs)), 2)], distance_au=round(a, 4), light_earth=round(light / a**2, 2), log_evidence=round(ev, 2)); print('star', star, fit[star], flush=True)
        if star == 'B': best = np.unravel_index(L.argmax(), L.shape); model = lambda x: transit(x, P, aR * max(1 + fs[best[1]] * er, .2)**(1 / 3), bs[best[0]], size) * A[best]
    R['prediction'] = prediction(S); print('prediction', R['prediction'], flush=True)
    R.update(stars=fit, shape_prefers_B_over_A=round(float(np.exp(fit['B']['log_evidence'] - fit['A']['log_evidence'])), 1)); print('shape: B against A %.1f : 1' % R['shape_prefers_B_over_A']); edge = np.arange(-6, 6.01, 1 / 3); num, den = np.zeros(len(edge) - 1), np.zeros(len(edge) - 1)
    for x, y, I, n, s in E:                                                                                 # folded light: the star's own changes are predicted from the light outside the dip
        t, yy, c, good = s['light']; q = good & (np.abs(t - T0 - dt - n * P) < .9); o = np.abs(x) > 1.5 / 24; K = kernel(np.abs(x[:, None] - x), s['p']); W = np.diag(np.exp(2 * s['p'][4]) / c[q]); J = np.linalg.inv(K[np.ix_(o, o)] + W[np.ix_(o, o)]); u = J.sum(1); level = u @ y[o] / u.sum(); r = y - level - K[:, o] @ (J @ (y[o] - level)); C = K - K[:, o] @ J @ K[o] + W
        for j in range(len(edge) - 1):
            a = (x * 24 >= edge[j]) & (x * 24 < edge[j + 1])
            if a.sum(): v = C[np.ix_(a, a)].mean(); num[j] += r[a].mean() / v; den[j] += 1 / v
    xs = np.unique(np.round(np.concatenate([np.arange(-6, 6.01, .5), np.arange(-1.3, 1.301, .05)]), 2)); rows = [['series', 'hours_from_mid_transit', 'relative_flux', 'error']] + [['TESS', '%.3f' % ((a + b) / 2), '%.6f' % (1 + n / d / 1e3), '%.6f' % (d**-.5 / 1e3)] for a, b, n, d in zip(edge, edge[1:], num, den) if d > 0] + [['model', '%.2f' % a, '%.6f' % (1 + b / 1e3), ''] for a, b in zip(xs, model(xs / 24))]
    csv.writer(open(os.path.join(HERE, 'folded_light_curve.csv'), 'w', newline='')).writerows(rows); json.dump(R, open(os.path.join(HERE, 'results.json'), 'w'), indent=1, default=float)

if __name__ == '__main__': main()
