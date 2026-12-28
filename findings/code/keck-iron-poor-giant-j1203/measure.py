#!/usr/bin/env python3
"""Amounts of the elements in four stars from the line shapes in their Keck spectra (numpy only).
Run from any folder: python3 measure.py"""
import csv, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
NAME = {'CaI': 'Ca (neutral)', 'Ca': 'Ca (K line)'}
data, prof = {}, {}
for part in ('j1203', 'other_stars'):
    for r in csv.DictReader(open(os.path.join(HERE, 'lines_%s.csv' % part))):
        data.setdefault((r['star'], r['element']), {}).setdefault((r['line_air_A'], r['piece']), []).append([float(r[k]) for k in ('velocity_km_s', 'flux', 'error')])
    for r in csv.DictReader(open(os.path.join(HERE, 'profiles_%s.csv' % part))):
        f = np.array(r['flux'].split(), float); v = float(r['velocity_start_km_s']) + float(r['velocity_step_km_s']) * np.arange(len(f))
        prof.setdefault((r['star'], r['element'], r['line_air_A']), []).append((float(r['abundance']), v, f))

def chi2(star, el, a):
    """misfit of all lines of one element for abundance a; every stretch of spectrum has its own smooth continuum"""
    t = 0; n = 0
    for (line, _), rows in data[star, el].items():
        u, y, e = np.array(rows).T; P = prof[star, el, line]; x = np.array([p[0] for p in P])
        j = int(np.clip(np.searchsorted(x, a) - 1, 0, len(x) - 2)); q = (a - x[j]) / (x[j + 1] - x[j])
        # interpolate the logarithm of the line depth, so that weak lines grow in proportion
        d = [np.maximum(1 - np.interp(u, P[i][1], P[i][2]), 1e-6) for i in (j, j + 1)]; m = 1 - np.exp((1 - q) * np.log(d[0]) + q * np.log(d[1]))
        h = abs(u).max(); A = np.array([m * (u / h) ** k for k in range(4 if el == 'C' else 3)]).T / e[:, None]
        c = np.linalg.lstsq(A, y / e, rcond=None)[0]; t += ((y / e - A @ c) ** 2).sum(); n += len(u)
    return t, n

for star, el in data:
    x = [p[0] for p in prof[star, el, next(iter(data[star, el]))[0]]]; g = np.arange(x[0], x[-1] + .001, .02)
    r = [chi2(star, el, a) for a in g]; c = np.array([q[0] for q in r]); n = r[0][1]; s = max(1., c.min() / n); c = (c - c.min()) / s; j = c.argmin()
    ok = g[c < 1]; up = g[c < 7.74][-1]; sig = c[0] ** .5
    txt = '[X/H] = %.2f (%.2f to %.2f)' % (g[j], ok[0], ok[-1]) if sig > 3 else '[X/H] < %s (3 sigma)' % ('%.2f' % up if up < g[-1] - .01 else 'not limited')
    print('%-11s %-13s %-38s %5.1f sigma, misfit per point %.1f' % (star, NAME.get(el, el), txt, sig, s))
