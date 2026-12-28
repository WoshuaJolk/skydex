"""Search of photons.csv for an eclipse at any period from 0.85 to 30 h, without the star, and the same search on copies with shuffled weights. blind.py [copies, default 10]. -> blind.json
Periods within 0.6 percent of simple multiples of the spacecraft's 95.4-minute orbit or of the day are skipped, because the exposure repeats there."""
import csv, json, os, sys, time
from math import gcd
import numba as nb, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); p = np.array([[float(r['mjd_tdb']), float(r['weight'])] for r in csv.DictReader(open(os.path.join(HERE, 'photons.csv')))]); p = p[p[:, 1] > .08]
t, w = p[:, 0] - p[0, 0], p[:, 1]; span = t[-1]; N = 50; f0, df = 24 / 30, .1 / span; n = int((24 / .85 - f0) / df)
@nb.njit(parallel=True, fastmath=True)
def search(t, l, w, f0, df, n, N, base):
    out = np.empty(n, np.float32); B = 4096
    for block in nb.prange((n + B - 1) // B):
        a, u = np.empty(2 * N + 1), np.empty(2 * N + 1); x, y = np.empty(N), np.empty(N)
        for k in range(block * B, min(n, (block + 1) * B)):
            f = f0 + k * df; x[:] = 0; y[:] = 0
            for i in range(len(t)): q = t[i] * f; j = int((q - np.floor(q)) * N); j = 0 if j >= N else j; x[j] += l[i]; y[j] += w[i]
            a[0] = u[0] = 0; best = -1e9
            for j in range(2 * N): a[j + 1] = a[j] + x[j % N]; u[j + 1] = u[j] + y[j % N]
            for h in range(1, 6):                            # widths of 0.02 to 0.10 of the period
                for j in range(N): best = max(best, a[j + h] - a[j] + base[h - 1] - h / (N - h) * (u[j + h] - u[j]))
            out[k] = best
    return out
def skipped(P): return any(gcd(a, b) == 1 and abs(P / (1.5905 * a / b) - 1) < .006 for a in (1, 2, 3, 4, 5, 6, 8, 10, 12, 16) for b in (1, 2, 3)) or any(abs(P / (x * a / b) - 1) < .006 for x in (24, 23.934) for a in (1, 2, 3, 4, 5) for b in (1, 2, 3, 4, 5, 6, 8))
def fine(f, w, l, L):
    """best score near one frequency with unbinned photons"""
    best = (-1e9, 0, 0); c = np.arange(0, 1, .002)
    for g in f + np.arange(-12, 13) * .01 / span:
        q = (t * g) % 1; o = np.argsort(q); q = np.r_[q[o], q[o] + 1]; A, U = np.r_[0, np.cumsum(np.r_[l[o], l[o]])], None; i = np.searchsorted(q, c)
        for h, lh in L: B = np.r_[0, np.cumsum(np.r_[lh[o], lh[o]])]; j = np.searchsorted(q, c + h); y = A[j] - A[i] + lh.sum() - B[j] + B[i]; best = max(best, (y.max(), 24 / g, h))
    return best
def run(w):
    l = np.log1p(-w); base = np.array([np.log1p(w * h / (N - h)).sum() for h in range(1, 6)]); s = search(t, l, w, f0, df, n, N, base); L = [(h, np.log1p(w * h / (1 - h))) for h in np.arange(.02, .121, .006)]; top = []
    for k in np.argsort(-s)[:60000]:
        f = f0 + k * df
        if not skipped(24 / f) and all(abs(f - g) * span > 1.5 for g in top): top.append(f)
        if len(top) == 12: break
    return sorted((fine(f, w, l, L) for f in top), reverse=True)[:3]
if __name__ == '__main__':
    a = time.time(); r = run(w); line = lambda r: ', '.join(f'{x[1]:.5f} h score {x[0]:.1f}' for x in r); print(f'{len(t)} photons, {n} trial periods. Best: {line(r)}   ({time.time() - a:.0f} s)', flush=True); rng = np.random.default_rng(3); m = []
    for k in range(int(sys.argv[1]) if len(sys.argv) > 1 else 10): s = run(rng.permutation(w)); m.append(s[0][0]); print(f'shuffled copy {k + 1}: {line(s[:1])}', flush=True)
    json.dump({'photons': len(t), 'trial periods': n, 'best three (hours, score)': [[round(x[1], 5), round(x[0], 1)] for x in r], 'highest score of each shuffled copy': [round(x, 1) for x in m]}, open(os.path.join(HERE, 'blind.json'), 'w'), indent=1)
