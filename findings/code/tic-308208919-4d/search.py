"""Blind search for repeating dips in the light_curve_sNNN.csv files, with no starting value, and the same search on shuffled copies. Needs numba.
usage: python3 search.py [number of shuffles, default 0] [seed]      writes search.json, and search_shuffles_<seed>.csv when shuffles are asked for
Periods 0.4 to 13.5 days, dips of 20 to 70 minutes. Strength = depth / error with the strongest single dip left out (scaled back to all dips), so that one glitch cannot make a signal.
Shuffle: every sector is cut into pieces of 0.7 to 1.7 days that are put back in random order. Noise and glitches stay, a dip that repeats over the years is destroyed. One search takes 10 to 20 seconds."""
import sys, json, glob, numpy as np, pandas as pd, numba as nb
L = pd.concat([pd.read_csv(f) for f in sorted(glob.glob("light_curve_s*.csv"))], ignore_index=True); T0 = L.bjd_tdb.min(); BIN = .0069; LEN = np.array([2, 3, 4, 5, 7])       # bins of 10 minutes; dip lengths in bins
S = [(g.bjd_tdb.values - T0, g.flux.values - 1, 1 / g.error.values**2) for _, g in L.groupby("sector")]
@nb.njit(fastmath=True, error_model="numpy")
def scan(t, w, wy, piece, mid, F, g, df, out):
    """Strength squared, place and length of the best box-shaped dip at every frequency. Every sector is folded once for 2g+1 neighbouring frequencies; within such a group the folded sectors only slide against each other."""
    W = w.sum(); M = int(14 / BIN) + 20; SW = np.zeros((len(mid), M)); SY = np.zeros((len(mid), M)); a = np.zeros(M); y = np.zeros(M); A = np.zeros(M + 1); Y = np.zeros(M + 1); u = 0
    for k in range(len(F)):
        f = F[k]; B = max(12, int(1 / f / BIN)); SW[:, :B] = 0; SY[:, :B] = 0
        for i in range(len(t)): x = t[i] * f; j = min(B - 1, int((x - np.floor(x)) * B)); SW[piece[i], j] += w[i]; SY[piece[i], j] += wy[i]
        for q in range(-g, g + 1):
            a[:B] = 0; y[:B] = 0; best = 0.; at = 0; ln = 2
            for s in range(len(mid)):
                h = int(np.floor(q * df[k] * mid[s] * B + .5)) % B
                for j in range(B - h): a[j + h] += SW[s, j]; y[j + h] += SY[s, j]
                for j in range(B - h, B): a[j + h - B] += SW[s, j]; y[j + h - B] += SY[s, j]
            for j in range(B + 7): i = j if j < B else j - B; A[j + 1] = A[j] + a[i]; Y[j + 1] = Y[j] - y[i]
            for m in LEN:
                if m / B > .12: continue
                top = 0.
                for j in range(B): p = A[j + m] - A[j]; v = Y[j + m] - Y[j]; top = max(top, v * abs(v) / (p * (1 - p / W) + 1e-9))
                if top > best:
                    best = top; ln = m
                    for j in range(B):
                        p = A[j + m] - A[j]; v = Y[j + m] - Y[j]
                        if v * abs(v) / (p * (1 - p / W) + 1e-9) >= top * (1 - 1e-9): at = j; break
            out[u, 0] = best; out[u, 1] = ((at + .5 * ln) / B) % 1; out[u, 2] = ln / B; out[u, 3] = f + q * df[k]; u += 1
def search(S):
    t, y, w = [np.concatenate([z[k] for z in S]) for k in (0, 1, 2)]; y = y - (w * y).sum() / w.sum(); piece = np.repeat(np.arange(len(S)), [len(z[0]) for z in S]); mid = np.array([z[0].mean() for z in S])
    c = np.ptp(t) / (.35 * .021); f = (np.arange(3 * 13.5**(-1 / 3) * c, 3 * .4**(-1 / 3) * c) / (3 * c))**3; g = int(.04 * np.ptp(t)); k = np.arange(g, len(f) - g, 2 * g + 1); o = np.empty((len(k) * (2 * g + 1), 4)); scan(t, w, w * y, piece, mid, f[k], g, (f[k + g] - f[k - g]) / (2 * g), o); F = o[:, 3]; z = o[:, 0].copy(); R = []
    for _ in range(60):
        j = z.argmax(); P = 1 / F[j]; d = o[j, 2] * P; mt = o[j, 1] * P; z[np.abs(np.log(F / F[j])) < .003] = 0
        for dP in np.linspace(-1, 1, 7) * .35 * d * P / np.ptp(t):
            for dt in (-.25, 0, .25):
                p, m = P + dP, mt + dt * d; n = np.round((t - m) / p); a = np.abs(t - m - n * p) < d / 2
                if a.sum() < 4: continue
                q = np.unique(n[a], return_inverse=True)[1]; A = np.bincount(q, w[a]); Y = -np.bincount(q, w[a] * y[a])
                if len(A) < 3: continue
                i = (Y / np.sqrt(A)).argmax(); s = Y.sum() / np.sqrt(A.sum()); R.append((min(s, (Y.sum() - Y[i]) / (A.sum() - A[i]) * np.sqrt(A.sum())), s, p, T0 + m + np.round((np.average(t, weights=w) - m) / p) * p, d * 24, Y.sum() / A.sum(), len(A)))
    R.sort(reverse=True); K = []
    for r in R:
        if all(abs(r[2] / q[2] - 1) > .003 for q in K): K.append(r)
    return K[:6]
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
        row = lambda K: [dict(period_days=round(k[2], 6), mid_dip_bjd_tdb=round(k[3], 4), hours=round(k[4], 2), depth=round(k[5], 4), dips=k[6], strength_without_strongest_dip=round(k[0], 2), strength=round(k[1], 2)) for k in K]
        K = search(S); b = K[0]; C = [(t[o], y[o], w[o]) for t, y, w in S for o in [np.abs((t + T0 - b[3] + b[2] / 2) % b[2] - b[2] / 2) * 24 > b[4] / 2 + .4]]; out = dict(best_periods=row(K), after_cutting_out_the_dips_of_the_best_one=row(search(C)[:3]))
        X = [pd.read_csv(f) for f in sorted(glob.glob("search_shuffles_*.csv"))]
        if X: x = np.sort(pd.concat(X).strength_without_strongest_dip.values)[::-1]; b = np.sqrt(6) / np.pi * x.std(); a = x.mean() - .5772 * b; out["shuffled_copies"] = dict(number=len(x), strongest=[round(float(v), 2) for v in x[:5]], median=round(float(np.median(x)), 2), as_strong_as_the_real_signal=int((x >= K[0][0]).sum()), chance_for_one_dwarf_from_a_smooth_fit=float("%.2g" % (1 - np.exp(-np.exp(-(K[0][0] - a) / b)))))
        json.dump(out, open("search.json", "w"), indent=1); print(json.dumps(out, indent=1))
    else:
        r = np.random.default_rng(1000 + seed); R = []
        for _ in range(N): k = search(shuffle(S, r))[0]; R.append((round(k[0], 3), round(k[1], 3), round(k[2], 5))); pd.DataFrame(R, columns=["strength_without_strongest_dip", "strength", "period_days"]).to_csv(f"search_shuffles_{seed}.csv", index=False)
