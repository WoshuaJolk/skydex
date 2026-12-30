"""analyze.py : fits both dips of TIC 61024636 with the same simple shape (a trapezoid). First the TESS dip of 23 July 2020 (tess_dip_2020.csv); then that shape, with only its depth and its time left free, to the HATPI night of 10 June 2023 (hatpi_night_2023.csv, EPD light: true depth; TFA light: smoother, but it shrinks dips to about 0.7).
Then the possible periods: the time between the dips divided by 1, 2, 3 ... (periods.py tests them in the TESS light). Writes results.json and dips_to_plot.csv. Needs numpy only."""
import csv, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); shape = lambda x, t0, w, a: np.clip((w / 2 - np.abs(x - t0)) / (a * w), 0, 1)
R = list(csv.DictReader(open(os.path.join(HERE, 'tess_dip_2020.csv')))); T0, H0 = 2459054.313, 2460105.760
x = np.array([float(r['bjd_tdb']) - T0 for r in R]); y = -np.array([float(r['brightness_change_mmag']) for r in R]); best = None
for t0 in np.arange(-.03, .0301, .002):
    for w in np.arange(3.5, 7.6, .1) / 24:
        for a in np.arange(.05, .501, .025):
            A = np.stack([shape(x, t0, w, a), np.ones(len(x))], 1); c = np.linalg.lstsq(A, y, rcond=None)[0]; s = ((y - A @ c)**2).sum()
            if best is None or s < best[0]: best = (s, t0, w, a, c[0], c[1])
s, t0, w, a, d, z = best; sd = (s / (len(x) - 5))**.5; e = sd / shape(x, t0, w, a).sum()**.5
out = dict(tess=dict(mid_dip_bjd_tdb=round(T0 + t0, 3), length_hours=round(24 * w, 1), depth_mmag=round(d, 1), depth_percent=round(100 * (1 - 10**(-.4e-3 * d)), 2), depth_error_percent_from_scatter=round(.092 * e, 3))); plot = [('light', 'hours_from_mid_dip', 'flux_change_percent')] + [('TESS', round(24 * (u - t0), 2), round(100 * (10**(-.4e-3 * (v - z)) - 1), 3)) for u, v in zip(x, y) if abs(u - t0) < .42]
R = list(csv.DictReader(open(os.path.join(HERE, 'hatpi_night_2023.csv'))))
for light in ('EPD', 'TFA'):
    q = [r for r in R if r['light'] == light]; t = np.array([float(r['bjd_tdb']) - H0 for r in q]); v = -np.array([float(r['brightness_change_mmag']) for r in q]); g = np.arange(-.06, .0601, .002); L = []
    for h in g: m = shape(t, h, w, a); k = (m @ v) / (m @ m); L.append((((v - k * m)**2).sum(), h, k))
    S, h, k = min(L); n = len(v) - 2; near = [l[1] for l in L if (l[0] - S) / (S / n) < 4]; out['hatpi_' + light] = dict(points=len(v), mid_dip_bjd_tdb=round(H0 + h, 3), times_allowed_2_sigma_white_noise=[round(H0 + min(near), 3), round(H0 + max(near), 3)], depth_mmag=round(k, 1), scatter_mmag=round((S / n)**.5, 1), no_dip_fits_worse_by_chi2=round(((v**2).sum() - S) / (S / n), 1))
    if light == 'EPD':
        b = np.round(t * 72).astype(int); plot += [('HATPI', round(24 * (t[b == i].mean()), 2), round(100 * (10**(-.4e-3 * v[b == i].mean()) - 1), 3)) for i in np.unique(b)]
gap = H0 - T0; out['days_between_the_dips'] = round(gap, 3); out['radius_earth_for_a_star_of_0.986_suns'] = round((1 - 10**(-.4e-3 * d))**.5 * .986 * 109.1, 1)
csv.writer(open(os.path.join(HERE, 'dips_to_plot.csv'), 'w', newline='')).writerows(plot); json.dump(out, open(os.path.join(HERE, 'results.json'), 'w'), indent=1); print(json.dumps(out))
