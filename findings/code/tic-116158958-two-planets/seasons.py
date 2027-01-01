#!/usr/bin/env python3
"""TIC 116158958, signal of 17.75 days: its clock when the period may change steadily (dip n comes at T + n P + C n^2, one number more than a strict clock), and a test: is every season of TESS data predicted by the other three?
strength_d.csv and strength_d_2.csv hold N and D of a flat dip of 2.3 hours at every moment (10-minute steps; from the noise model of blind_search.py; strength = N / sqrt(D), depth = 1000 N / D ppm). The light within 2.5 hours of the dips of the other two signals is cut out.
Tried are periods from 17.25 to 18.25 days, all phases, and changes of up to 8 hours between the middle and the ends of the data. A single dip counts for at most 5 sigma. Nothing is taken from the season that is predicted.
python3 seasons.py     (a few minutes; needs numpy; writes seasons.json)"""
import json, os
from multiprocessing import Pool
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); DT = 1 / 144; FAR = 45; REF = 2694.                        # FAR: cycles between the middle (REF) and the last dips
SEASON = {25: 0, 26: 0, 40: 1, 52: 2, 53: 2, 79: 3, 80: 3}; NAME = ('2020 (sectors 25 and 26)', '2021 (sector 40)', '2022 (sectors 52 and 53)', '2024 (sectors 79 and 80)')
M = np.concatenate([np.genfromtxt(os.path.join(HERE, f), delimiter=',', names=True) for f in ('strength_d.csv', 'strength_d_2.csv')]); K = M['step'].astype(int); K0 = K.min() - 400; SIZE = K.max() + 400 - K0
N, D, S = np.zeros(SIZE), np.zeros(SIZE), np.full(SIZE, -1); N[K - K0], D[K - K0], S[K - K0] = M['n'], M['d'], [SEASON[int(s)] for s in M['sector']]; MID = [(K[S[K - K0] == s].min() + K[S[K - K0] == s].max()) / 2 * DT for s in range(4)]
MAX = 8 * 60 / FAR**2                                                                                     # largest change, in minutes per orbit^2

def strength(P, T, C, seasons, least=3):
    n = d = c = 0.
    for s in seasons:
        n0 = np.round((MID[s] - T) / P)
        for k in ((-1, 0, 1) if s == 1 else (-2, -1, 0, 1, 2)):
            m = n0 + k; i = np.clip(np.floor((T + m * P + C / 1440 * m * m) / DT).astype(np.int64) - K0, 0, SIZE - 1); ok = (D[i] > 0) & (S[i] == s); w = np.where(ok, D[i], 0.); n = n + np.clip(np.where(ok, N[i], 0.), -5 * np.sqrt(w), 5 * np.sqrt(w)); d = d + w; c = c + ok
    return np.where(c >= least, n / np.sqrt(np.maximum(d, 1e-30)), -9.)

def coarse(job):
    seasons, changes = job; best = []
    for C in changes:
        for P in np.array_split(np.arange(17.25, 18.25, 4.4e-4), 60):
            p, t = np.meshgrid(P, REF + np.arange(-9.2, 9.2, 2 * DT), indexing='ij'); z = strength(p, t, C, seasons).ravel(); best += [(float(z[q]), float(p.ravel()[q]), float(t.ravel()[q]), float(C)) for q in np.argpartition(z, -4)[-4:]]
    return sorted(best, reverse=True)[:60]

def fine(job):
    seasons, (_, p, t, c) = job; g = np.array([[x, y, v] for x in p + np.arange(-4, 5) * 1.1e-4 for y in t + np.arange(-3, 4) * DT for v in c + np.arange(-4, 5) * 10 / FAR**2]); z = strength(g[:, 0], g[:, 1], g[:, 2], seasons); k = int(z.argmax()); return float(z[k]), *map(float, g[k])

def search(pool, seasons):
    C = np.arange(-MAX, MAX + 1e-9, 40 / FAR**2); first = sorted(sum(pool.map(coarse, [(seasons, C[i::8]) for i in range(8)], chunksize=1), []), reverse=True)[:240]; return max(pool.map(fine, [(seasons, q) for q in first]))

def dips(P, T, C, seasons):
    """Moments and places in the arrays of all dips of this clock that fall into the light of the given seasons."""
    n = np.arange(-60, 61); t = T + n * P + C / 1440 * n * n; i = np.floor(t / DT).astype(int) - K0; ok = (i >= 0) & (i < SIZE); n, t, i = n[ok], t[ok], i[ok]; ok = (D[i] > 0) & np.isin(S[i], seasons); return n[ok], t[ok], i[ok]

def main():
    R = {}; shift = np.random.default_rng(11).uniform(.15, 17.6, 400); total = np.zeros((401, 2))
    with Pool(int(os.environ.get('JOBS', min(8, os.cpu_count() or 4)))) as pool:
        z, P, T, C = search(pool, (0, 1, 2, 3)); n, t, i = dips(P, T, C, (0, 1, 2, 3)); d = 1e3 * N[i] / D[i]; e = 1e3 / D[i]**.5; mean = (N[i].sum() / D[i].sum()) * 1e3
        R['all seasons'] = dict(strength=round(z, 2), period_d=round(P, 5), mid_time_btjd=round(T, 3), change_minutes_per_orbit2=round(C, 4), each_orbit_longer_by_seconds=round(120 * C, 1), sigma_without_cap=round(float(N[i].sum() / D[i].sum()**.5), 2), depth_ppm=[round(float(mean)), round(float(1e3 / D[i].sum()**.5))], chi2_of_single_depths=[round(float((((d - mean) / e)**2).sum()), 1), len(i) - 1], dips=[[int(a), round(float(b), 3), round(float(c / f), 1)] for a, b, c, f in zip(n, t, d, e)]); print('all seasons', R['all seasons'], flush=True)
        for s in range(4):
            other = tuple(x for x in range(4) if x != s); z, P, T, C = search(pool, other); n, t, i = dips(P, T, C, (s,)); total[0] += [N[i].sum(), D[i].sum()]
            for k, h in enumerate(shift): j = np.clip(np.floor((t + h) / DT).astype(int) - K0, 0, SIZE - 1); ok = D[j] > 0; total[k + 1] += [N[j][ok].sum(), D[j][ok].sum()]
            R[NAME[s]] = dict(strength_of_the_other_three=round(z, 2), period_d=round(P, 4), mid_time_btjd=round(T, 3), change_minutes_per_orbit2=round(C, 3), predicted_btjd=[round(float(v), 2) for v in t], sigma_exactly_there=round(float(N[i].sum() / D[i].sum()**.5), 1)); print(NAME[s], R[NAME[s]], flush=True)
    z = total[:, 0] / np.sqrt(total[:, 1]); R['all four predictions together'] = dict(sigma_exactly_there=round(float(z[0]), 2), share_of_400_random_shifts_as_strong=float((z[1:] >= z[0]).mean()), strongest_random_shift=round(float(z[1:].max()), 2)); print('together', R['all four predictions together']); json.dump(R, open(os.path.join(HERE, 'seasons.json'), 'w'), indent=1)

if __name__ == '__main__': main()
