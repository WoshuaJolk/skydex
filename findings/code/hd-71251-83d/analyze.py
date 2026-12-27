"""HD 71251: recomputes every number of the page from three files.

spectra.csv         CORALIE speeds and line shapes from the headers of the public spectra (make_speeds.py)
gaia_positions.csv  Gaia DR4 positions along the scan, one row per visit
tess_sector88.csv   TESS light in half-hour medians (make_light_curve.py)
Usage: python3 analyze.py      needs numpy and scipy, takes about two minutes
"""
import csv, json, os
import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(71251); out = {}
MASS, RADIUS, TEMPERATURE, PARALLAX = (0.89, 0.06), 0.83, 5189., 22.256        # Sun = 1; K; milliarcsec (Gaia DR4)
CHANGES = 2454272., 2456975.                                                    # rebuilds of the instrument, June 2007 and November 2014
MIDDLE = 2457500.
table = lambda name: list(csv.DictReader(open(os.path.join(HERE, name))))

# 1. Spectra to nights
S = table('spectra.csv'); col = lambda k: np.array([float(r[k]) for r in S]); bjd, v, e = col('bjd_tdb'), col('speed_ms'), col('error_ms')
other = np.abs(v - np.median(v)) > 1000; noisy = ~other & (e > 20); ok = ~other & ~noisy
state = np.searchsorted(CHANGES, bjd); night = np.floor(bjd); rows = []
for k in np.unique(night[ok]):
    j = ok & (night == k); w = 1 / (e[j]**2 + 9); rows.append([np.average(x[j], weights=w) for x in (bjd, v, col('line_width_ms'), col('line_contrast'), col('bisector_ms'))] + [w.sum()**-.5, state[j][0]])
R = np.array(rows); t, y, err, q = R[:, 0], R[:, 1], R[:, 5], R[:, 6].astype(int); N = len(t); O = (q[:, None] == np.arange(3)) * 1.
out['spectra'] = dict(all=len(S), of_another_star=int(other.sum()), too_noisy=int(noisy.sum()), nights=N, nights_per_state=np.bincount(q).tolist(), first=round(float(t[0]), 2), last=round(float(t[-1]), 2), median_error_ms=round(float(np.median(err)), 1))

# 2. Blind search of all periods, with a free zero point for each state of the instrument
F = np.arange(1 / 9000, 1 / 1.5, 1 / (6 * np.ptp(t)))
def search(Z, w, extra=(), F=F):
    """share of the scatter that a sine of each frequency explains; Z = one or more series of speeds"""
    s = np.sqrt(w); base = np.linalg.qr(np.column_stack([O] + [g(2 * np.pi * t / P) for P in extra for g in (np.cos, np.sin)]) * s[:, None])[0]; Z = np.atleast_2d(Z) * s; Z = Z - (Z @ base) @ base.T; total = (Z**2).sum(1); P = []
    for f in np.array_split(F, 60):
        a = 2 * np.pi * np.outer(f, t); C, D = (x * s - (x * s @ base) @ base.T for x in (np.cos(a), np.sin(a))); cc, dd, cd = (C * C).sum(1), (D * D).sum(1), (C * D).sum(1); u, z = Z @ C.T, Z @ D.T; P.append((u**2 * dd + z**2 * cc - 2 * u * z * cd) / np.maximum(cc * dd - cd**2, 1e-9))
    return np.hstack(P) / total[:, None]
def tops(p, n=3):
    p, r = p.copy(), []
    for _ in range(n): i = p.argmax(); r.append([round(1 / F[i], 2), round(float(p[i]), 3)]); p[np.abs(F - F[i]) < 2 / np.ptp(t)] = 0
    return r
def shuffled(w, extra=(), n=1000):
    """strongest signal of each of n series in which the speeds are shuffled in time within each state of the instrument"""
    s = np.sqrt(w); M = np.column_stack([O] + [g(2 * np.pi * t / P) for P in extra for g in (np.cos, np.sin)]) * s[:, None]; z = y * s; fit = M @ np.linalg.lstsq(M, z, rcond=None)[0]; r = z - fit; Z = np.array([r] * n)
    for k in range(3):
        j = np.where(q == k)[0]; Z[:, j] = rng.permuted(Z[:, j], axis=1)
    return search((fit + Z) / s, w, extra).max(1)
w0 = 1 / (err**2 + 20**2); p1 = search(y, w0)[0]; c1 = shuffled(w0); first = tops(p1)[0][0]
w1 = 1 / (err**2 + 14**2); p2 = search(y, w1, (83.18,))[0]; c2 = shuffled(w1, (83.18,)); second = tops(p2)[0][0]
w2 = 1 / (err**2 + 9**2); p3 = search(y, w2, (83.18, second))[0]; c3 = shuffled(w2, (83.18, second)); p1b = search(y, w2, (second,))[0]
near = lambda p, P: round(float(p[np.abs(F - 1 / P) < 1.5 / np.ptp(t)].max()), 3)
out['blind_search'] = dict(strongest=tops(p1), shuffled_median_and_largest=[round(float(np.median(c1)), 3), round(float(c1.max()), 3)], second=tops(p2, 2), second_shuffled_largest=round(float(c2.max()), 3), second_shuffled_as_strong=int((c2 >= p2.max()).sum()),
    third=tops(p3), third_shuffled_largest=round(float(c3.max()), 3), third_shuffled_as_strong=int((c3 >= p3.max()).sum()), after_removing_the_long_signal=dict(real=near(p1b, 83.18), year_alias_67_75=near(p1b, 67.75), year_alias_107_71=near(p1b, 107.71), month_alias_21_79=near(p1b, 21.793), month_alias_45_78=near(p1b, 45.784)))

# 3. Orbits. x = ln P, K, e sin w, e cos w, mean longitude at MIDDLE [turns], (ln P2, K2, phase2) or trend, ln noise of the three states
def orbit(x):
    P, K, a, b, L = np.exp(x[..., 0]), *(x[..., k] for k in (1, 2, 3, 4)); P, K, a, b, L = (z[..., None] for z in (P, K, a, b, L)); ec, w = np.hypot(a, b), np.arctan2(a, b); M = 2 * np.pi * ((t - MIDDLE) / P + L) - w; E = M + ec * np.sin(M)
    for _ in range(12): E = E - (E - ec * np.sin(E) - M) / (1 - ec * np.cos(E))
    nu = 2 * np.arctan2(np.sqrt(1 + ec) * np.sin(E / 2), np.sqrt(1 - ec) * np.cos(E / 2)); return K * (np.cos(nu + w) + b)
def model(x, kind):
    m = 0 if kind == 'none' else orbit(x)
    if kind == 'two': m = m + x[..., 6, None] * np.cos(2 * np.pi * ((t - MIDDLE) / np.exp(x[..., 5, None]) + x[..., 7, None]))
    if kind == 'trend': m = m + x[..., 5, None] * (t - MIDDLE) / 1000
    return m
def like(x, kind, series=None):
    x = np.asarray(x, float); W = 1 / (err**2 + np.exp(2 * x[..., -3:])[..., q]); r = (y if series is None else series) - model(x, kind); A = W @ O; mu = (W * r) @ O / A; r = r - mu[..., q]; L = -.5 * (r**2 * W - np.log(W)).sum(-1); bad = (np.abs(x[..., -3:] - np.log(8)) > 2.5).any(-1)
    if kind != 'none': bad = bad | (np.hypot(x[..., 2], x[..., 3]) > .9) | (x[..., 1] < 0) | (np.abs(x[..., 0] - np.log(83.2)) > .2)
    if kind == 'two': bad = bad | (x[..., 6] < 0) | (x[..., 5] < np.log(1500)) | (x[..., 5] > np.log(20000))
    return np.where(bad, -1e9, L)
def best(kind):
    noise = [np.log(9)] * 3; starts = [noise] if kind == 'none' else [[np.log(83.18), 28, .01, .01, L] + noise for L in np.arange(6) / 6] if kind == 'one' else [[np.log(83.18), 28, .01, .01, L, 1.] + noise for L in np.arange(6) / 6] if kind == 'trend' else [[np.log(83.18), 28, .01, .01, L, np.log(second), 18, M] + noise for L in np.arange(6) / 6 for M in np.arange(4) / 4]
    fits = [minimize(lambda x: -like(x, kind), s, method='Nelder-Mead', options=dict(maxiter=4000, maxfev=4000)) for s in starts]; f = min(fits, key=lambda z: z.fun)
    for _ in range(4): f = minimize(lambda x: -like(x, kind), f.x, method='Nelder-Mead', options=dict(maxiter=9000, maxfev=9000, xatol=1e-7, fatol=1e-6))
    return f.x, 2 * f.fun + (len(f.x) + 3) * np.log(N)
B = {k: best(k) for k in ('none', 'one', 'trend', 'two')}; out['bic'] = {k: round(float(B[k][1]), 1) for k in B}
def chains(x0, kind, walkers=60, steps=12000):
    """Markov chains (differential evolution) for the uncertainties"""
    X = x0 + 1e-3 * rng.normal(size=(walkers, len(x0))) * np.maximum(np.abs(x0), .1); L = like(X, kind); keep = []
    for s in range(steps):
        a, b = (rng.integers(1, walkers, walkers) + np.arange(walkers)) % walkers, (rng.integers(1, walkers, walkers) + np.arange(walkers)) % walkers; g = 1. if s % 10 == 0 else 2.38 / np.sqrt(2 * len(x0)); Y = X + g * (X[a] - X[b]) + 1e-5 * rng.normal(size=X.shape); l = like(Y, kind); u = np.log(rng.random(walkers)) < l - L; X = np.where(u[:, None], Y, X); L = np.where(u, l, L)
        if s >= steps // 3 and s % 10 == 0: keep.append(X.copy())
    return np.concatenate(keep)
x = B['two'][0]; C = chains(x, 'two'); pm = lambda z, d=2: [round(float(np.median(z)), d), round(float(np.std(z)), d)]
Pd, K, ec, om = np.exp(C[:, 0]), C[:, 1], np.hypot(C[:, 2], C[:, 3]), np.arctan2(C[:, 2], C[:, 3]); P2, K2 = np.exp(C[:, 5]), C[:, 6]; Ms = rng.normal(*MASS, len(C))
G, SUN, JUP, AU = 6.6743e-11, 1.98841e30, 1.89813e27, 1.495978707e11
def least_mass(P, K, e=0):
    m = K * np.sqrt(1 - e**2) * (P * 86400 / (2 * np.pi * G))**(1 / 3) * (Ms * SUN)**(2 / 3); return m / JUP
axis = lambda P: (G * Ms * SUN * (P * 86400)**2 / (4 * np.pi**2))**(1 / 3) / AU
nu = np.pi / 2 - om; E = 2 * np.arctan2(np.sqrt(1 - ec) * np.sin(nu / 2), np.sqrt(1 + ec) * np.cos(nu / 2)); front = MIDDLE + Pd * (((E - ec * np.sin(E) + om) / (2 * np.pi) - C[:, 4]) % 1)         # planet in front of the star
front = front + Pd * np.round((np.median(front) - front) / np.median(Pd)); turns = lambda jd: np.round((jd - np.median(front)) / np.median(Pd))
light = RADIUS**2 * (TEMPERATURE / 5772)**4
out['inner_planet'] = dict(period_d=pm(Pd, 3), half_size_ms=pm(K, 1), eccentricity=pm(ec), eccentricity_below_95=round(float(np.percentile(ec, 95)), 2), least_mass_jupiter=pm(least_mass(Pd, K, ec)), distance_au=pm(axis(Pd), 3), light_earth=round(float(light / np.median(axis(Pd))**2), 2), in_front_of_star_bjd=pm(front, 2))
out['long_signal'] = dict(period_d=[int(round(v)) for v in np.percentile(P2, (50, 16, 84))], half_size_ms=pm(K2, 1), least_mass_jupiter=pm(least_mass(P2, K2)), distance_au=pm(axis(P2), 1))
out['noise_ms'] = [round(float(v), 1) for v in np.median(np.exp(C[:, -3:]), axis=0)]

# 4. Does it keep time? Size of the 83-day signal in parts of the data, the period and the moment held at the values of all data
W = 1 / (err**2 + np.exp(2 * x[-3:])[q]); one = x.copy(); one[6] = 0; m1 = model(one, 'two'); m2 = model(x, 'two') - m1; mu = np.array([np.average((y - m1 - m2)[q == k], weights=W[q == k]) for k in range(3)]); rest = y - m1 - m2 - mu[q]
unit = 2 * np.pi * ((t - MIDDLE) / np.exp(x[0]) + x[4])
def part(j):
    A = np.column_stack([O[j][:, O[j].any(0)], np.cos(unit[j]), np.sin(unit[j])]); V = np.linalg.inv((A * W[j, None]).T @ A); b = V @ (A.T @ (W[j] * (y - m2)[j])); z = np.hypot(b[-2], b[-1]); return dict(nights=int(j.sum()), years='%.1f-%.1f' % tuple(2000 + (t[j][[0, -1]] - 2451544.5) / 365.25), size_ms=[round(float(z), 1), round(float(np.sqrt(V[-1, -1])), 1)], early_days=round(float(np.arctan2(b[-1], b[-2]) / 2 / np.pi * -np.exp(x[0])), 1), error_days=round(float(np.sqrt(V[-1, -1]) / z / 2 / np.pi * np.exp(x[0])), 1))
idx = np.arange(N); out['states'] = [part(q == k) for k in range(3)]; out['quarters'] = [part(np.isin(idx, b)) for b in np.array_split(idx, 4)]
raw = y - np.array([np.average(y[q == k], weights=W[q == k]) for k in range(3)])[q]; out['scatter_ms'] = dict(raw=round(float(raw.std()), 1), without_the_83_days=round(float((rest + m1).std()), 1), without_both=round(float(rest.std()), 1))

# 5. Is it in the shape of the lines (star spots)?
out['line_shape'] = {}
for name, c, limit in (('width', 2, 60.), ('contrast', 3, .8), ('bisector', 4, 30.)):
    z = R[:, c] - np.array([np.median(R[q == k, c]) for k in range(3)])[q]; z = np.clip(z, -limit * 2, limit * 2); p = search(z, np.ones(N))[0]; out['line_shape'][name] = dict(share_at_83_days=near(p, 83.18), share_at_long_signal=near(p, float(np.median(P2))), strongest=tops(p, 1)[0], correlation_with_speed=round(float(np.corrcoef(z, raw)[0, 1]), 2))

# 6. Gaia: how heavy can the inner companion be? The wobble grows when the orbit is seen more from above
g = {k: np.array([float(r[k]) for r in table('gaia_positions.csv')]) for k in ('bjd_tcb', 'scan_sin', 'scan_cos', 'parallax_factor', 'along_scan_mas', 'error_mas')}; T = (g['bjd_tcb'] - 2457936.875) / 365.25; s, c = g['scan_sin'], g['scan_cos']; A = np.column_stack([s, c, s * T, c * T, g['parallax_factor']]); extra = 0.
for _ in range(50):
    w = 1 / (g['error_mas']**2 + extra**2); r = g['along_scan_mas'] - A @ np.linalg.lstsq(A * np.sqrt(w)[:, None], g['along_scan_mas'] * np.sqrt(w), rcond=None)[0]; extra = extra * .5 + .5 * np.sqrt(max(0, extra**2 + (np.sum(r**2 * w) / (len(T) - 5) - 1) / np.mean(w)))
sw = np.sqrt(w); U = np.linalg.qr(A * sw[:, None])[0]; clean = lambda z: z * sw - (z * sw @ U) @ U.T
def misfit(P, K, when, sini, D=clean(g['along_scan_mas'])):
    a0 = K * P * 86400 / (2 * np.pi) / AU * PARALLAX / sini; ph = 2 * np.pi * (g['bjd_tcb'] - when) / P; X, Y = np.cos(ph), np.sin(ph); b = np.inf        # star at angle 90 deg + ph from the node; 'when' = planet in front
    for ci in (np.sqrt(1 - sini**2), -np.sqrt(1 - sini**2)):
        for Om in np.radians(np.arange(0, 360, 5)):
            up, along = X * ci, -Y; north, east = along * np.cos(Om) - up * np.sin(Om), along * np.sin(Om) + up * np.cos(Om); b = min(b, np.sum((D - clean(a0 * (east * s + north * c)))**2))
    return b
Pm, Km, Fm = (float(np.median(z)) for z in (Pd, K, front)); sines = np.r_[1, .7, .5, .4, np.arange(.3, .04, -.01)]; chi = np.array([misfit(Pm, Km, Fm, z) for z in sines]); none = float(np.sum(clean(g['along_scan_mas'])**2)); allowed = sines[chi < chi.min() + 9]
out['gaia'] = dict(visits=len(T), scatter_microarcsec=int(round(1e3 * np.std(r))), misfit_without_wobble=round(none, 1), misfit_least_mass=round(float(chi[0]), 1), misfit_best=round(float(chi.min()), 1), largest_mass_jupiter_3_sigma=round(float(np.median(least_mass(Pd, K, ec)) / allowed.min()), 1))
out['gaia']['long_signal'] = dict(least_wobble_microarcsec=int(round(1e3 * np.median(K2) * np.median(P2) * 86400 / (2 * np.pi) / AU * PARALLAX)), misfit=round(float(misfit(np.exp(x[5]), x[6], MIDDLE + np.exp(x[5]) * ((.25 - x[7]) % 1), 1.)), 1))

# 7. TESS: did the planet pass in front of the star in January 2025?
L = np.array([[float(r[k]) for k in ('btjd', 'relative_flux')] for r in table('tess_sector88.csv')]); n = turns(2460703.); window = front + n * Pd - 2457000; mid, sig = float(np.median(window)), float(np.std(window)); h = np.abs(L[:, 0] - mid) < 3 * sig; hours = []
for m in np.arange(mid - 3 * sig, mid + 3 * sig, 1 / 48):
    i, o = np.abs(L[:, 0] - m) < 2.5 / 24, (np.abs(L[:, 0] - m) > 4 / 24) & (np.abs(L[:, 0] - m) < 10 / 24)
    if i.sum() > 7 and o.sum() > 12: hours.append([1e6 * (np.median(L[o, 1]) - np.median(L[i, 1])), m])
out['tess'] = dict(expected_btjd=[round(mid, 2), round(sig, 2)], window_btjd=[round(mid - 3 * sig, 2), round(mid + 3 * sig, 2)], half_hours_with_data=int(h.sum()), half_hours_possible=int(6 * sig * 48), share_tested=round(len(hours) / (6 * sig * 48), 3), deepest_5_hour_dip_ppm=int(max(hours)[0]), depth_of_a_planet_of_jupiters_size_ppm=int(1e6 * (.10276 / RADIUS)**2), chance_to_pass_in_front=round(float(RADIUS * .00465 / np.median(axis(Pd))), 3), largest_change_of_the_star_percent=round(float(100 * np.ptp(np.percentile(L[:, 1], (1, 99)))), 1))

# 8. Coming turning points of the speed, for other telescopes: (a) star recedes fastest, (b) star approaches fastest
D = np.arange(2461403., 2461403. + 260, .25); keep = t; t = D; curve = orbit(C[rng.integers(0, len(C), 600)]); t = keep; ends = {}
for name, sign in (('recedes_fastest_bjd', 1), ('approaches_fastest_bjd', -1)):
    ends[name] = []
    for k in range(3):
        lo = 2461403. + k * 83.18; j = (D >= lo) & (D < lo + 83.18); when = D[j][np.argmax(sign * curve[:, j], axis=1)]; turn = 2 * np.pi * when / 83.18; centre = np.angle(np.exp(1j * turn).mean()); off = np.angle(np.exp(1j * (turn - centre))) / 2 / np.pi * 83.18; c0 = lo + (centre / 2 / np.pi * 83.18 - lo) % 83.18; ends[name].append([round(float(c0 + np.median(off)), 1), round(float(off.std()), 1)])
out['turning_points'] = ends
json.dump(out, open(os.path.join(HERE, 'results.json'), 'w'), indent=1); print(json.dumps(out, indent=0)[:200])
with open(os.path.join(HERE, 'nightly_speeds.csv'), 'w', newline='\n') as f:
    f.write('bjd_tdb,speed_ms,error_ms,state,speed_minus_zero_point_ms,long_signal_ms,model_83_days_ms,turn\n')
    for i in range(N): f.write('%.4f,%.1f,%.1f,%d,%.1f,%.1f,%.1f,%.4f\n' % (t[i], y[i], err[i], q[i] + 1, y[i] - mu[q[i]], m2[i], m1[i], ((t[i] - np.median(front)) / np.median(Pd)) % 1))
