"""Light of a faint star next to a K2 target, from the target's pixel cut-out, and the dip search in it.
 1. The star's light comes from a fit of its own image shape in every exposure (pointing taken out) with the pixel weights that give the least noise.
 2. One joint model of white noise, slow changes, pixel terms, telescope roll and dip, so that no cleaning step can eat or make a dip. The pixel terms come from the target's pixels only.
 3. Light in units of the star's own light (Gaia G).
Needs the small C library: gcc -O3 -march=haswell -fno-math-errno -shared -o k2c_fast.dll k2c_fast.c -lm"""
import ctypes, os
import numpy as np
from scipy.linalg import cholesky, solve_triangular
from scipy.linalg.lapack import dpotrf, dpotri
from scipy.ndimage import median_filter
from scipy.optimize import minimize
from scipy.special import erf
BAD = sum(1 << b for b in (0, 1, 2, 3, 4, 5, 6, 8, 11, 12, 13, 15, 16, 20)); RN = .96; DUR = (1., 1.5, 2.4, 3.6); LOW, QUIET, PMAX = 8., 7., 34.
FG = lambda g: 1.88e5 * 10 ** (-.4 * (g - 12))          # e/s of a star of Gaia magnitude g (measured on 597 nearly undisturbed neighbour stars: 1.08 x the Kp formula, no colour term)
_c = ctypes.CDLL(os.path.dirname(os.path.abspath(__file__)) + '/k2c_fast.dll'); _d = np.ctypeslib.ndpointer(np.float64, flags='C'); _f = np.ctypeslib.ndpointer(np.float32, flags='C'); _i, _D = ctypes.c_int, ctypes.c_double
_c.dipgrid.argtypes = [_d, _i, _d, _d, _d, _i, _D, _D, _d, _d]; _c.dipgrid.restype = None; _c.fold.argtypes = [_f, _f, _i, _D, _d, _i, _i, _f, ctypes.c_void_p]; _c.fold.restype = None; _j = np.ctypeslib.ndpointer(np.int32, flags='C'); _c.covar.argtypes = [_j, _d, _d, _d, _d, _i, _D, _D, _D, _D, _d]; _c.covar.restype = None; _c.mirror.argtypes = [_d, _i]; _c.mirror.restype = None
def psf(xx, yy, x0, y0, s):
    """share of a star's light in each pixel: Gaussian over the pixel area (91.5%) + faint wide wing (8.5%)"""
    r = s * 2 ** .5; g = lambda a, b: .5 * (erf((a - b + .5) / r) - erf((a - b - .5) / r)); return .915 * g(xx, x0) * g(yy, y0) + .085 / (8 * np.pi) * (1 + ((xx - x0) ** 2 + (yy - y0) ** 2) / 4) ** -1.5
def shape(x, D):
    u = np.abs(x[..., None] + np.linspace(-.5, .5, 7) * .0204); return np.clip((D / 2 - u) / (.1 * D) + .5, 0, 1).mean(-1)
def quiet(f, w=49): return f - median_filter(f, w, mode='nearest')
def scatter(f, n=4):
    r = quiet(f); s = 1.4826 * np.median(abs(r)); r = np.clip(r, -4 * s, 4 * s); k = len(r) // n; return 1.4826 * np.median(abs(r[:n * k].reshape(k, n).mean(1)))
def good(Z):
    t, q, ap = Z['t'], Z['q'], Z['ap']; ok = np.isfinite(t) & (t > 0) & ((q & BAD) == 0) & np.isfinite(Z['p1']) & np.isfinite(Z['p2']); ok[ok] &= np.isfinite(Z['cube'][ok][:, ap]).all(1)
    p = np.c_[Z['p1'], Z['p2']].astype(float); p -= np.median(p[ok], 0); r = np.hypot(*p.T); ok &= ~(r > 6 * np.median(r[ok]) + .3); return ok, p
def place(img, ap, xy, g, others=(), off=(0., 0., .5)):
    """position, width and light of the star on the average image: own image + known neighbours (others: x, y, G; the target too) + smooth background.
    off: offset between catalogue and image and image width, predicted from the targets around (offs.py); the star may differ by about 0.08 px, 0.04 in width and 20% in light"""
    ny, nx = ap.shape; yy, xx = np.mgrid[:ny, :nx]; sh = np.array(off[:2]); so, w0 = .08, off[2]
    a = ap & (np.hypot(xx - xy[0] - sh[0], yy - xy[1] - sh[1]) < 3.7); X, Y, I = xx[a], yy[a], img[a]; W = 1 / np.sqrt(np.clip(I, 0, None) + 30 + (.1 * I) ** 2); near = [o for o in others if .15 < np.hypot(o[0] - xy[0], o[1] - xy[1]) < 5.5]; F = np.array([FG(g)] + [FG(o[2]) for o in near]); n = len(F); H = np.where(F > 2e4, 1e3, .2) * F; u, v = (X - xy[0]) / 3, (Y - xy[1]) / 3; B = [np.ones(len(X)), u, v, u * u, u * v, v * v]
    def sol(q): A = np.stack([psf(X, Y, x + q[0], y + q[1], q[2]) for x, y in [tuple(xy)] + [tuple(o[:2]) for o in near]] + B); M = np.r_[(A * W).T, np.eye(len(A))[:n] / H[:, None]]; z = np.r_[I * W, F / H]; c = np.linalg.lstsq(M, z, rcond=None)[0]; return c, M @ c - z
    def f(q):
        if abs(q[:2] - sh).max() > .4 or not .33 < q[2] < .95: return 1e9
        c, r = sol(q); return r @ r + ((q[:2] - sh) ** 2).sum() / so ** 2 + ((q[2] - w0) / .04) ** 2 + 1e3 * max(0, -c[0]) / F[0]
    r = min((minimize(f, [sh[0] + dx, sh[1] + dy, w0], method='Nelder-Mead', options=dict(maxfev=160, xatol=.01, fatol=1e-2)) for dx, dy in ((0, 0), (.1, .1), (-.1, -.1))), key=lambda r: r.fun); q = r.x; c, _ = sol(q); return xy[0] + q[0], xy[1] + q[1], float(q[2]), float(c[0]), bool(.5 < c[0] / F[0] < 2.)
def inv(A):
    """inverse of a covariance of which the upper triangle (row order) is filled; None if it fails; A is overwritten"""
    c, i = dpotrf(A.T, lower=1, clean=0, overwrite_a=1)
    if i: return None
    c, i = dpotri(c, lower=1, overwrite_c=1); K = np.ascontiguousarray(c.T); _c.mirror(K, len(K)); return K
class Star:
    def __init__(s, Z, others=(), off=(0., 0., .5), quick=70):
        ok, p = good(Z); t, C, p = Z['t'][ok], np.nan_to_num(Z['cube'][ok]).astype(float), p[ok]; ap = Z['ap']; ny, nx = ap.shape; yy, xx = np.mgrid[:ny, :nx]; img = np.median(C, 0); img[~ap] = np.nan; g = float(Z['g']); s.F = FG(g)
        s.x, s.y, s.w, s.Ffit, s.seen = place(img, ap, Z['xy'], g, others, off); d = np.hypot(xx - s.x, yy - s.y); n = np.sqrt(len(t))
        T = ap & (d > 3.) & (np.nan_to_num(img) > max(30, .002 * np.nanmax(img))); T &= np.nan_to_num(img) >= np.sort(np.nan_to_num(img)[T])[::-1][:40].min() if T.any() else False; pp = p / p.std(0)
        if T.sum() >= 5:
            y = C[:, T].sum(1); P = C[:, T] / y[:, None]; U, W, _ = np.linalg.svd(P - P.mean(0), full_matrices=False); k = min(12, T.sum() - 1); X1 = U[:, :k] * W[:k] / W[0] * n; ft = quiet(y / np.median(y)); ft = np.clip(ft, -6 * ft.std(), 6 * ft.std()); X1 = np.c_[X1, ft / ft.std(), pp]
        else: X1 = pp
        B = np.c_[pp, X1[:, :-2][:, :4]]; k = B.shape[1]; X2 = np.stack([B[:, i] * B[:, j] for i in range(k) for j in range(i, k)], 1); u, v = pp.T; X3 = np.stack([u ** i * v ** j for n_ in (2, 3, 4) for i in range(n_ + 1) for j in [n_ - i]], 1); X3 /= X3.std(0); U, W, _ = np.linalg.svd(X2 - X2.mean(0), full_matrices=False); X2 = U[:, :15] * W[:15] / W[0] * n
        # weights of the pixels: pointing and slow changes taken out of every pixel, then the combination with the least 1.5-h noise that keeps the star's own light at full strength
        seg = np.linspace(t[0], t[-1] + 1e-6, max(1, int(round(np.ptp(t) / 25))) + 1); seg = [np.flatnonzero((t >= lo) & (t < hi)) for lo, hi in zip(seg[:-1], seg[1:])]; seg = [w for w in seg if len(w) > 200]
        a = ap & (d < 3.3); D = C[:, a]; P = psf(xx[a], yy[a], s.x, s.y, s.w); V = np.zeros((a.sum(),) * 2); nb = 0
        for w in seg:
            x = (t[w] - t[w][0]) / np.ptp(t[w]); q, _ = np.linalg.qr(np.c_[np.cos(np.pi * x[:, None] * np.arange(int(2 * np.ptp(t[w]) / 1.5) + 1)), X1[w], X2[w], X3[w]]); Y = D[w]
            for it in range(3):
                R = Y - q @ (q.T @ Y); e = 1.4826 * np.median(abs(R), 0) + 1e-9; big = abs(R) > 5 * e
                if it < 2: Y = np.where(big, Y - R + np.clip(R, -3 * e, 3 * e), Y)
            R = np.clip(R, -5 * e, 5 * e); k = len(w) // 3; R = R[:3 * k].reshape(k, 3, -1).mean(1); V += R.T @ R; nb += k
        V /= nb; V[np.diag_indices_from(V)] += .02 * np.diag(V) + .05; w = np.linalg.solve(V, P); s.v = 1 / np.sqrt(P @ w) / s.F; w /= P @ w; y = D @ w / s.F; s.weights = (a, w); s.level = float(np.median(y)); s.how = (int(a.sum()), round(float(abs(w).sum()), 2)); j = np.linalg.svd(p - p.mean(0), full_matrices=False)[0][:, 0]; j = j / j.std()
        L = [[t[w], y[w] - np.median(y[w]), X1[w], X2[w], j[w]] for w in seg]
        s.L = L; dt = np.concatenate([np.diff(b[1]) for b in L]); w0 = 1.4826 * np.median(abs(dt - np.median(dt))) / 1.414; v0 = max(np.std(np.concatenate([np.clip(b[1], -9 * w0, 9 * w0) for b in L])), .5 * w0); th = np.log([w0, v0, 1.5, .3 * v0, .1 * v0, .3 * v0]); s.lo, s.hi = th - 4, th + 3; mid = len(L) // 2; s.Q = [s.prep(b) for b in L]
        h = max(0, len(L[mid][0]) // 2 - 320); h = slice(h, h + 640)      # settings of the noise model: from the middle fortnight
        for rnd in range(2):
            bm = [q[h] for q in L[mid]]; Qm = [np.ascontiguousarray(q[h, h]) for q in s.Q[mid]]; r = minimize(lambda q: s.nll(bm, Qm, q), th, method='Nelder-Mead', options=dict(maxfev=quick if rnd == 0 else 40, xatol=.05, fatol=.5, initial_simplex=np.vstack([th] + [th + (.8 if rnd == 0 else .3) * np.eye(6)[i] for i in range(6)]))); th = np.clip(r.x, s.lo, s.hi); K = []
            for i, b in enumerate(L):                       # single exposures far off when all others predict them; anything far too bright
                k = s.icov(s.Q[i], th); z = k @ b[1]; u = z / np.sqrt(np.diag(k)); nb = np.maximum(-np.r_[0, u[:-1]], -np.r_[u[1:], 0]); bad = (u > 4.5) | ((u < -4.5) & (nb < 2)); K.append(k)
                if bad.any(): b[:] = [q[~bad] for q in b]; s.Q[i] = tuple(np.ascontiguousarray(q[~bad][:, ~bad]) for q in s.Q[i]); K[-1] = None
        s.th = th; s.K = [k if k is not None else s.icov(q, th) for k, q in zip(K, s.Q)]; s.Q = None; s.z = [k @ b[1] for k, b in zip(s.K, L)]; s.chi = np.sqrt(np.mean([b[1] @ z / len(z) for b, z in zip(L, s.z)]))
    def prep(s, b):
        t, y, X1, X2, j = b; lag = np.rint(t / .0204322).astype(np.int32); lag = abs(lag[:, None] - lag[None]); D = j[:, None] - j[None]; D *= D; D /= -2 * .35 ** 2; D -= (lag * .0204322) ** 2 / 200; return lag, X1 @ X1.T / X1.shape[1], X2 @ X2.T / X2.shape[1], np.exp(D, out=D)
    def cov(s, Q, th):
        """white noise + slow changes (Matern 3/2, looked up by the number of exposures between two moments) + pixel terms + roll"""
        w, v, tau, a1, a2, ar = np.exp(th); n = len(Q[0]); q = np.arange(Q[0].max() + 1 if n < 700 else 4500) * (.0204322 * 3 ** .5 / tau); K = np.empty((n, n)); _c.covar(*Q, (1 + q) * np.exp(-q) * v * v + (10 * v) ** 2, n, a1 * a1, a2 * a2, ar * ar, w * w, K); return K
    def icov(s, Q, th):
        K = inv(s.cov(Q, th))
        if K is None: K = s.cov(Q, th); K = np.linalg.inv(np.triu(K) + np.triu(K, 1).T)
        return K
    def nll(s, b, Q, th):
        if (th < s.lo).any() or (th > s.hi).any(): return 1e9
        c, i = dpotrf(s.cov(Q, th).T, lower=1, clean=0, overwrite_a=1)
        if i: return 1e9
        u = solve_triangular(c, b[1], lower=True, check_finite=False); return .5 * u @ u + np.log(np.diag(c)).sum()
    def grid(s, durs=DUR):
        lo, hi = s.L[0][0][0], s.L[-1][0][-1]; out = []
        for D in durs:
            d = D / 24; st = d / 6; T = np.arange(lo, hi, st); X = np.zeros((2, len(T)))
            for b, K, z in zip(s.L, s.K, s.z): _c.dipgrid(np.ascontiguousarray(b[0]), len(z), np.ascontiguousarray(K), np.ascontiguousarray(z), T, len(T), d, .7 * d / .0204, X[0], X[1])
            X[:, :int(1. / st)] = 0; out.append((d, st, lo, X))
        return out
# ---- search: 3 or more dips, 1 to 34 d; first a half-as-fine pass over everything, then the best places at full fineness
def fold(X, st, per, nmin=3, pos=True): o, q = np.zeros(len(per), 'f4'), np.zeros(len(per), 'f4'); _c.fold(np.ascontiguousarray(X[0], 'f4'), np.ascontiguousarray(X[1], 'f4'), X.shape[1], st, np.ascontiguousarray(per, float), len(per), nmin, o, q.ctypes.data if pos else None); return o, q
def search(M, pmax=PMAX, pmin=1.):
    best = (0., 0., 0., 0.)
    for d, st, lo, X in M:
        span = st * X.shape[1]; h = .3 * d / span; per = np.exp(np.arange(np.log(pmin), np.log(pmax), 2 * h)); o, _ = fold(X[:, ::2], 2 * st, per, pos=False); top = []
        for k in np.argsort(o)[::-1][:400]:
            if all(abs(np.log(per[k] / per[q])) > 8 * h for q in top): top.append(k)
            if len(top) == 4: break
        if not top or o[top[0]] < .8 * best[0]: continue
        pf = np.concatenate([per[k] * np.exp(np.arange(-4, 5) * h) for k in top]); o, q = fold(X, st, pf); i = int(np.argmax(o))
        if o[i] > best[0]: best = (float(o[i]), float(pf[i]), lo + float(q[i]), d)
    return best
def dips(M, P, T, d):
    X = next(x for x in M if x[0] == d); _, st, lo, Y = X; k = np.arange(np.ceil((lo - T) / P), np.floor((lo + st * Y.shape[1] - T) / P) + 1); i = np.round((T + k * P - lo) / st).astype(int); g = (i >= 0) & (i < Y.shape[1]); i, k = i[g], k[g]; g = Y[1, i] > 0; return T + k[g] * P, Y[0, i[g]], Y[1, i[g]]
def cut(M, P, T, H):
    out = []
    for d, st, lo, X in M: G = lo + st * np.arange(X.shape[1]); X = X.copy(); X[:, abs((G - T + P / 2) % P - P / 2) < H + d / 2] = 0; out.append((d, st, lo, X))
    return out
def drop1(M, b): t, n, e = dips(M, b[1], b[2], b[3]); j = np.argmax(n / np.sqrt(e)) if len(n) else 0; n, e = np.delete(n, j), np.delete(e, j); return float(n.sum() / np.sqrt(e.sum())) if len(n) else 0.
def two(M):
    """the two strongest signals: S, P, t0, hours, rest without best dip / S, number of dips, chi2 of the depths, depth (ppm of the star's own light)"""
    R, out = M, []
    for _ in range(2):
        b = search(R)
        if b[0] <= 0: break
        t, n, e = dips(R, b[1], b[2], b[3])
        if not len(n): break
        d = n.sum() / e.sum(); out.append((round(b[0], 3), round(b[1], 5), round(b[2], 4), round(24 * b[3], 2), round(drop1(R, b) / b[0], 3), len(n), round(float((e * (n / e - d) ** 2).sum()), 2), round(1e6 * d)))
        if b[0] < LOW: break
        R = cut(R, b[1], b[2], b[3] * .6)
    return out
def clean(x): c = x[1] / .24517; return x[0] >= LOW and x[4] > .65 and x[5] >= 3 and x[6] < 3 * x[5] and not abs(c - round(c)) * 69 / x[1] < .35
def turn(M): return [(d, st, lo, np.stack([-X[0], X[1]])) for d, st, lo, X in M]
def scr(M, seed):
    """scrambled version: 7-day blocks, each slid round by its own amount"""
    cutp = np.random.default_rng(seed).uniform(.1, .9, 40); W = []
    for d, st, lo, X in M:
        Y = X.copy(); w = int(7 / st)
        for q, i in enumerate(range(0, X.shape[1], w)): blk = X[:, i:i + w]; Y[:, i:i + w] = np.roll(blk, int(cutp[q] * blk.shape[1]), axis=1)
        W.append((d, st, lo, Y))
    return W
