#!/usr/bin/env python3
"""TIC 116158958: could the thing that crosses the star be heavy? Fits a circular orbit with the known period and mid-transit, for each of the three signals by itself, to the single speeds of the star in Gaia DR4 (gaia_speeds.csv).
usage: python3 speeds.py   (writes speeds.json; needs numpy)"""
import json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); MASS = 0.752; ALL = {}          # mass of the star (Sun = 1)
for k in 'bcd':
    r = json.load(open(os.path.join(HERE, 'results_%s.json' % k))); P, MID = r['period_d'][0], r['mid_time_bjd_tdb'][0]          # period (d), mid-transit (BJD)
    A = np.genfromtxt(os.path.join(HERE, 'gaia_speeds.csv'), delimiter=',', names=True); t, v, e = A['bjd'], A['speed_km_s'], A['error_km_s']; w = e**-2.; level = (w * v).sum() / w.sum(); chi2 = float((w * (v - level)**2).sum())
    X = np.stack([np.ones(len(t)), -np.sin(2 * np.pi * (t - MID) / P)], 1); C = np.linalg.inv((X * w[:, None]).T @ X); level, K = C @ (X.T @ (w * v)); eK = float(C[1, 1]**.5) * max(1, (chi2 / (len(t) - 1))**.5)
    per_jupiter = 28.4329 * (P / 365.25)**(-1 / 3) * MASS**(-2 / 3); limit = max(K, 0) + 3 * eK
    R = dict(speeds=len(t), first_and_last_year=[round(2000 + (float(x) - 2451544.5) / 365.25, 1) for x in (t.min(), t.max())], typical_error_km_s=round(float(np.median(e)), 2), scatter_km_s=round(float(v.std(ddof=1)), 2), chi2_constant=[round(chi2, 1), len(t) - 1], swing_km_s=[round(float(K), 2), round(eK, 2)], swing_of_one_jupiter_mass_km_s=round(per_jupiter / 1e3, 3), mass_limit_3_sigma_jupiter=round(limit * 1e3 / per_jupiter, 1)); ALL[k] = R; print(k, R)
json.dump(ALL, open(os.path.join(HERE, 'speeds.json'), 'w'), indent=1)
