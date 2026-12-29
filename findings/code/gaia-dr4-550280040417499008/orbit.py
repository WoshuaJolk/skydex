"""One orbit for the dip times (lateness.csv and the winter 2025-26 images) and Gaia's 97 visits. Run measure.py first.
Pair about the common centre: times are late by zero + slope*t + (distance along the line of sight)/c. Light centre: moves by the pair's orbit times 1 - kappa*(1 + eta*f), where kappa = (third star's share
of the light)/(its share of the mass) and f = Fref/F - 1 in a dip. eta allows Gaia's one-star image fit to see 15% more or less of that shift. Run: uv run --with numpy,scipy python orbit.py   (about 2 minutes)"""
import csv, json, os, sys, numpy as np
from scipy.optimize import least_squares
H = os.path.dirname(os.path.abspath(__file__)) + '/'; TAU = 2*np.pi; AUMIN = 499.004784/60; rng = np.random.default_rng(5); N = json.load(open(H + 'numbers.json')); out = {}
rd = lambda f: {k: np.array(v, float) for k, v in zip(*(lambda r: (r[0], zip(*r[1:])))(list(csv.reader(open(H + f)))))}
q = rd('lateness.csv'); w = N['ztf_winter_a']; Y = np.r_[q['year'], w['year']]; L = np.r_[q['late_min'], w['late']]; E = np.hypot(np.r_[q['err_min'], (w['high95'] - w['low95'])/4], .5)   # 0.5 min added to every point
v = rd('gaia_visits.csv'); ta = 2000 + (v['btjd'] + 2457000 - 2451545.0)/365.25; th = np.radians(v['scan_angle_deg']); s, c = np.sin(th), np.cos(th); pf = v['parallax_factor']; y = v['along_scan_mas']; f = 10**(.4*(v['g_mag'] - np.median(v['g_mag']))) - 1; se = np.hypot(v['err_mas'], N['noise_left_mas']); t = ta - 2017.5
def kepler(M, e):
    M = (M + np.pi) % TAU - np.pi; x = M + e*np.sin(M)
    for _ in range(30): x = x - np.clip((x - e*np.sin(x) - M)/(1 - e*np.cos(x)), -.8, .8)
    return x
def pair(tt, P, e, T, a, ci, om, O):                       # au: east, north, away from us
    x = kepler(TAU*(tt - T)/P, e); X = a*(np.cos(x) - e); Z = a*np.sqrt(1 - e*e)*np.sin(x); u = X*np.cos(om) - Z*np.sin(om); r = X*np.sin(om) + Z*np.cos(om)
    return u*np.sin(O) + r*np.cos(O)*ci, u*np.cos(O) - r*np.sin(O)*ci, r*np.sqrt(1 - ci*ci)
def res(p, parts=False, use='both'):
    P, e, T, a, ci, om, O, kap, eta = p; o = []; A = np.column_stack([np.ones(len(Y)), Y - 2018])/E[:, None]; g = (L - pair(Y, P, e, T, a, ci, om, O)[2]*AUMIN)/E; xt = np.linalg.lstsq(A, g, rcond=None)[0]; rt = g - A@xt
    ex, no, _ = pair(ta, P, e, T, a, ci, om, O); B = np.column_stack([s, c, s*t, c*t, pf + (1 - kap*(1 + eta*f))*(ex*s + no*c)])/se[:, None]; xa = np.linalg.lstsq(B, y/se, rcond=None)[0]; ra = y/se - B@xa
    return (rt, ra, xt, xa) if parts else np.concatenate([rt, ra] if use == 'both' else [rt] if use == 'times' else [ra])
free = lambda u: np.array([np.exp(np.clip(u[0], 1, 7)), .95/(1 + np.exp(-np.clip(u[1], -9, 9))), np.clip(u[2], 1000, 3000), np.exp(np.clip(u[3], -5, 5)), np.tanh(u[4]), u[5], u[6], np.exp(np.clip(u[7], -4, 4)), 1.])
def start(P=None): P = P or np.exp(rng.uniform(np.log(12), np.log(40))); return np.array([np.log(P), rng.uniform(-1, 1), 2023.2 + rng.normal(), np.log(rng.uniform(1.2, 2.6)), rng.uniform(-1, 1), rng.uniform(0, TAU), rng.uniform(0, TAU), np.log(rng.uniform(1.4, 2.4))])
def fit(use='both', P=None, n=24, warm=()):
    B = None
    for u in list(warm) + [start(P) for _ in range(n)]:
        fun = (lambda z: np.nan_to_num(res(free(z), use=use), nan=1e3)) if P is None else (lambda z: np.nan_to_num(res(free(np.r_[np.log(P), z]), use=use), nan=1e3))
        r = least_squares(fun, u if P is None else u[1:], x_scale='jac', max_nfev=120)
        if B is None or r.cost < B[0]: B = (r.cost, r.x if P is None else np.r_[np.log(P), r.x])
    return 2*B[0], B[1]
# ---------- without a third star
A = np.column_stack([np.ones(len(Y)), Y - 2018])/E[:, None]; chi = lambda M: ((L/E - M@np.linalg.lstsq(M, L/E, rcond=None)[0])**2).sum()
out['times'] = len(Y); out['steady_clock_chi2'] = chi(A); out['steadily_changing_period_chi2'] = chi(np.column_stack([A, (Y - 2018)**2/E]))
out['two_sudden_changes_chi2'], *out['two_sudden_changes_years'] = min((chi(np.column_stack([A, np.maximum(0, Y - b)/E, np.minimum(0, Y - a)/E])), float(a), float(b)) for a in np.arange(2011, 2017, .25) for b in np.arange(2021, 2024, .1))
# ---------- one orbit
ct, _ = fit('times', n=30); ca, _ = fit('sky', n=60); cb, u = fit('both', n=50); p = free(u); rt, ra, xt, xa = res(p, True); fm = p[3]**3/p[0]**2; third = lambda mp: float(np.roots([1, -fm, -2*fm*mp, -fm*mp*mp]).real.max())
z = pair(np.linspace(p[2], p[2] + p[0], 2000), *p[:7])[2]*AUMIN
out.update(chi2_times_alone=ct, chi2_sky_alone=ca, chi2_both=cb, chi2_both_times=(rt**2).sum(), chi2_both_sky=(ra**2).sum(), visits=len(y), price_of_one_orbit=cb - ct - ca, period_yr=p[0], eccentricity=p[1], closest=p[2], pair_orbit_au=p[3], tilt_deg=np.degrees(np.arccos(p[4])), kappa=p[7], parallax_mas=xa[4], clock_slope_min_per_yr=xt[1], light_travel_swing_min=z.max() - z.min(), third_star_for_pair_of_024=third(.24))
print({k: (round(float(q), 2) if not isinstance(q, list) else q) for k, q in out.items()}, flush=True)
# ---------- which periods are allowed
prof = []; w_ = [u]
for P in (20, 18, 17, 16, 15, 14, 13): cp, uu = fit(P=P, n=5, warm=w_); w_ = [uu, u]; prof.append((P, cp, uu))
w_ = [u]
for P in (22, 25, 28, 31, 35, 40, 50, 60, 80): cp, uu = fit(P=P, n=5, warm=w_); w_ = [uu, u]; prof.append((P, cp, uu))
prof.sort(key=lambda r: r[0]); lo = cb; PP = np.array([r[0] for r in prof]); CC = np.array([r[1] for r in prof]) - lo; g = np.linspace(13, 80, 6701); m = g[np.interp(g, PP, CC) < 4]; out['period_95'] = [m.min(), m.max()]
def late_at(uu, T): q = free(uu); xt_ = res(q, True)[2]; return xt_[0] + xt_[1]*(T - 2018) + pair(np.array([T]), *q[:7])[2][0]*AUMIN
ok = [r for r in prof if r[1] - lo < 4] + [(p[0], cb, u)]; print('\nperiod  chi2 above best   e    closest  tilt   late in 2027.0')
for P, C, uu in prof: q_ = free(uu); per = q_[2] - np.round((q_[2] - 2023)/P)*P; print(f'{P:5d} {C - lo:9.1f} {q_[1]:12.2f} {per:9.2f} {np.degrees(np.arccos(abs(q_[4]))):6.0f} {late_at(uu, 2027.):8.1f}')
qs = [free(r[2]) for r in ok]; out['eccentricity_range'] = [min(q[1] for q in qs), max(q[1] for q in qs)]; cl = [q[2] - np.round((q[2] - 2023)/q[0])*q[0] for q in qs]; out['closest_range'] = [min(cl), max(cl)]; out['late_2027_range'] = [min(late_at(r[2], 2027.) for r in ok), max(late_at(r[2], 2027.) for r in ok)]; out['swing_range_min'] = [min(x) for x in [[np.ptp(pair(np.linspace(q[2], q[2] + q[0], 2000), *q[:7])[2])*AUMIN for q in qs]]] + [max(np.ptp(pair(np.linspace(q[2], q[2] + q[0], 2000), *q[:7])[2])*AUMIN for q in qs)]
out['profile'] = [[r[0], r[1] - lo] for r in prof]
# ---------- masses from the light. Mean dwarf sequence of Pecaut & Mamajek: M_G against mass (mass_light.csv, from their public table)
tab = np.loadtxt(H + 'mass_light.csv', delimiter=',', skiprows=1); o = np.argsort(tab[:, 1]); mass = lambda MG: np.interp(MG, tab[o, 1], tab[o, 0])
G0 = N['g_outside_dips']; M0 = G0 + 5*np.log10(xa[4]/100); out['M_G_all'] = M0; out['light_masses'] = [[k, float(mass(M0 - 2.5*np.log10(k))), float(mass(M0 - 2.5*np.log10((1 - k)/2)))] for k in (.6, .67, .74)]; print('\nabsolute G of all three', round(M0, 2), '; share of light, third star, each of the pair (suns):', np.round(out['light_masses'], 3).tolist())
# ---------- masses in the orbit: third star fixed, pair and light share from the table (0.3 mag scatter), eta 1 +- 0.15
MGof = lambda m: np.interp(m, tab[np.argsort(tab[:, 0]), 0], tab[np.argsort(tab[:, 0]), 1]); ms = []
for tie in (True, False):
    for m3 in (.10, .12, .14, .16, .18, .20, .22):
        def fun(z):
            P, e, T, ci, om, O = np.exp(np.clip(z[0], 1, 7)), .95/(1 + np.exp(-np.clip(z[1], -9, 9))), np.clip(z[2], 1000, 3000), np.tanh(z[3]), z[4], z[5]; mp, k, eta = np.exp(np.clip(z[6], -4, 2)), 1/(1 + np.exp(-np.clip(z[7], -6, 6))), z[8]; mu = m3/(m3 + mp); a = mu*((m3 + mp)*P*P)**(1/3)
            pr = [(eta - 1)/.15, (k - .66)/.05] + ([(M0 - 2.5*np.log10(k) - MGof(m3))/.3, (M0 - 2.5*np.log10((1 - k)/2) - MGof(mp/2))/.3] if tie else [(np.log(mp/.24))/.15]); return np.nan_to_num(np.r_[res(np.array([P, e, T, a, ci, om, O, k/mu, eta])), pr], nan=1e3)
        B = min((least_squares(fun, np.r_[u[0], u[1], u[2], u[4], u[5], u[6], np.log(mp0), .66, e0], x_scale='jac', max_nfev=150) for mp0 in (.2, .26) for e0 in (.85, 1.)), key=lambda r: r.cost); ms.append((tie, m3, 2*B.cost, float(np.exp(B.x[6])), float(np.exp(B.x[0])), float(B.x[8])))
for tie in (True, False): S = [r for r in ms if r[0] == tie]; b = min(r[2] for r in S); print('third star (suns): chi2 above best, pair, period, eta', '| masses tied to the light' if tie else '| pair 0.24 +- 15% only'); [print(f'   {r[1]:.2f} {r[2] - b:6.1f} {r[3]:.2f} {r[4]:.0f} {r[5]:.2f}') for r in S]; out['third_star_chi2_' + ('with_light' if tie else 'orbit_only')] = [[r[1], r[2] - b, r[3]] for r in S]
def plain(o): return {k: plain(q) for k, q in o.items()} if isinstance(o, dict) else [plain(q) for q in o] if isinstance(o, (list, tuple)) else round(float(o), 4) if isinstance(o, (float, np.floating)) else o
json.dump(plain(out), open(H + 'orbit.json', 'w'), indent=1); tt = np.linspace(2010, 2030, 401); cur = [np.array([late_at(r[2], x) for x in tt]) for r in ok]; np.savetxt(H + 'orbit_curve.csv', np.column_stack([tt, cur[-1], np.min(cur, 0), np.max(cur, 0)]), fmt='%.3f', delimiter=',', header='year,best_min,lowest_min,highest_min', comments='')
print({k: out[k] for k in ('period_95', 'eccentricity_range', 'closest_range', 'late_2027_range', 'swing_range_min')})
