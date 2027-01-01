#!/usr/bin/env python3
"""TIC 364393119: where in its turn is the star at every dip? If spots made the dips, the dips would bunch at one place of the turn, or at two opposite ones.
A wave of one turn (8.17 days, Gaia DR4) with its first overtone and a straight line is fitted to the official light within 6 days of every dip, the dip itself left out. Place 0 is the brightest moment of that wave.
bunching: length of the mean arrow of all places (0: spread evenly, 1: all at one place), with the chance that random places bunch at least as much (Rayleigh test).
usage: python3 star_turn.py   (after analyze.py; writes star_turn.json)          needs numpy"""
import json, os
import numpy as np
from analyze import HERE, table

TURN, REACH, OUT = 8.17, 6., .2                                     # one turn of the star, reach of the fit and half width left out around the dip, all in days
R = json.load(open(os.path.join(HERE, 'results.json'))); P, T = R['period_d'][0], R['mid_time_bjd_tdb'][0] - 2457000
A = table('light_curve.csv'); A = A[A['covered'] > 3]; t, y = A['btjd'], A['flux_ppm'] / 1e3; rows = []
wave = lambda x: np.column_stack([f(2 * np.pi * h * x / TURN) for h in (1, 2) for f in (np.sin, np.cos)])
for d in R['single_dips']:
    c = T + round((d['mid_btjd'] - T) / P) * P; x = t - c; k = (np.abs(x) < REACH) & (np.abs(x) > OUT) & (A['sector'] == d['sector'])
    if min((k & (x < 0)).sum(), (k & (x > 0)).sum()) < 144: continue                                      # at least one day of light on both sides
    M = np.column_stack([np.ones(k.sum()), x[k], wave(x[k])]); q = np.linalg.lstsq(M, y[k], rcond=None)[0]; u = np.linspace(-TURN / 2, TURN / 2, 818); w = wave(u) @ q[2:]
    rows.append(dict(sector=int(d['sector']), mid_btjd=round(float(c), 2), place=round(float(-u[w.argmax()] / TURN % 1), 2), wave_ppt=round(float(np.ptp(w)), 1)))
z = np.array([v['place'] for v in rows]); n = len(z)
def bunch(m): r = abs(np.exp(2j * np.pi * m * z).mean()); return dict(bunching=round(float(r), 2), chance=round(float(np.exp(np.sqrt(1 + 4 * n + 4 * n * n * (1 - r * r)) - 1 - 2 * n)), 3))
out = dict(dips=n, turns_per_orbit=round(P / TURN, 2), one_place=bunch(1), two_opposite_places=bunch(2), nearer_to_the_brightest_moment=int(((z < .25) | (z > .75)).sum()), places=rows); json.dump(out, open(os.path.join(HERE, 'star_turn.json'), 'w'), indent=1); print({k: v for k, v in out.items() if k != 'places'}); print(sorted(z.tolist()))
