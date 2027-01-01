#!/usr/bin/env python3
"""TIC 116158958: does one half of the light predict the dips of the other half?   usage: SIGNAL=b python3 halves.py   (also c; writes halves_b.json; needs numpy and scipy; some minutes)
Halves: sectors 25, 26 and 40 (2020 and 2021) against sectors 52, 53, 79 and 80 (2022 and 2024). Each half is searched on its own for the strongest period between 3 and 100 days, with the rules of blind_search.py and nothing known from the other half.
The clock (period and mid-time) is then fitted to the dips of that half alone, and the light of the other half is measured exactly at the moments that this clock predicts. Both directions are done and both are given."""
import json, os, pickle
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(v, '1')
from multiprocessing import Pool
import numpy as np, analyze as a
DT, HERE, K = a.DT, a.HERE, a.WHICH; TRUE, MID = a.P0, a.T0; CAP, DRIFT = 5., 40 / 1440

def strongest(job):
    """Strongest signal (at least 3 dips, a dip counts for at most 5 sigma) at each of a run of periods: strength, period, mid-time, length."""
    I, X, P = job; best = (0.,)
    for p in P:
        n = int(np.ceil(p / DT)); key = np.minimum(((I + .5) * DT % p / DT).astype(np.int64), n - 1)
        for m, (N, D) in X.items():
            d = np.bincount(key, D, n); s = np.where(np.bincount(key, D > 0, n) >= 3, np.bincount(key, N, n) / np.sqrt(np.maximum(d, 1e-30)), 0); k = int(s.argmax())
            if s[k] > best[0]: best = (float(s[k]), float(p), (k + .5) * DT, m)
    return best

def half(S, pool):
    I = np.concatenate([s['first'] + np.arange(s['size']) for s in S]); X = {}
    for m in a.LENGTHS: N, D = (np.concatenate([s['stat'][m][k] for s in S]) for k in (0, 1)); c = CAP * np.sqrt(D); X[m] = np.clip(N, -c, c), D
    P = np.exp(np.arange(np.log(3.), np.log(100.), DRIFT / (np.ptp(I) * DT))); return max(pool.imap_unordered(strongest, [(I, X, P[k::48]) for k in range(48)])) + (len(P),)

if __name__ == '__main__':
    f = os.path.join(HERE, 'blind_noise_%s.pkl' % K); W = int(os.environ.get('JOBS', min(8, os.cpu_count() or 4))); R = {}
    with Pool(W) as pool:
        S = pickle.load(open(f, 'rb'))[1] if os.path.exists(f) else pool.map(a.filtered, [(n, s) for n in ('light_curve.csv',) for s in a.sectors(n)], chunksize=1)
        old, new = [s for s in S if s['sector'] <= 40], [s for s in S if s['sector'] > 40]
        for name, A, B in (('older half predicts newer', old, new), ('newer half predicts older', new, old)):
            s, P, T, m, n = half(A, pool); off = (T - MID + TRUE / 2) % TRUE - TRUE / 2; same = abs(P / TRUE - 1) < .003; r = dict(periods_searched=n, strongest_signal=dict(sigma=round(s, 2), period_d=round(P, 4), length_h=round(m / 6, 1)), it_is_this_signal=bool(same))
            if same:
                t0 = np.mean([v['light'][0].mean() for v in A]); a.P0, a.T0 = P, T + round((t0 - T) / P) * P; E = a.windows(A, a.P0, a.T0); dt, dP, e, cov = a.clock(E); P, T = a.P0 + dP, a.T0 + dt; L = a.windows(B, P, T)
                z = lambda h: (lambda N, D: [round(float(N / D**.5), 2), round(float(1e3 * N / D)), round(float(1e3 / D**.5))])(*a.amplitude(L, lambda v: a.transit(v, TRUE, a.SHAPE, .3, a.SIZE), h)); g = [(z(h / 1440)[0], h) for h in range(-180, 181, 5)]
                ph = np.arange(.25, P - .25, 1 / 24); o = np.array([(lambda N, D: N / D**.5 if D > 0 else 0)(*a.amplitude(a.windows(B, P, T + x), lambda v: a.transit(v, TRUE, a.SHAPE, .3, a.SIZE))) for x in ph])
                r.update(dips_used=len(E), period_d=[round(P, 5), round(float(e[1]), 5)], dips_predicted=len(L), error_of_predicted_times_minutes=sorted({round(1440 * float(np.sqrt(e[0]**2 + 2 * w[3] * cov + (w[3] * e[1])**2))) for w in L}), at_predicted_times_sigma_depth_error=z(0.), best_sigma_and_minutes_late=list(max(g)), other_phases_strongest_sigma=round(float(o.max()), 2), other_phases_as_strong=round(float((o >= z(0.)[0]).mean()), 3))
            R[name] = r; print(K, name, r, flush=True)
    json.dump(R, open(os.path.join(HERE, 'halves_%s.json' % K), 'w'), indent=1)
