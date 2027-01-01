#!/usr/bin/env python3
"""TIC 116158958: how often would the star's own noise line up by chance as strongly as the real signal, also when the signal is a sum of many weak dips?
40 copies with shifted sectors (blind_search.py) cannot show a chance of one in a million. Here the rare strong cases are made on purpose and counted with their true weight (importance sampling):
for one period and one length the shifts of the sectors are drawn so that dips tend to fall together, and every draw counts by how much more often it was drawn than it would happen by itself.
Neighbouring periods, moments and lengths that pass together count once: every draw is divided by the number of places around it that pass too (Naiman & Priebe 2001). Only a small surrounding is looked at, so the
result can only be too high. All statistics are those of blind_search.py: the same light, noise, lengths, periods (a random sample of them), at least 3 dips, no dip counts for more than 5 sigma.
Check: for lower strengths the same calculation must predict how many of the ordinary copies get that strong.
usage: first SIGNAL=b python3 blind_search_gpu.py (leaves blind_noise_b.pkl), then SIGNAL=b python3 chance.py <strength> [sampled periods, 300; half as many again near multiples of the real period] [draws, 60] [dips|nodips] [processes] [shortest and longest period, days; else the range of blind_search.py]          needs numpy"""
import json, os, pickle, sys, time
from multiprocessing import Pool
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[v] = '1'
import numpy as np
import blind_search as b
DT, LN = b.DT, b.LENGTHS; L = len(LN); NEAR, WIDE = 6, 30                    # surrounding: 6 steps in period and 30 steps of 10 minutes to both sides

def start(kind, short, long):
    global S, X, H, GRID; S = pickle.load(open(os.path.join(b.HERE, 'blind_noise_%s.pkl' % b.WHICH), 'rb'))[1]; b.ready(S); X = b.V if kind == 'dips' else b.U; H = b.DRIFT / (np.ptp(b.I) * DT); GRID = np.exp(np.arange(np.log(short), np.log(long), H))

def fold(p):
    """N, D and number of dips of every sector, length and moment of the period."""
    n = int(np.ceil(p / DT)); key = np.minimum((((b.I + .5) * DT) % p / DT).astype(np.int64), n - 1) + n * b.B; return n, np.stack([[np.bincount(key, v, b.K * n).reshape(b.K, n) for v in (N, D, D > 0)] for N, D in X])          # length, (N, D, count), sector, moment

def one(job):
    """Expected number of separate chance signals of strength >= s at this one period, for every length."""
    p, s, draws, seed = job; rng = np.random.default_rng(seed); K = b.K; n, A = fold(p); near = None; res = np.zeros(L); used = 0
    for l in range(L):
        N, D = A[l, 0], A[l, 1]; mean = D.mean(1).sum(); Q = []
        for part in (.35, .7, 1.05):                                                                          # three ways to be strong: few dips, or many
            c = (part * mean)**.5; g = N - s * D / (2 * c); goal = s * c / 2; lo, hi = 0., 60. / max(np.abs(g).max(), 1e-9)
            def tilt(q): e = q * g; m = e.max(1, keepdims=True); w = np.exp(e - m); z = w.sum(1, keepdims=True); return w / z, float((m[:, 0] + np.log(z[:, 0] / n)).sum())
            for _ in range(40):
                q = (lo + hi) / 2; w, _z = tilt(q)
                if (w * g).sum() < goal: lo = q
                else: hi = q
            w, lz = tilt(hi); Q.append((hi, g, w, lz))
        J = []
        for q, g, w, lz in Q: J.append(np.stack([np.searchsorted(np.cumsum(w[k]) / w[k].sum(), rng.random(draws)).clip(0, n - 1) for k in range(K)], 1))
        J = np.concatenate(J); row = np.arange(K); m = len(J); nn, dd, cc = (A[l, i][row, J].sum(1) for i in range(3)); ok = (cc >= 3) & (nn >= s * np.sqrt(np.maximum(dd, 1e-30)))
        if not ok.any(): continue
        lr = np.logaddexp.reduce([q * g[row, J].sum(1) - lz for q, g, w, lz in Q], axis=0) - np.log(len(Q)); weight = np.exp(-lr[ok]); J = J[ok]
        if near is None: near = [(pp, *fold(pp)) for pp in p * np.exp(H * np.arange(-NEAR, NEAR + 1))]
        big = np.floor((1000 - J * DT) / p).clip(1); sh = (J + rng.random(J.shape)) * DT + p * np.floor(rng.random(J.shape) * big); M = np.zeros(len(J)); x = np.arange(-WIDE, WIDE + 1)
        for pp, n2, A2 in near:
            r = (((sh % pp) / DT).astype(np.int64)[:, :, None] + x) % n2; t = A2[:, :, row[None, :, None], r].sum(3); M += ((t[:, 2] >= 3) & (t[:, 0] >= s * np.sqrt(np.maximum(t[:, 1], 1e-30)))).sum((0, 2))
        res[l] = n * (weight / np.maximum(M, 1)).sum() / m
    return res

if __name__ == '__main__':
    s = float(sys.argv[1]); R = int(sys.argv[2]) if len(sys.argv) > 2 else 300; draws = int(sys.argv[3]) if len(sys.argv) > 3 else 60; kind = sys.argv[4] if len(sys.argv) > 4 else 'dips'; W = int(sys.argv[5]) if len(sys.argv) > 5 else 4; RANGE = [float(v) for v in sys.argv[6:8]] if len(sys.argv) > 7 else [b.SHORT, b.LONG]; t = time.time(); start(kind, *RANGE); rng = np.random.default_rng(1)
    own = np.zeros(len(GRID), bool)                                                                            # periods close to 1, 1.5, 2, 3 ... times the real one, where the real dips can help each other: sampled apart
    for q in (1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10): own |= np.abs(np.log(GRID / b.PERIOD / q)) < .002
    parts = [np.where(~own)[0], np.where(own)[0]]; take = [R, R // 2]; k = [p[np.minimum(((np.arange(r) + rng.random(r)) * len(p) / r).astype(int), len(p) - 1)] for p, r in zip(parts, take)]          # one period at random out of each of many equal parts of both lists
    with Pool(W, start, (kind, *RANGE)) as pool: y = np.array(pool.map(one, [(GRID[j], s, draws, int(j)) for j in np.concatenate(k)], chunksize=4))
    z = [y[:R].sum(1) * len(parts[0]), y[R:].sum(1) * len(parts[1])]; mu = z[0].mean() + z[1].mean(); boot = sum(np.array([rng.choice(v, len(v)).mean() for _ in range(4000)]) for v in z); up = float(np.quantile(boot, .95)); c = np.concatenate([v / len(v) for v in z])
    q = dict(strength=s, range_days=RANGE, light='with the dips' if kind == 'dips' else 'without the dips', periods_sampled=len(c), near_multiples_of_the_real_period=float('%.3g' % z[1].mean()), draws=3 * draws, expected_chance_signals_per_star=float('%.3g' % mu), upper_95=float('%.3g' % up), expected_in_61798_stars=float('%.3g' % (61798 * mu)), upper_95_in_61798_stars=float('%.3g' % (61798 * up)), share_of_strongest_period=round(float(c.max() / c.sum()), 3) if c.sum() else 0, seconds=round(time.time() - t))
    f = os.path.join(b.HERE, 'chance_%s.json' % b.WHICH); a = json.load(open(f)) if os.path.exists(f) else []; a = [v for v in a if (v['strength'], v['light'], v['range_days']) != (q['strength'], q['light'], q['range_days'])] + [q]; json.dump(a, open(f, 'w'), indent=1); print(json.dumps(q), flush=True)
