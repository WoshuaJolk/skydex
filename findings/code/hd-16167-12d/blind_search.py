#!/usr/bin/env python3
"""HD 16167: search for repeating dips at every period from 5 to 100 days, without any knowledge of the 12.4-day signal. Uses light_curve.csv (sectors 97 and 104 to 107: light_curve_pixels.csv) and the noise model of analyze.py.
Controls: the same light upside down, and copies in which all TESS sectors are shifted against each other by random times, so that no real period of this length can survive.
The copies are made twice: from the complete light (if the signal is chance, its dips are part of the noise) and without the dips (if it is real, they are not).
usage: python3 blind_search.py [number of copies of each kind, default 40]   (about 20 minutes on 8 cores; writes blind_search.json; needs numpy and scipy)"""
import json, os, sys
from multiprocessing import Pool
import numpy as np
from analyze import DT, HERE, LENGTHS, filtered, sectors

COPIES = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 40; SHORT, LONG, DRIFT, CAP = 5., 100., 40 / 1440., 5.       # a single dip counts for at most 5 sigma
PERIOD, MID = 12.42104, 2461201.1917       # used only to cut the dips out of the second kind of copies

def ready(S):
    """All sectors in one row: step number, sector, and N and D of every length; V with all moments, U without the dips."""
    global I, B, V, U, K; K = len(S); I = np.concatenate([s['first'] + np.arange(s['size']) for s in S]); B = np.concatenate([np.full(s['size'], k) for k, s in enumerate(S)]); V, U = [], []
    far = np.abs(((I + .5) * DT + 2457000 - MID + PERIOD / 2) % PERIOD - PERIOD / 2) > .3
    for m in LENGTHS: N, D = (np.concatenate([s['stat'][m][k] for s in S]) for k in (0, 1)); lim = CAP * np.sqrt(D); N = np.clip(N, -lim, lim); V.append((N, D)); U.append((N * far, D * far))
    I = I - I[0]

def part(job):
    """Strongest dip (at least 3 repeats) at each of a run of periods: in the real light, upside down, and in every copy of both kinds."""
    P, shift = job; real, down, copy, L = [], np.zeros(len(P)), np.zeros((2, len(shift))), len(LENGTHS)
    score = lambda t: np.where(t[2 * L:] >= 3, t[:L] / np.sqrt(np.maximum(t[L:2 * L], 1e-30)), 0)                                     # rows: N, D and number of dips, for every length
    for j, p in enumerate(P):
        n = int(np.ceil(p / DT)); key = np.minimum((((I + .5) * DT) % p / DT).astype(np.int64), n - 1) + n * B
        for kind, X in enumerate((V, U)):
            A = np.empty((K, 3 * L, 2 * n), np.float32)
            for i, (N, D) in enumerate(X):
                for q, v in enumerate((N, D, D > 0)): A[:, i + q * L, :n] = np.bincount(key, v, K * n).reshape(K, n)
            A[:, :, n:] = A[:, :, :n]
            if kind == 0: t = A[:, :, :n].sum(0); q = score(t); i, k = np.unravel_index(q.argmax(), q.shape); down[j] = -q.min(); real.append((q[i, k], LENGTHS[i], k * DT, 1e3 * t[i, k] / max(t[i + L, k], 1e-30)))
            for c, r in enumerate(((shift % p) / DT).astype(np.int64) % n):
                t = A[0, :, r[0]:r[0] + n].copy()
                for k in range(1, K): t += A[k, :, r[k]:r[k] + n]
                copy[kind, c] = max(copy[kind, c], score(t).max())
    return np.array(real), down, copy

def chance(copy, s):
    """Chance of a signal of strength s, from the strongest 30 % of the copies (their squares fall off exponentially)."""
    u = np.quantile(copy, .7); return float('%.1g' % (.3 * np.exp(-(s**2 - u**2) / (copy[copy > u]**2 - u**2).mean())))

if __name__ == '__main__':
    W = int(os.environ.get('JOBS', min(8, os.cpu_count() or 4))); os.environ.setdefault('OMP_NUM_THREADS', '1')
    with Pool(W) as pool: S = pool.map(filtered, [('light_curve.csv', s) for s in sectors('light_curve.csv')] + [('light_curve_pixels.csv', s) for s in sectors('light_curve_pixels.csv') if s not in sectors('light_curve.csv')], chunksize=1)
    ready(S); span = np.ptp(I) * DT; P = np.exp(np.arange(np.log(SHORT), np.log(LONG), DRIFT / span)); shift = np.random.default_rng(91595821).uniform(0, 1000, (COPIES, len(S))); jobs = [(p, shift) for p in np.array_split(P, 400)]; print(len(P), 'periods', flush=True); out = []
    with Pool(W, ready, (S,)) as pool:
        for k, o in enumerate(pool.imap(part, jobs)):
            out.append(o)
            if k % 40 == 39: print(k + 1, 'of', len(jobs), 'so far: real %.2f, copies up to %.2f' % (max(v[0][:, 0].max() for v in out), max(v[2].max() for v in out)), flush=True)
    real = np.vstack([o[0] for o in out]); down = np.concatenate([o[1] for o in out]); copy, cut = np.sort(np.max([o[2] for o in out], 0)); best = []
    for k in np.argsort(-real[:, 0]):
        if all(abs(P[k] / b[1] - 1) > .003 for b in best): best.append([round(float(real[k, 0]), 2), round(float(P[k]), 4), round(real[k, 1] / 6, 1), round(float(real[k, 3]))])
        if len(best) == 6: break
    s = best[0][0]
    R = dict(periods_searched=len(P), range_days=[SHORT, LONG], strongest=[dict(zip(('sigma', 'period_d', 'length_h', 'depth_ppm'), b)) for b in best], upside_down_strongest=round(float(down.max()), 2), upside_down_period_d=round(float(P[down.argmax()]), 3),
             copies=COPIES, copies_strongest=[round(float(v), 2) for v in copy], copies_as_strong_as_real=int((copy >= s).sum()), chance_extrapolated=chance(copy, s),
             copies_without_dips_strongest=[round(float(v), 2) for v in cut], copies_without_dips_as_strong_as_real=int((cut >= s).sum()), chance_extrapolated_without_dips=chance(cut, s))
    json.dump(R, open(os.path.join(HERE, 'blind_search.json'), 'w'), indent=1); print({k: v for k, v in R.items() if 'strongest' not in k or k == 'strongest'}, 'upside down %.2f | copies: median %.2f, largest %.2f | without the dips: median %.2f, largest %.2f' % (down.max(), np.median(copy), copy[-1], np.median(cut), cut[-1]))
