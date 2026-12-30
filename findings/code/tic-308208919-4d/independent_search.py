"""Blind search for repeating dips of TIC 308208919, without any starting period, in the light curves of independent_check.py (run that first).
usage: python3 independent_search.py <number of scrambled copies> [processor threads, default 4] [number of the first copy, default 0]; writes independent_search.json
Images are averaged to 10 minutes. Periods 0.35 to 13.5 days, dips of 0.47 hours, at least 6 dips. The strength leaves out the strongest single dip, so one glitch cannot make a signal; single averages count for at most 4 sigma. The folded light is binned in quarters of a dip, so a dip is never missed by more than an eighth of its length.
Controls: the light curve upside down, and copies in which every sector is cut into pieces of 0.7 to 1.3 days that are put back in random order."""
import sys, json, time, numpy as np, numba as nb
Z = np.load("independent_light.npz"); N = int(sys.argv[1]); FIRST = int(sys.argv[3]) if len(sys.argv) > 3 else 0; nb.set_num_threads(int(sys.argv[2]) if len(sys.argv) > 2 else 4); LONG = .47 / 24; L = []; START = time.time()
for s in sorted(int(k[1:]) for k in Z.files if k[0] == "t"):
    t, y = Z[f"t{s}"], Z[f"y{s}"]; i = np.unique(np.floor(t * 144).astype(int), return_inverse=True)[1]; c = np.bincount(i); k = c >= .5 * np.median(c); L.append(((np.bincount(i, t) / c)[k], (np.bincount(i, y) / c)[k], (float(Z[f"s{s}"]) / np.sqrt(c))[k]))
@nb.njit(parallel=True, fastmath=True)
def scan(t, v, w, f0, df, nf, long):      # strongest row of four quarter-dip bins for every trial frequency
    S, K = np.zeros(nf), np.zeros(nf, np.int64)
    for b in nb.prange((nf + 255) // 256):
        A, W = np.zeros(4096), np.zeros(4096)
        for j in range(b * 256, min(nf, b * 256 + 256)):
            f = f0 + j * df; n = int(round(1 / f / (long / 4))); A[:n] = 0; W[:n] = 0
            for i in range(len(t)):
                x = t[i] * f; k = min(int((x - np.floor(x)) * n), n - 1); A[k] += v[i]; W[k] += w[i]
            a, c = A[n - 3] + A[n - 2] + A[n - 1], W[n - 3] + W[n - 2] + W[n - 1]
            for k in range(n):      # bins k-3 to k, centre at (k-1)/n
                a += A[k]; c += W[k]
                if c > 0:
                    q = a / np.sqrt(c)
                    if q > S[j]: S[j] = q; K[j] = k
                m = k - 3 if k > 2 else k - 3 + n; a -= A[m]; c -= W[m]
    return S, K
def scramble(g):
    out = []
    for t, y, e in L:
        cut, x = [0], t[0]
        while x < t[-1]: x += g.uniform(.7, 1.3); cut.append(np.searchsorted(t, x))
        piece = [np.arange(a, b) for a, b in zip(cut[:-1], cut[1:]) if b > a]; o = np.concatenate([piece[j] for j in g.permutation(len(piece))]); out.append((t, y[o], e[o]))
    return out
def search(D):
    t, y, e = (np.concatenate([d[k] for d in D]) for k in range(3)); y = np.clip(y, -4 * e, 4 * e); t = t - t.mean(); w, v = 1 / e**2, -y / e**2; df = LONG / 3 / np.ptp(t); f0 = 1 / 13.5; n = int((1 / .35 - f0) / df); S, K = scan(t, v, w, f0, df, n, LONG); R = []
    for j in np.argsort(-S)[:400]:      # exact strength of the 400 best, without the strongest dip
        P = 1 / (f0 + j * df); c = (K[j] - 1) / round(P / (LONG / 4)); m = np.abs((t / P - c + .5) % 1 - .5) * P < LONG / 2; u, i = np.unique(np.round(t / P - c)[m], return_inverse=True)
        if len(u) < 6: continue
        A, C = np.bincount(i, v[m]), np.bincount(i, w[m]); x = np.argmax(A / np.sqrt(C)); R.append((float((A.sum() - A[x]) / np.sqrt(C.sum() - C[x])), float(P), len(u)))
    R.sort(reverse=True); second = next((r for r in R if min(abs(r[1] / R[0][1] * q - 1) for q in (.5, 1, 2, 1 / 3, 3)) > .001), None); return R[0], second
(a, b), u = search(L), search([(t, -y, e) for t, y, e in L])[0]; out = dict(strongest=dict(strength=round(a[0], 2), period_days=round(a[1], 5), dips=a[2]), next_other_period=dict(strength=round(b[0], 2), period_days=round(b[1], 4)) if b else None, upside_down=dict(strength=round(u[0], 2), period_days=round(u[1], 4)), scrambled_copies=[]); print(out, round(time.time() - START), "s", flush=True)
for i in range(FIRST, FIRST + N):
    r = search(scramble(np.random.default_rng(1000 + i)))[0]; out["scrambled_copies"].append([round(r[0], 2), round(r[1], 4)]); json.dump(out, open("independent_search.json", "w"), indent=1)
    if i % 5 == 4: print(len(out["scrambled_copies"]), "copies, strongest", max(x[0] for x in out["scrambled_copies"]), "median", np.median([x[0] for x in out["scrambled_copies"]]), round(time.time() - START), "s", flush=True)
