#!/usr/bin/env python3
"""TIC 377153067: search for repeating dips at every period from 5 to 100 days, without any knowledge of the two signals. Uses light_curve.csv and the noise model of analyze.py.
The real light is searched three times: complete, without the dips of signal b, and without the dips of signal c (so each signal has to be found without the help of the other).
Controls: the same light upside down, and copies in which all TESS sectors are shifted against each other by random times, so that no real period of this length can survive.
The copies are made twice: from the complete light (if the signals are chance, their dips are part of the noise) and without the dips of both (if they are real, they are not).
usage: python3 blind_search.py [number of copies of each kind, default 40]   (about 30 minutes on 8 cores; writes blind_search.json; needs numpy and scipy)"""
import json, os, sys
from multiprocessing import Pool
import numpy as np
import analyze
from analyze import DT, HERE, LENGTHS, SIGNALS, filtered, sectors

analyze.OTHER = []                  # here nothing is cut out beforehand
COPIES = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 40; SHORT, LONG, DRIFT, CAP = 5., 100., 40 / 1440., 5.       # a single dip counts for at most 5 sigma

def ready(S):
    """All sectors in one row: step number, sector, and N and D of every length. X: complete light, light without the dips of both signals, without those of b, without those of c."""
    global I, B, X, K; K = len(S); I = np.concatenate([s['first'] + np.arange(s['size']) for s in S]); B = np.concatenate([np.full(s['size'], k) for k, s in enumerate(S)])
    b, c = (np.abs(((I + .5) * DT - T + P / 2) % P - P / 2) > .3 for P, T in (SIGNALS['b'], SIGNALS['c'])); keep = (np.ones(len(I), bool), b & c, b, c); X = [[] for _ in keep]
    for m in LENGTHS:
        N, D = (np.concatenate([s['stat'][m][k] for s in S]) for k in (0, 1)); lim = CAP * np.sqrt(D); N = np.clip(N, -lim, lim)
        for x, k in zip(X, keep): x.append((N * k, D * k))
    I = I - I[0]

def part(job):
    """Strongest dip (at least 3 repeats) at each of a run of periods: in the three versions of the real light, upside down, and in every copy of both kinds."""
    P, shift = job; L = len(LENGTHS); real, down, copy = np.zeros((3, len(P), 4)), np.zeros(len(P)), np.zeros((2, len(shift)))
    score = lambda t: np.where(t[2 * L:] >= 3, t[:L] / np.sqrt(np.maximum(t[L:2 * L], 1e-30)), 0)                                     # rows: N, D and number of dips, for every length
    for j, p in enumerate(P):
        n = int(np.ceil(p / DT)); key = np.minimum((((I + .5) * DT) % p / DT).astype(np.int64), n - 1) + n * B
        for kind, V in enumerate(X):
            A = np.empty((K, 3 * L, 2 * n), np.float32)
            for i, (N, D) in enumerate(V):
                for q, v in enumerate((N, D, D > 0)): A[:, i + q * L, :n] = np.bincount(key, v, K * n).reshape(K, n)
            A[:, :, n:] = A[:, :, :n]
            if kind != 1:
                t = A[:, :, :n].sum(0); q = score(t); i, k = np.unravel_index(q.argmax(), q.shape); real[max(kind - 1, 0), j] = q[i, k], LENGTHS[i], k * DT, 1e3 * t[i, k] / max(t[i + L, k], 1e-30)
                if kind == 0: down[j] = -q.min()
            if kind < 2:
                for c, r in enumerate(((shift % p) / DT).astype(np.int64) % n):
                    t = A[0, :, r[0]:r[0] + n].copy()
                    for k in range(1, K): t += A[k, :, r[k]:r[k] + n]
                    copy[kind, c] = max(copy[kind, c], score(t).max())
    return real, down, copy

def chance(copy, s):
    """Chance of a signal of strength s, from the strongest 30 % of the copies (their squares fall off exponentially)."""
    u = np.quantile(copy, .7); return float('%.1g' % (.3 * np.exp(-(s**2 - u**2) / (copy[copy > u]**2 - u**2).mean())))

if __name__ == '__main__':
    W = int(os.environ.get('JOBS', min(8, os.cpu_count() or 4))); os.environ.setdefault('OMP_NUM_THREADS', '1')
    with Pool(W) as pool: S = pool.map(filtered, [('light_curve.csv', s) for s in sectors('light_curve.csv')], chunksize=1)
    ready(S); span = np.ptp(I) * DT; P = np.exp(np.arange(np.log(SHORT), np.log(LONG), DRIFT / span)); shift = np.random.default_rng(377153067).uniform(0, 1000, (COPIES, len(S))); jobs = [(p, shift) for p in np.array_split(P, 400)]; print(len(P), 'periods', flush=True); out = []
    with Pool(W, ready, (S,)) as pool:
        for k, o in enumerate(pool.imap(part, jobs)):
            out.append(o)
            if k % 40 == 39: print(k + 1, 'of', len(jobs), 'so far: real %.2f, copies up to %.2f' % (max(v[0][0, :, 0].max() for v in out), max(v[2].max() for v in out)), flush=True)
    real = np.concatenate([o[0] for o in out], 1); down = np.concatenate([o[1] for o in out]); copy, cut = np.sort(np.max([o[2] for o in out], 0))
    def top(v):
        best = []
        for k in np.argsort(-v[:, 0]):
            if all(abs(P[k] / b[1] - 1) > .003 for b in best): best.append([round(float(v[k, 0]), 2), round(float(P[k]), 4), round(v[k, 1] / 6, 1), round(float(v[k, 3]))])
            if len(best) == 6: break
        return [dict(zip(('sigma', 'period_d', 'length_h', 'depth_ppm'), b)) for b in best]
    al, no_b, no_c = (top(v) for v in real); found = dict(b=no_c[0], c=no_b[0])
    R = dict(periods_searched=len(P), range_days=[SHORT, LONG], strongest=al, strongest_without_the_dips_of_c=no_c, strongest_without_the_dips_of_b=no_b, upside_down_strongest=round(float(down.max()), 2), upside_down_period_d=round(float(P[down.argmax()]), 3),
             copies=COPIES, copies_strongest=[round(float(v), 2) for v in copy], copies_without_dips_strongest=[round(float(v), 2) for v in cut],
             signals={k: dict(v, copies_as_strong=int((copy >= v['sigma']).sum()), copies_without_dips_as_strong=int((cut >= v['sigma']).sum()), chance_extrapolated=chance(copy, v['sigma']), chance_extrapolated_without_dips=chance(cut, v['sigma'])) for k, v in found.items()})
    json.dump(R, open(os.path.join(HERE, 'blind_search.json'), 'w'), indent=1); print(R['signals'], 'complete light:', al[:3], 'upside down %.2f (%.3f d) | copies: median %.2f, largest %.2f | without the dips: median %.2f, largest %.2f' % (down.max(), P[down.argmax()], np.median(copy), copy[-1], np.median(cut), cut[-1]))
