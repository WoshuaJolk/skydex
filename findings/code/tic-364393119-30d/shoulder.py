#!/usr/bin/env python3
"""TIC 364393119: why is the light turned upside down strongest just beside the dips?
The noise model is fitted to all the light, the dips included. So it follows every dip a little, and normal light beside a dip then looks raised. Test: the dips are filled up with the planet model of results.json, the noise model is
fitted again, and the strength of a brightening is measured at the same moments, from 9 hours before to 9 hours after the middle of the dips. A real brightening would stay.
usage: python3 shoulder.py   (about 10 minutes on 2 cores; writes shoulder.json; needs numpy and scipy; first analyze.py)"""
import json, os
from multiprocessing import Pool
import numpy as np
import analyze as a

LIGHT = [('light_curve.csv', s) for s in a.sectors('light_curve.csv')] + [('light_curve_pixels.csv', s) for s in a.sectors('light_curve_pixels.csv') if s not in a.sectors('light_curve.csv')]          # raw images only where no official light exists

def planet(): R = json.load(open(os.path.join(a.HERE, 'results.json'))); q = R['planet']; return R['period_d'][0], R['mid_time_bjd_tdb'][0] - 2457000, q['distance_star_radii'], q['impact'][0], q['radius_ratio'][0]

def filled(job):
    """The noise fit of one sector after the dips have been filled up."""
    P, T, aR, b, k = planet(); raw = a.read
    def read(name, s): i, y, c, part = raw(name, s); return i, y - 1e3 * k**2 * a.transit(((i + .5) * a.DT - T + P / 2) % P - P / 2, P, aR, b, k), c, part
    a.read = read
    try: return a.filtered(job)
    finally: a.read = raw

if __name__ == '__main__':
    P, T = planet()[:2]; up = lambda S, h, m: -a.sn(a.crossings(S, P, T + h / 24, m))
    with Pool(int(os.environ.get('JOBS', 2))) as pool: A = pool.map(a.filtered, LIGHT, chunksize=1); B = pool.map(filled, LIGHT, chunksize=1)
    G = [(up(A, h, m), h, m) for h in np.arange(-9, 9.01, .5) for m in a.LENGTHS]; s, h, m = max(G)
    R = dict(hours_before=round(float(-h), 1), length_h=round(m / 6, 1), as_it_is=round(float(s), 2), filled_up=round(float(up(B, h, m)), 2), filled_up_highest_within_9_hours=round(float(max(up(B, q[1], q[2]) for q in G)), 2), dips_left_after_filling_sigma=round(float(max(-up(B, x, n) for x in (-.5, 0, .5) for n in a.LENGTHS)), 2),
             hours_as_it_is_filled_up=[[float(x), round(float(up(A, x, m)), 1), round(float(up(B, x, m)), 1)] for x in np.arange(-9, 9.01, 1)]); json.dump(R, open(os.path.join(a.HERE, 'shoulder.json'), 'w'), indent=1); print(R)
