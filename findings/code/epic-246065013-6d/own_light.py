"""own_light.py TPF_FILE : two light curves of EPIC 246065013 straight from NASA's pixel file (K2 campaign 12), each cleaned in another way.
File: https://archive.stsci.edu/missions/k2/target_pixel_files/c12/246000000/65000/ktwo246065013-c12_lpd-targ.fits.gz
A  sum of the pixels within 2 pixels of the star; the effect of the telescope's pointing (powers of the measured position) is fitted together with slow waves and taken out
B  sum of the pixels within 2 pixels; the pointing terms are the shares of the light in the single pixels (first-order pixel decorrelation) and powers of the position
The fit runs in windows of about 10 days that overlap by half; neighbouring windows are brought to one level where they overlap. Moments when many stars of the campaign jump at once are left out.
The apertures and terms were chosen by the noise and by how much of an artificial dip at another phase survives, not by the real dips.
Writes light_own_A.csv and light_own_B.csv. Needs numpy and astropy."""
import sys
import numpy as np
from astropy.io import fits
BAD = sum(1 << b for b in (0, 1, 2, 3, 4, 5, 6, 8, 11, 12, 13, 15, 16, 20))
T = fits.open(sys.argv[1])[1].data
t, C, q, p1, p2 = T['TIME'].astype(float), T['FLUX'].astype(float), T['QUALITY'].astype(int), T['POS_CORR1'].astype(float), T['POS_CORR2'].astype(float)
ok = np.isfinite(t) & (t > 0) & ((q & BAD) == 0) & np.isfinite(p1) & np.isfinite(p2) & (np.isfinite(C).sum((1, 2)) > 20)
JUMPS = [(2923.94, 2924.27), (2924.80, 2924.96), (2928.76, 2928.93), (2930.50, 2931.03), (2931.30, 2931.75), (2932.26, 2932.75), (2934.42, 2934.95), (2937.92, 2938.39), (2940.35, 2940.84), (2941.25, 2941.41), (2944.27, 2944.76), (2952.87, 2953.22), (2958.27, 2958.92)]          # moments (BJD - 2454833) when many stars of the campaign jump at once: left out
ok &= ~np.any([(t > x0) & (t < x1) for x0, x1 in JUMPS], 0)
t, C, p1, p2 = t[ok], np.nan_to_num(C[ok]), p1[ok], p2[ok]
yy, xx = np.mgrid[:C.shape[1], :C.shape[2]]; img = np.median(C, 0); low = np.percentile(img[img > 0], 20)
m = np.where(img - low > .3 * (img - low).max(), img - low, 0); d = np.hypot(xx - (m * xx).sum() / m.sum(), yy - (m * yy).sum() / m.sum())
PC = np.c_[p1 - np.median(p1), p2 - np.median(p2)]; PC = np.c_[PC, PC ** 2, PC[:, :1] * PC[:, 1:], PC ** 3]

def windows(t):
    """pieces of about 10 days, overlapping by half; gaps longer than a day split the light: (number of the part, indices)"""
    out = []
    for m, s in enumerate(np.split(np.arange(len(t)), np.flatnonzero(np.diff(t) > 1.) + 1)):
        if len(s) < 100: continue
        a, b = t[s[0]], t[s[-1]]; n = max(1, int(round((b - a) / 5)) - 1); e = np.linspace(a, b, n + 2)
        out += [(m, s[(t[s] >= e[k]) & (t[s] <= e[k + 2])]) for k in range(n)]
    return out

def join(pieces):
    """puts the windows of one part on one level (median difference where they overlap) and fades each into the next"""
    top, low_, last = np.zeros(len(t)), np.zeros(len(t)), {}
    for m, w, v in pieces:
        if m in last: i, a, b = np.intersect1d(last[m][0], w, return_indices=True); v = v + np.median(last[m][1][a] - v[b])
        last[m] = (w, v); g = np.minimum(t[w] - t[w][0], t[w][-1] - t[w]) + .05; top[w] += g * v; low_[w] += g
    return np.where(low_ > 0, top / np.where(low_ > 0, low_, 1), np.nan)

def light_A(f):
    F = []
    for m, w in windows(t):
        if len(w) < 150: continue
        _, V = np.linalg.eigh(np.cov(p1[w], p2[w])); x1, x2 = p1[w] - p1[w].mean(), p2[w] - p2[w].mean()
        u, v = x1 * V[0, 1] + x2 * V[1, 1], x1 * V[0, 0] + x2 * V[1, 0]; u, v = u / max(u.std(), 1e-9), v / max(v.std(), 1e-9)
        x = (t[w] - t[w][0]) / np.ptp(t[w]); S = np.cos(np.pi * x[:, None] * np.arange(int(np.ceil(2 * np.ptp(t[w]))) + 1))
        G = np.stack([u, u * u, u ** 3, u ** 4, u ** 5, v, v * v, u * v, u * u * v], 1); G = G - G.mean(0); X = np.c_[S, G]; z = f[w].copy(); P = np.linalg.pinv(X)
        for _ in range(8):                                   # wild points are held back, so that they do not steer the fit
            k = P @ z; r = f[w] - X @ k; s = 1.4826 * np.median(abs(r)); z = X @ k + np.clip(r, -3 * s, 3 * s)
        F.append((m, w, f[w] - G @ k[S.shape[1]:]))
    return join(F)

def light_B(f, S):
    F = []; S = S / np.maximum(S.sum(1), 1)[:, None]; S = S - S.mean(0); U, W, _ = np.linalg.svd(S, full_matrices=False); n = min(8, int((W > 1e-9 * W[0]).sum()))
    X = np.c_[U[:, :n], PC]; X = (X - X.mean(0)) / X.std(0)
    for m, w in windows(t):
        x = (t[w] - t[w][0]) / np.ptp(t[w]); W0 = np.cos(np.pi * x[:, None] * np.arange(int(2 * np.ptp(t[w])) + 1)); A = np.c_[W0, X[w]]; y = f[w]; g = np.ones(len(w), bool)
        R = np.diag(np.r_[np.zeros(W0.shape[1]), np.full(X.shape[1], .0005)]) * len(w)
        for _ in range(4):
            c = np.linalg.solve(A[g].T @ A[g] + R, A[g].T @ y[g]); r = y - A @ c; g = abs(r) < 4 * 1.4826 * np.median(abs(r[g]))
        F.append((m, w, y - X[w] @ c[W0.shape[1]:]))
    return join(F)

for name, radius in (('A', 2), ('B', 2)):
    a = (d < radius) & (img > 0); f = C[:, a].sum(1); f = f / np.median(f); y = light_A(f) if name == 'A' else light_B(f, C[:, a]); i = np.isfinite(y); tt, y = t[i], y[i]
    med = np.array([np.median(y[max(0, k - 12):k + 13]) for k in range(len(y))]); g = y - med < 4 * 1.4826 * np.median(abs(y - med))          # single bright points out (cosmic rays), never faint ones
    np.savetxt(f'light_own_{name}.csv', np.c_[tt[g] + 2454833, y[g] / np.median(y[g])], delimiter=',', fmt=['%.5f', '%.6f'], header='bjd_tdb,flux', comments='')
    print(name, int(a.sum()), 'pixels,', int(g.sum()), 'exposures')
