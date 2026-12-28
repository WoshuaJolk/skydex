"""EPIC 211387292 (TIC 437038853): transit signal from the pixel files of its neighbour EPIC 211387399, K2 Campaigns 5 and 18.

The star was never a K2 target, so no published light curve exists. Its flux is described by a Gaussian process per
25-day piece: white noise, slow brightness changes (Matern 3/2), first- and second-order terms in the normalised pixel
fluxes, and a smooth function of the roll position. The settings come from the marginal likelihood, without knowledge of
a transit. The script then searches both campaigns together, 1 to 34 days with three or more dips, for the strongest
period, removes it, and searches again; the first day of each campaign is left out.
Needs numpy, scipy and astropy; takes about five minutes.
Run: python check_signal.py
"""
import gzip, io, urllib.request
from pathlib import Path

import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.linalg import cholesky
from scipy.optimize import minimize

CAMPAIGNS = (5, 18)
URL = "https://archive.stsci.edu/missions/k2/target_pixel_files/c{0}/211300000/87000/ktwo211387399-c{0:02d}_lpd-targ.fits.gz"
RA, DEC = 132.829433, 11.440033          # EPIC 211387292; the K2 target lies 15.7 arcsec away


def read_pixels(camp):
    u = URL.format(camp); f = Path(__file__).with_name(u.rsplit("/", 1)[1])
    if not f.exists():
        f.write_bytes(urllib.request.urlopen(u, timeout=120).read())
    with fits.open(io.BytesIO(gzip.decompress(f.read_bytes()))) as h:
        d, a = h[1].data, h[2].data
        x, y = WCS(h[2].header).all_world2pix([[RA, DEC]], 0)[0]; yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; r = np.hypot(xx - x, yy - y)
        return dict(t=np.asarray(d["TIME"], float), cube=np.asarray(d["FLUX"], "f4"), q=np.asarray(d["QUALITY"], "i4"), p1=np.asarray(d["POS_CORR1"], "f4"),
                    p2=np.asarray(d["POS_CORR2"], "f4"), ap=(a > 0) & (r < 2.6), opt=(a > 0) & (r < 1.6), xy=np.array([x, y]))


BAD = sum(1 << b for b in (0, 1, 2, 3, 4, 5, 6, 8, 11, 12, 13, 15, 16, 20))
def cd(t, f, n=4):
    m = np.array([np.median(f[max(0, i - 24):i + 25]) for i in range(len(f))]); r = f / m - 1; s = 1.4826 * np.median(abs(r)); r = np.clip(r, -4 * s, 4 * s); k = len(r) // n; return 1.4826 * np.median(abs(r[:n * k].reshape(k, n).mean(1)))
def shape(x, D):          # dip of unit depth averaged over the 29.4-min exposure, x = time from mid-dip (d)
    u = np.abs(x[..., None] + np.linspace(-.5, .5, 7) * .0204); return np.clip((D / 2 - u) / (.1 * D) + .5, 0, 1).mean(-1)
class Star:
    def __init__(s, Z, cuts=(), quick=70):
        t, C, q, ap = Z["t"], Z["cube"].astype(float), Z["q"], Z["ap"]; ok = np.isfinite(t) & (t > 0) & ((q & BAD) == 0) & np.isfinite(C[:, ap]).all(1) & np.isfinite(Z["p1"]) & np.isfinite(Z["p2"]); t, C = t[ok], np.nan_to_num(C[ok]); p = np.c_[Z["p1"][ok], Z["p2"][ok]].astype(float); p -= np.median(p, 0)
        far = np.hypot(*p.T) > 6 * np.median(np.hypot(*p.T)) + .3; t, C, p = t[~far], C[~far], p[~far]; ny, nx = ap.shape; yy, xx = np.mgrid[:ny, :nx]; d = np.hypot(xx - Z["xy"][0], yy - Z["xy"][1]); best = None
        for R in (0, 1.6, 2.2, 3):                    # aperture: smallest 2-h scatter after a quick pixel correction
            a = Z["opt"] & ap if R == 0 else ap & (d < R)
            if a.sum() < 4: continue
            y = C[:, a].sum(1)
            if np.median(y) <= 0 or y.min() < .3 * np.median(y): continue
            P = C[:, a] / y[:, None]; U, W, _ = np.linalg.svd(P - P.mean(0), full_matrices=False); U = U[:, :10]; m = np.array([np.median(y[max(0, i - 24):i + 25]) for i in range(len(y))]); r = y / m - 1; g = abs(r) < 5 * 1.4826 * np.median(abs(r)); w = np.linalg.lstsq(U[g], r[g], rcond=None)[0]; v = cd(t, y / (1 + U @ w))
            if best is None or v < best[0]: best = (v, R, a)
        s.R, a = best[1], best[2]; y = C[:, a].sum(1); s.npix = int(a.sum()); s.flux = np.median(y); P = C[:, a] / y[:, None]; U, W, _ = np.linalg.svd(P - P.mean(0), full_matrices=False); k = min(20, a.sum() - 1); X1 = U[:, :k] * W[:k] / W[0]; k = min(8, k); X2 = np.c_[tuple(X1[:, i] * X1[:, j] for i in range(k) for j in range(i, k))]; U2, W2, _ = np.linalg.svd(X2 - X2.mean(0), full_matrices=False); X2 = U2[:, :25] * W2[:25] / W2[0]; n = np.sqrt(len(t)); X1, X2 = X1 * n, X2 * n
        j = np.linalg.svd(p - p.mean(0), full_matrices=False)[0][:, 0]; j = j / j.std(); keep = np.ones(len(t), bool)
        for P0, T0, H in cuts: keep &= abs((t - T0 + P0 / 2) % P0 - P0 / 2) > H
        L = []; e = np.linspace(t[0], t[-1] + 1e-6, max(1, int(round(np.ptp(t) / 25))) + 1)
        for lo, hi in zip(e[:-1], e[1:]):
            g = keep & (t >= lo) & (t < hi)
            if g.sum() > 200: L.append([t[g], y[g] / np.median(y[g]) - 1, X1[g], X2[g], j[g]])
        s.L = L; dt = np.concatenate([np.diff(b[1]) for b in L]); w0 = 1.4826 * np.median(abs(dt - np.median(dt))) / 1.414; v0 = max(np.std(np.concatenate([b[1] for b in L])), 2 * w0); th = np.log([w0, v0, 1.5, .3 * v0, .1 * v0, .3 * v0]); mid = len(L) // 2; s.lo, s.hi = th - 4, th + 3
        for rnd in range(2):
            f = lambda q, B: sum(s.nll(b, q) for b in B); r = minimize(f, th, args=([L[mid]],), method="Nelder-Mead", options=dict(maxfev=quick if rnd == 0 else 40, xatol=.05, fatol=.5, initial_simplex=np.vstack([th] + [th + (.8 if rnd == 0 else .3) * np.eye(6)[i] for i in range(6)]))); th = np.clip(r.x, s.lo, s.hi)
            for b in L:                                      # leave-one-out outliers: single exposures only, and anything far too bright
                K = np.linalg.inv(s.cov(b, th)); z = K @ b[1]; dg = np.diag(K); u = z / np.sqrt(dg); nb = np.maximum(-np.r_[0, u[:-1]], -np.r_[u[1:], 0]); bad = (u > 4.5) | ((u < -4.5) & (nb < 2)); b[:] = [q[~bad] for q in b]
        s.th = th; s.K = [np.linalg.inv(s.cov(b, th)) for b in L]; s.z = [K @ b[1] for K, b in zip(s.K, L)]
        s.chi = np.sqrt(np.mean([b[1] @ z / len(z) for b, z in zip(L, s.z)]))
    def cov(s, b, th):
        t, y, X1, X2, j = b; w, v, tau, a1, a2, ar = np.exp(th); D = abs(t[:, None] - t[None]); q = D * (3 ** .5 / tau); K = v * v * (1 + q) * np.exp(-q); K += (a1 * a1) * (X1 @ X1.T) / X1.shape[1] + (a2 * a2) * (X2 @ X2.T) / X2.shape[1]; K += ar * ar * np.exp(-(j[:, None] - j[None]) ** 2 / (2 * .35 ** 2) - D * D / 200); K[np.diag_indices_from(K)] += w * w; K += (10 * v) ** 2; return K
    def nll(s, b, th):
        if (th < s.lo).any() or (th > s.hi).any(): return 1e9
        try: c = cholesky(s.cov(b, th), lower=True, check_finite=False)
        except np.linalg.LinAlgError: return 1e9
        from scipy.linalg import solve_triangular; u = solve_triangular(c, b[1], lower=True, check_finite=False); return .5 * u @ u + np.log(np.diag(c)).sum()
    def fold(s, P, T0, D, Z=None, sign=1):
        num = den = 0.
        for b, K, z in zip(s.L, s.K, Z or s.z):
            x = (b[0] - T0 + P / 2) % P - P / 2; i = np.flatnonzero(abs(x) < D * .56 + .011)
            if len(i): h = shape(x[i], D); num -= sign * h @ z[i]; den += h @ K[np.ix_(i, i)] @ h
        return (num / den ** .5, num / den, den ** -.5) if den > 0 else (0, 0, 9)


def matched(S, D):
    """matched filter for a dip of D days at every trial time of one campaign"""
    st = D / 6; G = np.arange(S.L[0][0][0], S.L[-1][0][-1], st); X = np.zeros((2, len(G)))
    for b, K, z in zip(S.L, S.K, S.z):
        for u in np.flatnonzero((G >= b[0][0]) & (G <= b[0][-1])):
            i = np.flatnonzero(abs(b[0] - G[u]) < D * .56 + .011)
            if len(i) >= .7 * D / .0204: h = shape(b[0][i] - G[u], D); X[:, u] = -(h @ z[i]), h @ K[np.ix_(i, i)] @ h
    g = (G > G[0] + 1) & (X[1] > 0); return G[g], X[:, g]


def search(M):
    """strongest strict period with at least three dips, all campaigns together"""
    best = (0,)
    for D, (G, X) in M.items():
        x = G - G[0]
        for p in np.exp(np.arange(0, np.log(34), .4 * D / np.ptp(G))):
            k = int(round(p / (D / 6))); j = np.floor(x % p / p * k + .5).astype(int) % k; n = np.bincount(j, minlength=k); s = np.where(n >= 3, np.bincount(j, X[0], k) / np.sqrt(np.maximum(np.bincount(j, X[1], k), 1e-30)), 0); i = int(np.argmax(s))
            if s[i] > best[0]: best = (float(s[i]), p, G[0] + i * p / k, D)
    return best


if __name__ == "__main__":
    SS = [Star(read_pixels(c)) for c in CAMPAIGNS]; M, rows = {}, []; edge = [S.L[0][0][0] for S in SS]
    for h in (1.5, 2.4, 3.6, 5.): q = [matched(S, h / 24) for S in SS]; M[h / 24] = np.concatenate([a for a, _ in q]), np.concatenate([b for _, b in q], axis=1)
    for name in ("first", "second"):
        s, P, T, D = search(M); G, X = M[D]; k = np.round((G - T) / P); r = abs(G - T - k * P); i = np.array([g[np.argmin(r[g])] for g in (np.flatnonzero(k == q) for q in np.unique(k)) if r[g].min() < D / 8]); n, e = X[:, i]
        print(f"{name} signal: P {P:.4f} d, strength {s:.1f}, {24 * D:.1f} h, depth {1e6 * n.sum() / e.sum():.0f} +- {1e6 * e.sum() ** -.5:.0f} ppm, {len(i)} dips: " + ", ".join(f"{G[a]:.2f} ({1e6 * b / c:.0f} +- {1e6 * c ** -.5:.0f})" for a, b, c in zip(i, n, e)))
        for c, lo, hi in zip(CAMPAIGNS, edge, edge[1:] + [1e9]): g = (G[i] >= lo) & (G[i] < hi); print(f"   Campaign {c}: {n[g].sum() / max(e[g].sum(), 1) ** .5:.1f} sigma, {1e6 * n[g].sum() / max(e[g].sum(), 1):.0f} +- {1e6 * max(e[g].sum(), 1) ** -.5:.0f} ppm, {g.sum()} dips")
        if name == "first": rows = [(name, CAMPAIGNS[int(np.searchsorted(edge, G[a], side="right")) - 1], f"{P:.4f}", f"{G[a]:.3f}", f"{1e6 * b / c:.0f}", f"{1e6 * c ** -.5:.0f}") for a, b, c in zip(i, n, e)]
        for d, (g, x) in M.items(): w = abs((g - T + P / 2) % P - P / 2) > .6 * D + d / 2; M[d] = g[w], x[:, w]
    with open(Path(__file__).with_name("transit_depths.csv"), "w", newline="") as h:
        h.write("signal,campaign,period_d,mid_time_bkjd,depth_ppm,error_ppm\n"); h.writelines(",".join(map(str, r)) + "\n" for r in rows)
