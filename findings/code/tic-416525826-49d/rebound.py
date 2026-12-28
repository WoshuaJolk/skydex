#!/usr/bin/env python3
"""TIC 416525826: turned upside down, the light also shows a signal at the 49.2-day period (see blind_search.json). This script shows that it is the rebound which the noise filter leaves beside every dip:
the filter compares each moment with its surroundings, so the hours next to a dip look too bright. A perfect model dip, sent through the same filter, leaves the same rebound.
It then cuts the dips out and searches all periods from 5 to 100 days again, for dips and upside down.
usage: python3 rebound.py   (about 10 minutes; needs results.json of analyze.py; writes rebound.json; needs numpy and scipy)"""
import json, os
from multiprocessing import Pool
import numpy as np
import analyze as an

R = json.load(open(os.path.join(an.HERE, 'results.json'))); P, T = R['period_d'][0], R['mid_time_bjd_tdb'][0] - 2457000; DT, LENGTHS, CAP = an.DT, an.LENGTHS, 5.        # a single dip counts for at most 5 sigma, as in the blind search

class Known:
    def __init__(self, x): self.x = x

def job(sector):
    """Filters one sector with the noise values of results.json; 'model' is the filter's answer to noise-free dips at the real times."""
    q = R['noise'][str(sector)]; p = np.log([q['fast_ppm'] / 1e3, max(q['fast_days'], .05), q['slow_ppm'] / 1e3, q['slow_days'], q['white_ppm'] / 1e3]); an.minimize = lambda *a, **k: Known(p)
    s = an.filtered(('light_curve.csv', sector)); t, y, c, good = s['light']; i = np.round((t - DT / 2) / DT).astype(int); part = an.read('light_curve.csv', sector)[3]; dip = R['official_light']['depth_ppm'][0] / 1e3 * an.transit((t - T + P / 2) % P - P / 2, P, R['planet']['distance_star_radii'], .3, .033); out = {}
    for m in LENGTHS:
        N = np.zeros(s['size'])
        for x in part:
            k = x[good[x]]; C = an.kernel(np.abs(i[k][:, None] - i[k]) * DT, p); C[np.diag_indices(len(k))] += np.exp(2 * p[4]) / c[k]; I = np.linalg.inv(C); u = I.sum(1); z = I @ (dip[k] - (u @ dip[k]) / u.sum())
            a, n = i[x[0]] - s['first'], i[x[-1]] - i[x[0]] + 1; v = np.concatenate([[0], np.cumsum(np.bincount(i[k] - i[x[0]], z, n))]); b = np.arange(n - m + 1); N[a + b + m // 2] = -(v[m:] - v[:-m])
        out[m] = np.where(s['stat'][m][1] > 0, N, 0)
    s['model'] = out; s.pop('light'); return s

def beside(S, key):
    """All dips added up, moment by moment, up to 14 hours before and after mid-dip: strongest dip and strongest bump."""
    h = np.arange(-.6, .601, DT); best = []
    for m in LENGTHS:
        v = np.zeros((2, len(h)))
        for s in S:
            N, D = (s['stat'][m][0] if key == 'light' else s['model'][m]), s['stat'][m][1]
            for n in range(-60, 60):
                j = np.round((T + n * P + h) / DT - s['first'] + m // 2 - m / 2).astype(int); g = (j >= 0) & (j < s['size']); lim = CAP * np.sqrt(D[j[g]]); v[0, g] += np.clip(N[j[g]], -lim, lim); v[1, g] += D[j[g]]
        q = v[0] / np.sqrt(np.maximum(v[1], 1e-30)); k = q.argmin(); best.append((float(-q[k]), float(24 * h[k]), float(q.max()), m / 6))
    b = max(best); return dict(bump_sigma=round(b[0], 2), hours_from_mid_dip=round(b[1], 1), length_h=round(b[3], 1), dip_sigma=round(max(x[2] for x in best), 2))

def ready(S):
    global I, U; I = np.concatenate([s['first'] + np.arange(s['size']) for s in S]); far = np.abs(((I + .5) * DT - T + P / 2) % P - P / 2) > .3; U = []
    for m in LENGTHS: N, D = (np.concatenate([s['stat'][m][k] for s in S]) for k in (0, 1)); lim = CAP * np.sqrt(D); U.append((np.clip(N, -lim, lim) * far, D * far))
    I = I - I[0]

def scan(periods):
    out = np.zeros((len(periods), 2))
    for j, p in enumerate(periods):
        n = int(np.ceil(p / DT)); key = np.minimum((((I + .5) * DT) % p / DT).astype(np.int64), n - 1)
        for N, D in U: a, d, c = np.bincount(key, N, n), np.bincount(key, D, n), np.bincount(key, D > 0, n); q = np.where(c >= 3, a / np.sqrt(np.maximum(d, 1e-30)), 0); out[j] = max(out[j, 0], q.max()), max(out[j, 1], -q.min())
    return out

if __name__ == '__main__':
    W = int(os.environ.get('JOBS', min(8, os.cpu_count() or 4)))
    with Pool(W) as pool: S = pool.map(job, an.sectors('light_curve.csv'), chunksize=1)
    ready(S); periods = np.exp(np.arange(np.log(5.), np.log(100.), (40 / 1440.) / (np.ptp(I) * DT)))
    with Pool(W, ready, (S,)) as pool: o = np.vstack(pool.map(scan, np.array_split(periods, 120), chunksize=1))
    a, b = o.argmax(0); out = dict(upside_down_beside_the_dips=dict(real_light=beside(S, 'light'), perfect_model_dips=beside(S, 'model')), dips_cut_out=dict(strongest_dip_signal=[round(float(o[a, 0]), 2), round(float(periods[a]), 3)], strongest_upside_down_signal=[round(float(o[b, 1]), 2), round(float(periods[b]), 3)]))
    json.dump(out, open(os.path.join(an.HERE, 'rebound.json'), 'w'), indent=1); print(out)
