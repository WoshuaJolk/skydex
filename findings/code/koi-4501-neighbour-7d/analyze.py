"""analyze.py : measures every dip of KIC 8109107 in light_around_dips.csv (Kepler, BJD_TDB; corrected light (PDCSAP); raw light in the fourth column) against a smooth line through the light beside it, adds them up and folds them. Writes dips.csv, folded_light_curve.csv and results.json. Needs numpy only."""
import csv, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); P, T0, D = 6.67410577, 2454969.9407, 3.65 / 24        # period (days), middle of a dip (BJD_TDB), length (days)
R = list(csv.DictReader(open(os.path.join(HERE, 'light_around_dips.csv')))); n = np.array([int(r['dip']) for r in R]); t = np.array([float(r['bjd_tdb']) for r in R]); y = np.array([float(r['flux_ppm']) for r in R])
dips = []; H = []; F = []
for m in np.unique(n):
    i = n == m; h = t[i] - T0 - m * P; v = y[i]; a = np.abs(h); o = (a > .6 * D) & (a < .6 * D + max(1.3 * D, .35)); k = a < .42 * D
    if k.sum() < .6 * .84 * D * 48.9 or min((o & (h < 0)).sum(), (o & (h > 0)).sum()) < .5 * max(1.3 * D, .35) * 48.9: continue
    p = np.polyfit(h[o], v[o], 2); r = v - np.polyval(p, h); s = r[o].std(ddof=3); dips.append((m, round(T0 + m * P, 3), round(-r[k].mean(), 1), round(s / k.sum()**.5, 1))); H.append(h); F.append(r)
d = np.array(dips); H = np.concatenate(H) * 24; F = np.concatenate(F); depth = d[:, 2].mean(); err = max(d[:, 2].std(ddof=1), 1e-9) / len(d)**.5; odd = d[:, 0] % 2 == 1; step = .5 if D < .4 else 1.
fold = [('hours', 'flux_change_ppm', 'error_ppm')] + [(round(c, 2), round(F[j].mean(), 1), round(F[j].std(ddof=1) / j.sum()**.5, 1)) for c in np.arange(-36 * D, 36 * D + .01, step) for j in [np.abs(H - c) < step / 2] if j.sum() > 8]
out = dict(dips=len(d), darker_than_average=int((d[:, 2] > 0).sum()), depth_ppm=round(depth), error_from_the_scatter_of_the_dips=round(err), odd_ppm=[round(d[odd, 2].mean()), round(d[odd, 2].std(ddof=1) / odd.sum()**.5)], even_ppm=[round(d[~odd, 2].mean()), round(d[~odd, 2].std(ddof=1) / (~odd).sum()**.5)])
csv.writer(open(os.path.join(HERE, 'dips.csv'), 'w', newline='')).writerows([('dip', 'middle_bjd_tdb', 'depth_ppm', 'error_from_the_light_beside_it_ppm')] + dips); csv.writer(open(os.path.join(HERE, 'folded_light_curve.csv'), 'w', newline='')).writerows(fold)
json.dump(out, open(os.path.join(HERE, 'results.json'), 'w'), indent=1); print(json.dumps(out))
