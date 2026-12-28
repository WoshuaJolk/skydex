#!/usr/bin/env python3
"""The odds of a normal against a light star, from the evidence table here (numpy and scipy).

usage: python3 reproduce_third_round.py
tables/evidence.csv: ln evidence of each kind of star at each distance; share_hidden: share of random orientations in which its patch escapes the pulse searches
tables/odds_vs_distance.csv, second column: how well each distance fits the dust cloud and the massive neighbour star (ln likelihood)
"""
import csv, os
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import logsumexp

HERE = os.path.dirname(os.path.abspath(__file__)); rows = list(csv.DictReader(open(f'{HERE}/tables/evidence.csv'))); T = np.genfromtxt(f'{HERE}/tables/odds_vs_distance.csv', delimiter=',', names=True)
ATM, SURF = ('carbatm', 'nsx'), ('uniform', 'hot_patch', 'hydrogen_patch')


def evidence(star, family, where, share='share_hidden_one_patch', surfaces=SURF, top=3.6):
    """equal weights for atmospheres and surfaces; where: a distance in kiloparsecs, or 'curve' to average over the distance curve"""
    out = []
    for a in ATM:
        for s in surfaces:
            q = sorted((float(r['distance_kpc']), float(r['ln_evidence']) + (np.log(float(r[share])) if share and s != 'uniform' else 0)) for r in rows if (r['atmosphere'], r['surface'], r['star'], r['radius_family']) == (a, s, star, family) and float(r['distance_kpc']) <= top + 1e-6)
            f = CubicSpline(*zip(*q)); x = np.linspace(1.6, top, 801); w = np.interp(x, T['distance_kpc'], T['ln_distance_likelihood'])
            out.append(logsumexp(f(x) + w) - logsumexp(w) if where == 'curve' else float(f(where)))
    return logsumexp(out) - np.log(len(out))


say = lambda b: f'{np.exp(b):.1f} to 1' if b >= 0 else f'1 to {np.exp(-b):.1f}'
for label, k in (('all surfaces, one patch', {}), ('all surfaces, two opposite patches', dict(share='share_hidden_two_patches')), ('all surfaces, pulse searches ignored', dict(share=None)), ('uniform carbon only', dict(surfaces=('uniform',)))):
    print(f'--- normal against light, {label}')
    for name, pair in (('both with a normal radius', ('nuclear', 'nuclear')), ('light star small, like a quark star', ('nuclear', 'small')), ('any radius from 6 to 16 km', ('free', 'free'))):
        print(f'  {name:36s}', '; '.join(f'{"distance curve" if d == "curve" else f"{d} kpc"}: {say(evidence("normal", pair[0], d, **k) - evidence("light", pair[1], d, **k))}' for d in (1.81, 2.0, 2.5, 'curve')))
print('--- most that the pulse searches allow (95%)')
for r in csv.DictReader(open(f'{HERE}/tables/pulse_limits.csv')):
    if r['band_keV'] == '0.5-8': print(f"  periods {r['periods']:12s} {100 * float(r['limit_pulsed_fraction_95']):.1f}%")
