#!/usr/bin/env python3
"""TIC 468697251: two extra tests of the dips.
1. Dips that played no part in the choice of the star. Our first search listed the star at 27.768 days, three times the true period, from the dip of BTJD 3613.15 (sector 85) and its repeats. The dips that are not on that
   clock are added up by themselves (transits.csv, official light).
2. No noise model at all, because the star turns in 10 to 12 days and its own changes are ten times larger than the dips: beside every dip a line or a curve is drawn through the light, and the depth is the light below it.
   The same is done at all other moments of the sector; that gives the noise. Also: the dips while the star gets brighter, and while it gets fainter.
usage: python3 tests.py   (seconds; writes tests.json; needs numpy)"""
import csv, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); P, T0, H, FIRST, TRIPLE = 9.25598, 2835.6405, 1.15 / 24, 3613.15, 27.768          # period and mid-time (BTJD), half length of a dip; anchor and period of the first search
total = lambda d, e: [round(float((d / e**2).sum() / (1 / e**2).sum())), round(float((1 / e**2).sum()**-.5)), round(float((d / e**2).sum() / (1 / e**2).sum()**.5), 1)]          # depth, error (ppm), sigma
R = [r for r in csv.DictReader(open(os.path.join(HERE, 'transits.csv'))) if r['light'] == 'official']; m = np.array([T0 + P * round((float(r['mid_time_bjd_tdb']) - 2457000 - T0) / P) for r in R]); d = np.array([float(r['depth_ppm']) for r in R]); e = np.array([float(r['error_ppm']) for r in R])
on = np.abs((m - FIRST + TRIPLE / 2) % TRIPLE - TRIPLE / 2) < .5; out = dict(dips_of_the_first_search=[int(on.sum())] + total(d[on], e[on]), dips_that_played_no_part=[int((~on).sum())] + total(d[~on], e[~on]))
A = np.array([[float(r['btjd']), float(r['flux_ppm']), float(r['sector'])] for f in ('light_curve.csv', 'light_curve_2.csv') for r in csv.DictReader(open(os.path.join(HERE, f)))]); t, y, s = A.T
def dip(e, order, wide, i):
    k = np.abs(t[i] - e) < wide; x = t[i][k] - e; v = y[i][k]; a = np.abs(x) < .8 * H; o = np.abs(x) > 1.4 * H
    if a.sum() < 5 or (o & (x < 0)).sum() < 8 or (o & (x > 0)).sum() < 8: return None
    c = np.polyfit(x[o], v[o], order); r = v - np.polyval(c, x); g = o & (np.abs(r) < 4 * 1.4826 * np.median(np.abs(r[o]))); c = np.polyfit(x[g], v[g], order); return -(v[a] - np.polyval(c, x[a])).mean(), c[-2]
for name, order, wide in (('straight_line', 1, .25), ('parabola', 2, .35), ('third_order', 3, .5)):
    Z = []
    for q in np.unique(s):
        i = np.where(s == q)[0]; a, b = t[i][0], t[i][-1]; E = T0 + P * np.arange(np.ceil((a - T0) / P), np.floor((b - T0) / P) + 1); F = [dip(v, order, wide, i) for v in np.arange(a + .3, b - .3, H) if min(abs(E - v)) > .2]; f = np.array([v[0] for v in F if v]); z = np.median(f); w = 1.4826 * np.median(np.abs(f - z))
        for v in E: x = dip(v, order, wide, i); Z += [(x[0] - z, w, x[1])] if x else []
    Z = np.array(Z); out[name] = [len(Z)] + total(Z[:, 0], Z[:, 1])
    if order == 2: up = Z[:, 2] > 0; out['star_getting_brighter'] = [int(up.sum())] + total(Z[up, 0], Z[up, 1]); out['star_getting_fainter'] = [int((~up).sum())] + total(Z[~up, 0], Z[~up, 1])
out['meaning'] = 'number of dips, depth in ppm, error, sigma'; json.dump(out, open(os.path.join(HERE, 'tests.json'), 'w'), indent=1); print(json.dumps(out, indent=1))
