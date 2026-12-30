"""analyze.py : measures the 4.36-day dips of KIC 2436913 in the light curve made from the raw Kepler images (light_curve_1.csv to light_curve_4.csv).
Every dip is compared with a straight line through the light 2 to 10 hours before and after it. Writes results.json, dips.csv and folded_light_curve.csv. Needs numpy only."""
import csv, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); P0, T0 = 4.359120, 854.970      # days; BJD_TDB - 2454833
D = np.concatenate([np.genfromtxt(os.path.join(HERE, 'light_curve_%d.csv' % k), delimiter=',', names=True) for k in (1, 2, 3, 4)])
t, y, e, q = D['bjd_tdb_minus_2454833'], D['relative_flux'], D['error'], D['quarter']

def dips(p, t0, half=.045):
    """one row per dip: number, loss, error, quarter"""
    r = []
    for k in range(int(np.ceil((t[0] - t0) / p)), int((t[-1] - t0) / p) + 1):
        c = t0 + k * p; u, v = np.searchsorted(t, (c - .4, c + .4)); h, f, s = t[u:v] - c, y[u:v], e[u:v]; i = np.abs(h) < half; o = np.abs(h) > .09
        if i.sum() < 3 or min((o & (h < 0)).sum(), (o & (h > 0)).sum()) < 6: continue
        a = np.polyfit(h[o], f[o], 1); r.append((k, np.polyval(a, h[i].mean()) - f[i].mean(), s[i].mean() * (1 / i.sum() + 1 / o.sum())**.5, q[u:v][i][0]))
    return np.array(r)

def mean(r): w = r[:, 2]**-2.; return (w * r[:, 1]).sum() / w.sum(), w.sum()**-.5
ppm = lambda r, f=1.: [round(1e6 * mean(r)[0]), round(1e6 * mean(r)[1] * f)]
R = dips(P0, T0); other = np.array([(lambda m: m[0] / m[1])(mean(dips(P0, T0 + x))) for x in np.linspace(.25, P0 - .25, 200)]); F = max(1, float(other.std()))      # real scatter in units of the formal error
W = R[:, 2]**-2.; m, s = mean(R); G = [(mean(dips(p, T0))[0] / mean(dips(p, T0))[1], p) for p in P0 + np.arange(-3e-4, 3.01e-4, 2e-5)]
out = dict(period_days=P0, mid_dip_bjd_tdb=2454833 + T0, dips_measured=len(R), darker_than_average=int((R[:, 1] > 0).sum()), loss_ppm=ppm(R, F), strength_sigma=round(m / s / F, 1), errors_enlarged_by=round(F, 2),
    other_moments=dict(tried=len(other), strongest_sigma=round(float(other.max() / F), 1)), odd_dips_ppm=ppm(R[R[:, 0] % 2 == 1], F), even_dips_ppm=ppm(R[R[:, 0] % 2 == 0], F), half_an_orbit_later_ppm=ppm(dips(P0, T0 + P0 / 2), F),
    faster_clocks_ppm={'%d times faster' % n: ppm(np.concatenate([dips(P0, T0 + P0 * j / n) for j in range(1, n)]), F) for n in (2, 3, 4, 5)},
    by_quarter_ppm={int(k): ppm(R[R[:, 3] == k], F) for k in np.unique(R[:, 3])}, by_position_on_the_detector_ppm={'quarters %s' % ', '.join(str(x) for x in range(1, 18) if x % 4 == k): ppm(R[R[:, 3] % 4 == k], F) for k in (1, 2, 3, 0)}, best_period_of_a_fine_search=round(max(G)[1], 5))
csv.writer(open(os.path.join(HERE, 'dips.csv'), 'w', newline='')).writerows([('number', 'loss_ppm', 'error_ppm', 'quarter')] + [(int(a), round(1e6 * b), round(1e6 * c * F), int(d)) for a, b, c, d in R])
h = ((t - T0 + P0 / 2) % P0 - P0 / 2) * 24; b = np.arange(-8, 8.01, .5); base = np.average(y[(np.abs(h) > 2.2) & (np.abs(h) < 8)], weights=e[(np.abs(h) > 2.2) & (np.abs(h) < 8)]**-2.); rows = [('hours', 'flux_change_ppm', 'error_ppm')]
for a, c in zip(b[:-1], b[1:]): i = (h >= a) & (h < c); rows.append((round((a + c) / 2, 2), round(1e6 * (np.average(y[i], weights=e[i]**-2.) - base)), round(1e6 * F * (e[i]**-2.).sum()**-.5)))
csv.writer(open(os.path.join(HERE, 'folded_light_curve.csv'), 'w', newline='')).writerows(rows); json.dump(out, open(os.path.join(HERE, 'results.json'), 'w'), indent=1); print(json.dumps(out, indent=1))
