#!/usr/bin/env python3
"""TIC 116158958: do the dips of 2024 keep strict time?   usage: SIGNAL=c python3 delays.py   (also b; writes delays_c.json; needs numpy and scipy; some minutes)
The clock is that of analyze.py (results_c.json). The light of 2024 (sectors 79 and 80) is then measured not only at the strict times but also at all times up to 14 hours earlier or later, with the same delay for all dips, in the official light and in our light from the raw images. The same is given for each dip by itself.
How often chance does this is counted in the same light: the whole set of dips is moved to other parts of the orbit (at least 20 hours from the real place and from the dips of the other signals), and the best strength within +-14 hours is taken there as well."""
import csv, json, os, pickle
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '1')
from multiprocessing import Pool
import numpy as np, analyze as a
HERE, K = a.HERE, a.WHICH; YEARS = {'2024': (79, 80)}; H = np.arange(-14, 14.01, .25)

def dips(S, P, T, x):
    """N and D of every dip, x hours after the strict time."""
    return [(w[3], w[4]['sector'], *(float(v) for v in a.amplitude([w], lambda q: a.transit(q, a.P0, a.SHAPE, .3, a.SIZE)))) for w in a.windows(S, P, T + x / 24)]

if __name__ == '__main__':
    R = json.load(open(os.path.join(HERE, 'results_%s.json' % K))); P, T = R['period_d'][0], R['mid_time_bjd_tdb'][0] - 2457000; out = {}
    names = {'official light': ('light_curve.csv',), 'raw-image light': ('light_curve_pixels.csv',)}; jobs = [(n, s) for v in names.values() for n in v for s in a.sectors(n) if s in YEARS['2024']]; f = os.path.join(HERE, 'delays_noise_%s.pkl' % K)
    if os.path.exists(f): F = pickle.load(open(f, 'rb'))
    else:
        with Pool(int(os.environ.get('JOBS', min(8, os.cpu_count() or 4)))) as pool: F = pool.map(a.filtered, jobs, chunksize=1)
        pickle.dump(F, open(f, 'wb'))
    for light, files in names.items():
        S = [s for s, j in zip(F, jobs) if j[0] in files]; g = [dips(S, P, T, x) for x in H]; out[light] = {}
        for year, sec in YEARS.items():
            z = [(sum(v[2] for v in t if v[1] in sec), sum(v[3] for v in t if v[1] in sec)) for t in g]; q = np.array([n / d**.5 if d > 0 else 0 for n, d in z]); i, o = int(q.argmax()), len(H) // 2; near = np.where(q > q[i] - .5)[0]
            one = {}
            for c in sorted({v[0] for t in g for v in t if v[1] in sec}):
                y = [next(((v[2] / v[3]**.5, 1e3 * v[2] / v[3]) for v in t if v[0] == c and v[3] > 0), (np.nan, np.nan)) for t in g]; k = int(np.nanargmax([v[0] for v in y])); one[str(int(c))] = dict(strict_btjd=round(T + c * P, 3), sigma_at_strict_time=None if np.isnan(y[o][0]) else round(y[o][0], 1), best_sigma=round(y[k][0], 1), hours_late=float(H[k]), depth_ppm=round(y[k][1]), sigma_at_the_years_delay=None if np.isnan(y[i][0]) else round(y[i][0], 1))
            out[light][year] = dict(strict_sigma=round(float(q[o]), 2), strict_depth_ppm=[round(1e3 * z[o][0] / z[o][1]), round(1e3 / z[o][1]**.5)] if z[o][1] else None, best_sigma=round(float(q[i]), 2), hours_late=float(H[i]), hours_late_range=[float(H[near[0]]), float(H[near[-1]])], depth_ppm=[round(1e3 * z[i][0] / z[i][1]), round(1e3 / z[i][1]**.5)], dips=one)
        L = [s for s in S if s['sector'] > 53]; other = []
        for m in np.arange(20, P * 24 - 20, 7.):
            if min(abs((T + m / 24 - t + p / 2) % p - p / 2) for p, t in [(P, T)]) * 24 < 20: continue
            q = [(sum(v[2] for v in t), sum(v[3] for v in t)) for t in (dips(L, P, T, m + x) for x in H[::2])]; other.append(round(float(max(n / d**.5 if d > 0 else 0 for n, d in q)), 2))
        out[light]['2024 elsewhere in the orbit, best of +-14 h'] = sorted(other)[::-1]; print(K, light, json.dumps(out[light])[:3000], flush=True)
    json.dump(out, open(os.path.join(HERE, 'delays_%s.json' % K), 'w'), indent=1)
