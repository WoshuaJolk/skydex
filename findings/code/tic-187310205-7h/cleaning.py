"""common.py: light of a whole campaign, cleaned at once, for orbits of 0.14-0.5 d (31 Dec 2026).
Cleaning: in windows of 10 d (steps of 5 d) every light curve minus its best sum of slow waves (all below 1.3 per day) and of the pointing (roll and drift). Same waves for all stars, so it is one matrix product; missing or
wild points are replaced by the model and the fit is repeated. Orbits below 0.5 d (faster than 2 per day) stay whole."""
import numpy as np, os
B = './'; W = B + 'raw/'; C0 = .24517; EXP = .020433; NB = 60; WID = (4, 6, 8, 11, 15, 20); F0, DF, NF = 2., .0005, 10300; FM = 1.3
def camp(C): I = dict(np.load(W + f'c{C}.npz')); I['src'] = np.load(W + f'c{C}_src.npy'); I['A'], I['B'] = [np.load(W + f'c{C}_{b}.npy', mmap_mode='r') for b in 'AB']; I['com'] = common(I); return I
def common(I):
    """exposures that at least 60% of the K2SFF stars have (K2SFF leaves out the thruster firings)"""
    s = np.flatnonzero((I['src'] == 1) | (I['src'] == 2)); s = s[::max(1, len(s) // 400)]; return (np.isfinite(I['A'][s]).mean(0) > .6) & np.isfinite(I['pos']).all(1)
def windows(t):
    out = []
    for s in np.split(np.arange(len(t)), np.flatnonzero(np.diff(t) > 1.) + 1):
        if len(s) < 100: continue
        a, b = t[s[0]], t[s[-1]]; n = max(1, int(round((b - a) / 5)) - 1); e = np.linspace(a, b, n + 2)
        for k in range(n):
            w = s[(t[s] >= e[k]) & (t[s] <= e[k + 2])]; lo = -1e9 if k == 0 else (e[k] + e[k + 1]) / 2; hi = 1e9 if k == n - 1 else (e[k + 1] + e[k + 2]) / 2; out.append((w, (t[w] >= lo) & (t[w] < hi)))
    return out
def flat(Y, t, pos, deep=False):
    """Y [star, exposure] relative light (NaN = missing), t and pos of the same exposures -> cleaned light (NaN = missing)"""
    R = np.full(Y.shape, np.nan, 'f4')
    for w, o in windows(t):
        x = (t[w] - t[w[0]]) / (t[w[-1]] - t[w[0]]); K = int(np.ceil(2 * (t[w[-1]] - t[w[0]]) * FM)); u, v, z = ((pos[w] - pos[w].mean(0)) / pos[w].std(0)).T
        P = [u, u * u, u ** 3, v, v * v, u * v] + ([u ** 4, u ** 5, u * u * v, z, u * z] if deep else []); Q = np.linalg.qr(np.c_[np.cos(np.pi * x[:, None] * np.arange(K + 1)), np.stack(P, 1)])[0].astype('f4')
        y = Y[:, w]; ok = np.isfinite(y); y = np.where(ok, y - 1, 0).astype('f4'); n = ok.sum(1); m = (y @ Q) @ Q.T
        for it in range(7):
            r = np.where(ok, y - m, 0)
            if it in (0, 1, 2, 4): s = 1.4826 * np.sort(np.where(ok, abs(r), np.inf), 1)[np.arange(len(r)), np.clip(n // 2, 0, len(w) - 1)][:, None]; s[~np.isfinite(s)] = 0
            m = ((m + np.clip(r, -3.5 * s, 3.5 * s)) @ Q) @ Q.T
        r = np.where(ok & (n[:, None] > .5 * len(w)), y - m, np.nan); R[:, w[o]] = r[:, o]
    return R
def sig(R):
    n = np.isfinite(R).sum(1); s = 1.4826 * np.sort(np.where(np.isfinite(R), abs(R), np.inf), 1)[np.arange(len(R)), np.clip(n // 2, 0, R.shape[1] - 1)]; return np.where(n > 400, s, np.nan)
def shape(x, D):
    """dip of length D (first to last contact) at distance x from its middle, smeared by the half-hour exposure; 1 = full depth"""
    u = np.abs(np.asarray(x)[..., None] + np.linspace(-.5, .5, 9) * EXP); return np.clip((D / 2 - u) / (.12 * D) + .5, 0, 1).mean(-1)
def tlen(P, R, M, b=.3, k=.012): a = 4.2083 * (P * P * M) ** (1 / 3) / R; return P / np.pi * np.arcsin(np.clip(np.sqrt((1 + k) ** 2 - b * b) / a, 0, 1))
def light(I, rows, fake=None):
    """cleaned light of these stars: (both reductions together, A, B) in units of the scatter, 0 = missing; and the scatter of the sum.  fake: {row: (P, T0, depth, length)} dips put into the RAW light"""
    c = I['com']; t, p = I['t'][c], I['pos'][c]; A, E = I['A'][rows][:, c], I['B'][rows][:, c]
    if fake:
        for j, i in enumerate(rows):
            if i in fake: P, T, d, D = fake[i]; q = 1 - d * shape((t - T + P / 2) % P - P / 2, D); A[j] *= q; E[j] *= q
    cl = I['src'][rows] == 3; RA, RB = np.full(A.shape, np.nan, 'f4'), np.full(A.shape, np.nan, 'f4')
    for g, deep in ((~cl, False), (cl, True)):
        if g.any(): RA[g], RB[g] = flat(A[g], t, p, deep), flat(E[g], t, p, deep)
    sa, sb = sig(RA), sig(RB); wa, wb = [np.where(np.isfinite(R), np.where(np.isfinite(s) & (s > 0), 1 / np.where(s > 0, s, 1) ** 2, 0)[:, None], 0) for R, s in ((RA, sa), (RB, sb))]; w = wa + wb
    X = np.where(w > 0, (np.nan_to_num(RA) * wa + np.nan_to_num(RB) * wb) / np.where(w > 0, w, 1), np.nan); s = sig(X); f = lambda R, q: np.nan_to_num(np.clip(R / q[:, None], -5, 5)).astype('f2')
    return f(X, s), f(RA, sa), f(RB, sb), s, sa, sb
def freq(): return F0 + DF * np.arange(NF)
def mixed(t, seed):
    """scrambled clock: whole thruster cycles (12 exposures) change places, so every spacecraft effect keeps its place in the cycle, but no orbit survives. t: whole grid"""
    n = len(t) // 12; q = np.random.default_rng(seed).permutation(n); j = np.arange(len(t)); k = j < 12 * n; j[k] = q[j[k] // 12] * 12 + j[k] % 12; return t[j]
def slow(X, t, f):
    """strength of the best dip and of the best bump at one frequency; plain version of the card program"""
    b = (((t - t[len(t) // 2]) * f) % 1. * NB).astype(int) % NB; A, n = np.bincount(b, X, NB), np.bincount(b, minlength=NB); A -= X.sum() * n / len(t); A, n = np.r_[0, np.cumsum(np.r_[A, A])], np.r_[0, np.cumsum(np.r_[n, n])]; lo = hi = 0
    for w in WID: a, m = A[w:w + NB] - A[:NB], n[w:w + NB] - n[:NB]; z = a / np.sqrt(np.maximum(m * (1 - m / len(t)), 1)) * (m >= 5); lo, hi = max(lo, -z.min()), max(hi, z.max())
    return lo, hi
