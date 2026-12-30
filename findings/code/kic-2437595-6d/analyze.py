"""analyze.py : measures the 5.71-day dips of KIC 2437595 in the light curve from the raw Kepler images (light_curve_1.csv to light_curve_4.csv). Needs numpy only.
Every dip is compared with a straight line through the light 2.4 to 11 hours before and after it. Writes results.json, dips.csv and folded_light_curve.csv. The search of all periods is in period_search.py."""
import csv, glob, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); P0, T0 = 5.71162, 131.440      # days; BJD_TDB - 2454833
D = np.concatenate([np.genfromtxt(os.path.join(HERE, 'light_curve_%d.csv' % k), delimiter=',', names=True) for k in (1, 2, 3, 4)])
t, y, e, q = D['bjd_tdb_minus_2454833'], D['relative_flux'], D['error'], D['quarter']

def dips(p, t0, half=.065):
    """one row per dip: number, loss, error, quarter"""
    r = []
    for k in range(int(np.ceil((t[0] - t0) / p)), int((t[-1] - t0) / p) + 1):
        c = t0 + k * p; u, v = np.searchsorted(t, (c - .46, c + .46)); h, f, s = t[u:v] - c, y[u:v], e[u:v]; i = np.abs(h) < half; o = np.abs(h) > .10
        if i.sum() < 3 or min((o & (h < 0)).sum(), (o & (h > 0)).sum()) < 6: continue
        a = np.polyfit(h[o], f[o], 1); r.append((k, np.polyval(a, h[i].mean()) - f[i].mean(), s[i].mean() * (1 / i.sum() + 1 / o.sum())**.5, q[u:v][i][0]))
    return np.array(r)

def mean(r): w = r[:, 2]**-2.; return (w * r[:, 1]).sum() / w.sum(), w.sum()**-.5
ppm = lambda r, f=1.: [round(1e6 * mean(r)[0]), round(1e6 * mean(r)[1] * f)]
z = lambda p, t0: (lambda m: m[0] / m[1])(mean(dips(p, t0)))
R = dips(P0, T0); other = np.array([z(P0, T0 + x) for x in np.linspace(.25, P0 - .25, 240)]); F = max(1, float(other.std()))      # real scatter in units of the formal error
m, s = mean(R); PP = P0 + np.arange(-6e-4, 6.01e-4, 4e-5); G = np.array([z(p, T0 + round((900 - T0) / P0) * (P0 - p)) for p in PP]); w = R[:, 2]**-2.; sel = lambda i: ppm(R[i], F)
Qd = np.array([mean(R[R[:, 3] == k]) for k in np.unique(R[:, 3])]); chi = float((((Qd[:, 0] - m) / Qd[:, 1] / F)**2).sum())
out = dict(period_days=P0, mid_dip_bjd_tdb=2454833 + T0, dips_measured=len(R), darker_than_average=int((R[:, 1] > 0).sum()), loss_ppm=ppm(R, F), strength_sigma=round(m / s / F, 1), errors_enlarged_by=round(F, 2),
    other_moments=dict(tried=len(other), strongest_dip_sigma=round(float(other.max() / F), 1), strongest_brightening_sigma=round(float(-other.min() / F), 1)), odd_dips_ppm=sel(R[:, 0] % 2 == 1), even_dips_ppm=sel(R[:, 0] % 2 == 0), half_an_orbit_later_ppm=ppm(dips(P0, T0 + P0 / 2), F),
    faster_clocks_ppm={'%d times faster' % n: ppm(np.concatenate([dips(P0, T0 + P0 * j / n) for j in range(1, n)]), F) for n in (2, 3, 4, 5)}, slower_clock_3_groups_ppm=[sel(R[:, 0] % 3 == j) for j in range(3)],
    by_quarter_ppm={int(k): sel(R[:, 3] == k) for k in np.unique(R[:, 3])}, quarters_chi2='%.1f for %d' % (chi, len(Qd) - 1), by_position_on_the_detector_ppm={'quarters %s' % ', '.join(str(x) for x in range(1, 18) if x % 4 == k): sel(R[:, 3] % 4 == k) for k in (1, 2, 3, 0)}, best_period_of_a_fine_search=round(float(PP[G.argmax()]), 5))
csv.writer(open(os.path.join(HERE, 'dips.csv'), 'w', newline='')).writerows([('number', 'loss_ppm', 'error_ppm', 'quarter')] + [(int(a), round(1e6 * b), round(1e6 * c * F), int(d)) for a, b, c, d in R])
# folded light: every dip window is first divided by its own straight line
H, Y, E = [], [], []
for k in range(int((t[-1] - T0) / P0) + 1):
    c = T0 + k * P0; u, v = np.searchsorted(t, (c - .46, c + .46)); h, f, s_ = t[u:v] - c, y[u:v], e[u:v]; o = np.abs(h) > .10
    if min((o & (h < 0)).sum(), (o & (h > 0)).sum()) >= 6: H.append(h * 24); Y.append(f - np.polyval(np.polyfit(h[o], f[o], 1), h)); E.append(s_)
H, Y, E = map(np.concatenate, (H, Y, E)); b = np.arange(-10, 10.01, .5); rows = [('hours', 'flux_change_ppm', 'error_ppm')]
for a, c in zip(b[:-1], b[1:]): i = (H >= a) & (H < c); rows.append((round((a + c) / 2, 2), round(1e6 * np.average(Y[i], weights=E[i]**-2.)), round(1e6 * F * (E[i]**-2.).sum()**-.5)))
csv.writer(open(os.path.join(HERE, 'folded_light_curve.csv'), 'w', newline='')).writerows(rows)
for k in ('dip', 'brightening'):      # results of period_search.py, if it was run
    v = sum([json.load(open(f))[k] for f in sorted(glob.glob(os.path.join(HERE, 'period_search_*.json')))], [])
    if v: out['search_0.8_to_30_days, strongest five (strength, period): ' + k] = sorted(v, reverse=True)[:5]
json.dump(out, open(os.path.join(HERE, 'results.json'), 'w'), indent=1); print(json.dumps(out))
