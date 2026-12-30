"""Blind search for dips that repeat, with no starting value, in the light_curve_sNNN.csv files, and the same search on shuffled copies. Needs numba.
usage: python3 search.py [number of copies, default 0] [seed, default 0] [light curve: light_curve, image_light or image_light_clean] [only sectors below this number]
       python3 search.py halves <number of copies> <factor>          searches the sectors before 100, those from 100 on and all of them, each by itself, for dips that are <factor> times as long; writes search_halves.json
writes search.json (with a third or fourth argument search_<light>[_before_<sector>].json) and search_copies_<seed>.csv
Same rules as the search of all 18,357 stars in which the signal was found: every period of the range in star.json and every phase, two dip lengths per period (0.92 and 0.65 times a crossing through the middle of the star), at least 3 dips in at least 2 or 3 sectors.
Strength = mean depth / its error over all dips, one dip counts for at most 8 sigma, and without the best dip at least 4.5 sigma must be left.
Copies: every sector is rolled by a random time, once with the dips of the best period cut out and once with the dips left in. Noise and faults stay, a dip that repeats over the years is destroyed."""
import sys, json, time, glob, numpy as np, pandas as pd, numba as nb
from lightcurves import read, mad, STAR
FACTOR = 1.; CAP, LEFT = 8., 4.5; LEN = np.array([8, 11, 15, 20, 26, 34, 44, 56, 72])        # ten-minute steps
def lengths(p): c = 13 / 24 * (p / 365.25)**(1 / 3) * STAR["radius"] / STAR["mass"]**(1 / 3) * 144; return sorted({int(LEN[np.argmin(np.abs(np.log(LEN / (f * c))))]) for f in (.92 * FACTOR, .65 * FACTOR)})
def grids(L):
    """every sector on a ten-minute grid: summed light and summed weight per step (a 30-minute exposure fills three steps)"""
    o = []
    for s, d in L.groupby("sector"):
        k = int(round(d.minutes.iloc[0] / 10)); i = np.concatenate([np.floor(d.t.values * 144 + (j - (k - 1) / 2)).astype(int) for j in range(k)]); y = np.tile(d.y.values, k); a = i.min(); n = i.max() - a + 1
        c = np.bincount(i - a, minlength=n).astype(float); o.append([a, np.divide(np.bincount(i - a, y, n), c, out=np.zeros(n), where=c > 0), (c > 0).astype(float)])
    return o
def boxes(G, m):
    """for every step: depth / error (at most 8) and 1 / error of a box of m steps beginning there; the error is the true scatter of such boxes in the 5 days around, so slow noise is included"""
    o = []
    for a, y, c in G:
        n = len(y); Y, C = [np.convolve(v, np.ones(m))[m - 1:] for v in (y * c, c)]; ok = C >= .6 * m; ok[n - m + 1:] = False; d = np.where(ok, -Y / np.maximum(C, 1), 0); k = np.flatnonzero(ok); z = d * np.sqrt(C); all_ = mad(z[k]) if len(k) > 100 else np.inf; g = np.arange(0, n + 144, 144); s = np.full(len(g), all_)
        for q, x in enumerate(g):
            v = z[k[np.searchsorted(k, x - 360):np.searchsorted(k, x + 360)]]
            if len(v) > 150: s[q] = max(mad(v), .8 * all_)
        e = np.interp(np.arange(n), g, s) / np.sqrt(np.maximum(C, 1)); o.append((a, np.where(ok, np.minimum(d / e, CAP), 0).astype("f4"), np.where(ok, 1 / e, 0).astype("f4")))
    return o
@nb.njit(fastmath=True, parallel=True)
def scan(z, w, start, length, pos, mid, P, q, mindips, minsec, out):
    for p in nb.prange(len(P)):
        Pg = P[p]; H = int(Pg / q) + 1; A = np.zeros(H, nb.float32); W = np.zeros(H, nb.float32); zm = np.full(H, nb.float32(-99)); wm = np.zeros(H, nb.float32); N = np.zeros(H, nb.int32); S = np.zeros(H, nb.int32); last = np.full(H, -1, nb.int32)
        for k in range(len(start)):
            for n in range(int(np.floor((start[k] - mid) / Pg)) - 1, int(np.ceil((start[k] + length[k] - mid) / Pg)) + 1):
                b = int(np.floor(mid + n * Pg + .5)) - start[k]; lo = 0 if b >= 0 else (-b + q - 1) // q; hi = min(H, (length[k] - 1 - b) // q + 1) if b < length[k] else 0
                for h in range(lo, hi):
                    j = pos[k] + b + h * q; x = z[j]; v = w[j]; on = v > 0; A[h] += x * v; W[h] += v * v; N[h] += on
                    if on and last[h] != k: S[h] += 1; last[h] = k
                    if on and x > zm[h]: zm[h] = x; wm[h] = v
        best = 0.; at = -1
        for h in range(H):
            if N[h] >= mindips and S[h] >= minsec and A[h] > 0:
                s = A[h] / np.sqrt(W[h])
                if s > best:
                    r = W[h] - wm[h]**2
                    if r > 0 and (A[h] - zm[h] * wm[h]) / np.sqrt(r) >= LEFT: best = s; at = h
        out[p, 0] = best; out[p, 1] = at
def search(G, keep=5):
    first = min(g[0] for g in G); last = max(g[0] + len(g[1]) for g in G); mid = (first + last) // 2 - first; T = last - first; lo, hi = STAR["search_range_days"]; p = np.exp(np.linspace(np.log(lo), np.log(hi), 300)); L = np.array([lengths(x) for x in p], object); R = []
    for m in LEN:
        use = np.array([m in x for x in L])
        if not use.any(): continue
        B = boxes(G, m); n = np.array([len(b[1]) for b in B]); pos = np.r_[0, np.cumsum(n)[:-1]]; q = max(1, round(m / 4)); r = .8 * m / T; a, b = p[use][0], p[use][-1]; P = a * 144 * (1 + r)**np.arange(int(np.log(b / a) / np.log1p(r)) + 2); o = np.zeros((len(P), 2))
        scan(np.concatenate([b[1] for b in B]), np.concatenate([b[2] for b in B]), np.array([b[0] - first for b in B]), n, pos, mid, P, q, 3, STAR["min_sectors"], o)
        for k in np.argsort(-o[:, 0])[:40]:
            if o[k, 0] > 0: R.append((o[k, 0], P[k] / 144, (first + mid + o[k, 1] * q + m / 2) / 144, m))
    R.sort(reverse=True); K = []
    for r in R:
        if all(abs(np.log(r[1] / q[1])) > .003 for q in K): K.append(r)
    return K[:keep]
def cut(G, k):
    """the same light without the dips of the signal k"""
    o = []
    for a, y, c in G: t = (np.arange(len(y)) + a + .5) / 144; o.append([a, y, c * (np.abs((t - k[2] + k[1] / 2) % k[1] - k[1] / 2) > (k[3] / 2 + 4) / 144)])
    return o
def roll(G, r): return [[a, np.roll(y, j), np.roll(c, j)] for (a, y, c), j in [(g, int(r.integers(len(g[1])))) for g in G]]
def dips(G, k):
    """strength of every single dip of the signal k"""
    o = []
    for a, z, w in boxes(G, k[3]):
        for n in range(int(np.floor((a / 144 - k[2]) / k[1])) - 1, int(np.ceil(((a + len(z)) / 144 - k[2]) / k[1])) + 1):
            j = int(round((k[2] + n * k[1]) * 144 - k[3] / 2)) - a
            if 0 <= j < len(z) and w[j] > 0: o.append((n, round(float(z[j]), 2)))
    return o
def halves(N, factor):
    globals()["FACTOR"] = factor; R = {}; r = np.random.default_rng(0)
    for name, ok in (("sectors_before_100", lambda q: q < 100), ("sectors_from_100_on", lambda q: q >= 100), ("all_sectors", lambda q: True)):
        G = grids(read(sectors=ok)); K = search(G, 3); C = cut(G, K[0]); a, b = [[float((search(roll(x, r), 1) or [[0.]])[0][0]) for _ in range(N)] for x in (C, G)]; t = lambda v: dict(number=N, median=round(float(np.median(v)), 2), highest=round(max(v), 2)) if N else None
        R[name] = dict(best_periods=[dict(period_days=round(k[1], 5), mid_dip_bjd_tdb=round(k[2], 4), hours=round(k[3] / 6, 2), strength=round(k[0], 2), dips=len(dips(G, k))) for k in K], copies=dict(dips_cut_out=t(a), dips_left_in=t(b))); print(name, json.dumps(R[name]), flush=True); json.dump(dict(dips_as_long_as="%.2f times those of search.json" % factor, **R), open("search_halves.json", "w"), indent=1)
if __name__ == "__main__":
    if sys.argv[1:2] == ["halves"]: halves(int(sys.argv[2]), float(sys.argv[3])); sys.exit()
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 0; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0; kind = sys.argv[3] if len(sys.argv) > 3 else "light_curve"; before = int(sys.argv[4]) if len(sys.argv) > 4 else 0; t0 = time.time(); G = grids(read(kind, sectors=(lambda q: q < before) if before else None)); K = search(G)
    row = lambda k: dict(period_days=round(k[1], 5), mid_dip_bjd_tdb=round(k[2], 4), hours=round(k[3] / 6, 2), strength=round(k[0], 2), strength_of_each_dip=[d[1] for d in dips(G, k)]); out = dict(light=kind, range_days=STAR["search_range_days"], best_periods=[row(k) for k in K], best_after_cutting_out_these_dips=[row(k) for k in search(cut(G, K[0]), 1)])
    print(json.dumps(out, indent=1), "%.0f s" % (time.time() - t0), flush=True); r = np.random.default_rng(seed); D = []; C = cut(G, K[0])
    for j in range(N): a, b = search(roll(C, r), 1), search(roll(G, r), 1); D.append(dict(copy=j, dips_cut_out=round(float(a[0][0]), 2) if a else 0., dips_left_in=round(float(b[0][0]), 2) if b else 0.)); print(D[-1], "%.0f s" % (time.time() - t0), flush=True)
    tag = "" if kind == "light_curve" else kind + "_"
    if N: pd.DataFrame(D).to_csv("search_copies_%s%d.csv" % (tag, seed), index=False)
    X = [pd.read_csv(f) for f in sorted(glob.glob("search_copies_%s[0-9]*.csv" % tag))]          # all runs so far, every seed
    if X and not before: X = pd.concat(X); out["copies"] = {c: dict(number=len(X), median=round(float(X[c].median()), 2), highest=float(X[c].max()), as_strong_as_the_signal=int((X[c] >= round(K[0][0], 2)).sum())) for c in ("dips_cut_out", "dips_left_in")}
    json.dump(out, open("search.json" if len(sys.argv) < 4 else "search_%s%s.json" % (kind, "_before_%d" % before if before else ""), "w"), indent=1)
