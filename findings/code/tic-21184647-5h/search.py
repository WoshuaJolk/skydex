"""Blind search for planets with a year of 3.4 to 10 hours in the light_curve_sNNN.csv files, with no starting value, and the same search on shuffled copies. Needs numba.
usage: python3 search.py [number of shuffles, default 0] [seed] [light_curve or official]      writes search.json, and search_shuffles_<seed>.csv when shuffles are asked for; with "official" it reads the TESS-SPOC light curves instead and writes search_official.json and search_official_shuffles_<seed>.csv
Dips of 12 to 28 minutes. Strength = depth / error with the best sector left out (scaled back to all sectors), so that one bad sector cannot make a signal.
Shuffle: every sector is cut into pieces of 0.7 to 1.7 days that are put back in random order. Noise and glitches stay, a dip that repeats over the years is destroyed. One search takes a few seconds."""
import sys, json, glob, numpy as np, pandas as pd, numba as nb
WHICH = sys.argv[3] if len(sys.argv) > 3 else "light_curve"; NAME = "search" if WHICH == "light_curve" else "search_official"; L = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(WHICH + "_s*.csv"))], ignore_index=True); T0 = L.bjd_tdb.min(); BIN = 4 / 1440; LEN = np.array([3, 4, 5, 7]); FMIN, FMAX = 2.4, 7.06      # bins of 4 minutes; dip lengths in bins; dips per day
S = [(g.bjd_tdb.values - T0, g.flux.values - 1, 1 / g.error.values**2) for _, g in L.groupby("sector")]
@nb.njit(fastmath=True, error_model="numpy")
def scan(t, w, wy, sec, tm, F, C, out):
    """strength squared, place and length of the best box-shaped dip at every frequency. For speed every sector is folded once for C neighbouring frequencies; within a sector they differ by far less than a dip. The folded sectors are then added with the shift that each frequency asks for."""
    W = w.sum(); K = len(tm); a = np.zeros((K, 200)); y = np.zeros((K, 200)); A = np.zeros(210); Y = np.zeros(210); p = np.zeros(200); q = np.zeros(200)
    for k0 in range(0, len(F), C):
        fc = F[min(k0 + C // 2, len(F) - 1)]; B = int(1 / fc / BIN); a[:] = 0; y[:] = 0
        for i in range(len(t)): x = (t[i] - tm[sec[i]]) * fc; j = min(B - 1, int((x - np.floor(x)) * B)); a[sec[i], j] += w[i]; y[sec[i], j] += wy[i]
        for k in range(k0, min(k0 + C, len(F))):
            f = F[k]; p[:B] = 0; q[:B] = 0
            for s in range(K):
                x = tm[s] * f; n = int((x - np.floor(x)) * B + .5) % B
                for j in range(B): i = j + n; i = i - B if i >= B else i; p[i] += a[s, j]; q[i] += y[s, j]
            for j in range(B + 7): i = j if j < B else j - B; A[j + 1] = A[j] + p[i]; Y[j + 1] = Y[j] - q[i]
            best = 0.; at = 0; ln = 3
            for m in LEN:
                for j in range(B):
                    u = A[j + m] - A[j]; v = Y[j + m] - Y[j]
                    if v > 0 and u > 0:
                        z = v * v / (u * (1 - u / W))
                        if z > best: best = z; at = j; ln = m
            out[k, 0] = best; out[k, 1] = ((at + .5 * ln) / B) % 1; out[k, 2] = ln / B
@nb.njit(fastmath=True, error_model="numpy")
def rate(t, w, wy, sec, K, W, p, m, hw):
    """one box-shaped dip: strength without the best sector, strength, depth, number of dips covered"""
    A = np.zeros(K); Y = np.zeros(K); n = 0; last = -1e9; a = 0.; tot = 0.
    for i in range(len(t)):
        x = (t[i] - m) / p; c = np.floor(x + .5)
        if abs(x - c) * p < hw:
            A[sec[i]] += w[i]; Y[sec[i]] -= wy[i]; a += w[i]; tot -= wy[i]
            if c != last: n += 1; last = c
    if a <= 0: return -9., -9., 0., 0
    b = tot / (W - a); tot = 0.; top = -1e9; j = 0
    for k in range(K):
        Y[k] += A[k] * b; tot += Y[k]
        if A[k] > 0 and Y[k] / np.sqrt(A[k]) > top: top = Y[k] / np.sqrt(A[k]); j = k
    s = tot / np.sqrt(a); r = (tot - Y[j]) / max(a - A[j], 1e-9) * np.sqrt(a); return min(s, r), s, tot / a, n
def search(S):
    t, y, w = [np.concatenate([z[k] for z in S]) for k in (0, 1, 2)]; y = y - (w * y).sum() / w.sum(); sec = np.repeat(np.arange(len(S)), [len(z[0]) for z in S]); W = w.sum()
    f = np.exp(np.arange(np.log(FMIN), np.log(FMAX), .35 * 16 / 1440 / np.ptp(t))); o = np.empty((len(f), 3)); tm = np.array([z[0].mean() for z in S]); C = max(1, int(np.ptp(t) / max(np.ptp(z[0]) for z in S) / 2)); scan(t, w, w * y, sec, tm, f, C, o); z = o[:, 0].copy(); R = []; mid = np.average(t, weights=w)      # a step moves the dips by at most a third of their length over the whole time
    for _ in range(40):
        j = z.argmax(); P = 1 / f[j]; d = o[j, 2] * P; mt = o[j, 1] * P; z[np.abs(np.log(f / f[j])) < .0015] = 0
        for dP in np.linspace(-1, 1, 9) * .35 * d * P / np.ptp(t):
            for dt in (-.3, -.15, 0, .15, .3):
                for g in (.8, 1, 1.25):
                    p, m = P + dP, mt + dt * d; q = rate(t, w, w * y, sec, len(S), W, p, m, g * d / 2); R.append((q[0], q[1], p, T0 + m + np.round((mid - m) / p) * p, g * d * 24, q[2], q[3]))
    R.sort(reverse=True); K = []
    for r in R:
        if all(abs(r[2] / q[2] - 1) > .0015 for q in K): K.append(r)
        if len(K) == 6: break
    return K
def shuffle(S, r):
    O = []
    for t, y, w in S:
        n = len(t); k = int(round(1 / np.median(np.diff(t)))); c = [0]
        while c[-1] < n: c.append(c[-1] + int(k * r.uniform(.7, 1.7)))
        c[-1] = n; P = [np.arange(a, b) for a, b in zip(c[:-1], c[1:]) if b > a]; o = np.concatenate([P[j] for j in r.permutation(len(P))]); O.append((t, y[o], w[o]))
    return O
if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 0; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    if N == 0:
        row = lambda K: [dict(period_days=round(k[2], 7), period_hours=round(k[2] * 24, 4), mid_dip_bjd_tdb=round(k[3], 4), hours=round(k[4], 2), depth=round(k[5], 4), dips=k[6], strength_without_best_sector=round(k[0], 2), strength=round(k[1], 2)) for k in K]
        K = search(S); b = K[0]; C = [(t[o], y[o], w[o]) for t, y, w in S for o in [np.abs((t + T0 - b[3] + b[2] / 2) % b[2] - b[2] / 2) * 24 > b[4] / 2 + .1]]; out = dict(best_periods=row(K), after_cutting_out_the_dips_of_the_best_one=row(search(C)[:3]))
        X = [pd.read_csv(f) for f in sorted(glob.glob(NAME + "_shuffles_*.csv"))]
        if X: x = np.sort(pd.concat(X).strength_without_best_sector.values)[::-1]; b = np.sqrt(6) / np.pi * x.std(); a = x.mean() - .5772 * b; out["shuffled_copies"] = dict(number=len(x), strongest=[round(float(v), 2) for v in x[:5]], median=round(float(np.median(x)), 2), as_strong_as_the_real_signal=int((x >= K[0][0]).sum()), chance_for_one_dwarf_from_a_smooth_fit=float("%.2g" % (1 - np.exp(-np.exp(-(K[0][0] - a) / b)))))
        json.dump(out, open(NAME + ".json", "w"), indent=1); print(json.dumps(out, indent=1))
    else:
        r = np.random.default_rng(1000 + seed); R = []
        for _ in range(N): k = search(shuffle(S, r))[0]; R.append((round(k[0], 3), round(k[1], 3), round(k[2], 6))); pd.DataFrame(R, columns=["strength_without_best_sector", "strength", "period_days"]).to_csv(f"{NAME}_shuffles_{seed}.csv", index=False)
