"""Tests of the planet candidate TIC 422288503 (K2 campaign 17). Everything is read from this folder.
tests.py fit | fitfree | fold | place | halves     (fit: planet fit with the full noise model, density of the star known; fitfree: density left free; fold: folded light and light curve; place: where is the light lost; halves: each half of the campaign searched by itself, the other half looked at only at the predicted times)"""
import os; [os.environ.setdefault(k, '1') for k in ('OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS')]
import json, sys, numpy as np; D = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, D); import phot; Q = json.load(open(D + 'settings.json')); U = Q['u']; c = Q['camp']
def light():
    """own light of the star: joint fit of star image, telescope and slow changes"""
    with np.load(D + 'pixels_c17.npz') as z: Z = {k: z[k] for k in z.files}
    O = [tuple(o) for o in Q['neighbours_x_y_G']]; off = tuple(Q['offset_px_and_width']); return None, O, off, Z, phot.Star(Z, O, off)
def pixels(Z, S, P, T0, d, extra=()):
    """dip in every pixel (e/s, positive = light lost) with the full error matrix of the pixels"""
    ok, p = phot.good(Z); p = p[ok]; t, C = Z['t'][ok], np.nan_to_num(Z['cube'][ok]).astype(float); ap = Z['ap']; n = np.sqrt(len(t)); yy, xx = np.mgrid[:ap.shape[0], :ap.shape[1]]; pp = p / p.std(0); img = np.median(C, 0); T = ap & (np.hypot(xx - S.x, yy - S.y) > 3) & (img > max(30, .002 * img.max())); X = [pp]
    if T.sum() >= 5: y = C[:, T].sum(1); U, W, _ = np.linalg.svd(C[:, T] / y[:, None] - (C[:, T] / y[:, None]).mean(0), full_matrices=False); X.append(U[:, :min(10, T.sum() - 1)] * n)
    B = np.concatenate(X, 1)[:, :6]; X.append(np.stack([B[:, i] * B[:, j] for i in range(B.shape[1]) for j in range(i, B.shape[1])], 1)); u, v = pp.T; X.append(np.stack([u ** i * v ** (m - i) for m in (3, 4) for i in range(m + 1)], 1)); X = np.concatenate(X, 1); X /= X.std(0) + 1e-9; ph = (t - T0 + P / 2) % P - P / 2; h = phot.shape(ph, d); a = ap & (np.hypot(xx - S.x, yy - S.y) < 5.2); Y = C[:, a]; num = 0; den = 0; V = 0; nb = 0
    for lo in np.arange(t[0], t[-1], 25.):
        w = (t >= lo) & (t < lo + 25)
        if w.sum() < 200: continue
        x = (t[w] - lo) / 25; Q, _ = np.linalg.qr(np.c_[np.cos(np.pi * x[:, None] * np.arange(int(50 / 1.5) + 1)), X[w]]); y = Y[w]; hh = h[w] - Q @ (Q.T @ h[w])
        for it in range(3):                         # single bad exposures of a pixel are pulled in, dips are far below this limit
            R = y - Q @ (Q.T @ y); e = 1.4826 * np.median(abs(R), 0) + 1e-9
            if it < 2: y = np.where(abs(R) > 7 * e, y - R + np.clip(R, -4 * e, 4 * e), y)
        num = num - hh @ R; den += hh @ hh; k = w.sum() // 3; Rm = np.clip(R, -5 * e, 5 * e)[:3 * k].reshape(k, 3, -1).mean(1); V = V + 3 * Rm.T @ Rm; nb += k
    V = V / nb / den; V[np.diag_indices_from(V)] *= 1.02; return a, num / den, V, xx, yy
def overlap(z, k):
    z = np.abs(z); a = np.zeros_like(z); f = z <= 1 - k; a[f] = np.pi * k * k; p = (z > 1 - k) & (z < 1 + k); q = z[p]; a[p] = k * k * np.arccos(np.clip((q * q + k * k - 1) / (2 * q * k), -1, 1)) + np.arccos(np.clip((q * q + 1 - k * k) / (2 * q), -1, 1)) - .5 * np.sqrt(np.clip((-q + k + 1) * (q + k - 1) * (q - k + 1) * (q + k + 1), 0, None)); return a
def f(t, P, T0, k, b, ar):
    s = (np.arange(9) - 4) / 9 * .02043; ph = 2 * np.pi * ((t[:, None] + s - T0) / P); x = ar * np.sin(ph); z = np.hypot(x, b * np.cos(ph)); z = np.where(np.cos(ph) > 0, z, 9.); m = np.sqrt(np.clip(1 - np.minimum(z, 1) ** 2, 0, 1)); return (overlap(z, k) / np.pi * (1 - U[0] * (1 - m) - U[1] * (1 - m) ** 2) / (1 - U[0] / 3 - U[1] / 6)).mean(1)
arr = lambda P, rho: 4.2083 * (P * P * rho) ** (1 / 3)
def fit(free=False):
    from scipy.optimize import minimize; r, O, off, Z, S = light(); B = [(a[0], K, K @ a[1]) for a, K in zip(S.L, S.K)]; rho0 = Q['M'] / Q['R'] ** 3; er = 1e6 if free else rho0 * np.hypot(Q['eM'] / Q['M'], 3 * Q['eR'] / Q['R']); hw = Q['hours'] / 48 + .035
    def gain(q):
        P, T0, k, b, rho = q; v = 0
        for t, K, z in B: ph = (t - T0 + P / 2) % P - P / 2; w = np.flatnonzero(abs(ph) < hw); h = -f(t[w], P, T0, k, b, arr(P, rho)); v += h @ K[np.ix_(w, w)] @ h - 2 * h @ z[w]
        return v
    def post(q): P, T0, k, b, rho = q; return 1e9 if not (0 < k < .5 and 0 <= b < 1 + k and (.02 if free else .2) * rho0 < rho < 6 * rho0 and abs(P - Q['P']) < .01 * Q['P']) else gain(q) + ((rho - rho0) / er) ** 2
    k0 = np.sqrt(Q['ppm'] * 1.2e-6); sp = .3 * Q['hours'] / 24 / 60; g = min((minimize(post, [Q['P'], Q['T0'], k0, b, rho0], method='Nelder-Mead', options=dict(maxfev=1500, xatol=1e-6, fatol=.01, initial_simplex=np.array([[Q['P'], Q['T0'], k0, b, rho0]] + [[Q['P'] + a, Q['T0'] + d, k0 + e, b + h, rho0 + s] for a, d, e, h, s in ((sp / 5, 0, 0, 0, 0), (0, .006, 0, 0, 0), (0, 0, .01, 0, 0), (0, 0, 0, .1, 0), (0, 0, 0, 0, .15 * rho0))]))) for b in (.15, .45, .75)), key=lambda r: r.fun); q = g.x; print('best', q.round(5), 'chi2 gained', round(gain(q), 1), flush=True)
    rng = np.random.default_rng(1); W = np.array([q + np.array([sp / 6, .001, .003, .08, .07 * rho0]) * rng.normal(size=5) for _ in range(24)]); W[:, 3] = abs(W[:, 3]); L = np.array([post(w) for w in W]); C = []
    for it in range(1500):
        for half in (0, 1): me, ot = np.arange(half, 24, 2), np.arange(1 - half, 24, 2); zz = (1 + rng.uniform(size=12)) ** 2 / 2; j = rng.choice(ot, 12); N = W[j] + zz[:, None] * (W[me] - W[j]); l = np.array([post(n) for n in N]); ok = np.log(rng.uniform(size=12)) < 4 * np.log(zz) - .5 * (l - L[me]); W[me[ok]] = N[ok]; L[me[ok]] = l[ok]
        if it >= 500: C.append(W.copy())
    C = np.concatenate(C); np.savez(D + ('chain_free.npz' if free else 'chain.npz'), C=C); show = lambda x: '%.6g  (%.6g to %.6g)' % tuple(np.percentile(x, (50, 16, 84))); n = len(C); Rs = np.random.default_rng(2).normal(Q['R'], Q['eR'], n); P, T0, k, b, rho = C.T; ar = arr(P, rho); T = P / np.pi * np.arcsin(np.sqrt(np.clip((1 + k) ** 2 - b * b, 0, None)) / ar) * 24; a = Q['M'] ** (1 / 3) * (P / 365.25) ** (2 / 3)
    for x, y in (('P (d)', P), ('T0 (BJD_TDB - 2457000)', T0 - 2167), ('size ratio', k), ('impact b', b), ('density (Suns)', rho), ('first to last contact (h)', T), ('size (Earth)', k * Rs * 109.2), ('light received (Earth = 1)', Q['R'] ** 2 * (Q['Teff'] / 5772) ** 4 / a ** 2), ('orbit / star radius', ar)): print(f'{x}: {show(y)}')
    print('light of the star in the weights', round(S.level, 2), 'x Gaia;', round(S.Ffit / S.F, 2), 'in the image fit; density expected', round(rho0, 1), '+-', round(er, 1))
def fold():
    r, O, off, Z, S = light(); C = np.load(D + 'chain.npz')['C']; q = np.median(C, 0); V = np.cov(C.T); m = round(-V[0, 1] / V[0, 0]); T = C[:, 1] + m * C[:, 0]; print('P %.6f +- %.6f d; BJD_TDB %.5f +- %.5f' % (q[0], C[:, 0].std(), np.median(T) + 2454833, T.std())); P, T0, k, b, rho = q; w2 = np.exp(2 * S.th[0]); t = np.concatenate([a[0] for a in S.L]); h = -f(t, P, T0, k, b, arr(P, rho)); y = np.concatenate([a[1] for a in S.L]); cl = []; i = 0
    for a, K in zip(S.L, S.K): n = len(a[0]); cl.append(h[i:i + n] + w2 * (K @ (a[1] - h[i:i + n]))); i += n
    cl = np.concatenate(cl); np.savetxt(D + f'light_c{c:02d}.csv', np.c_[t + 2454833, 1 + y, 1 + cl], delimiter=',', header='bjd_tdb,own_light_plus_const,noise_model_removed', comments='', fmt='%.6f'); p = (t - T0 + P / 2) % P - P / 2; H2 = min(.5, P / 2); e = 1.4826 * np.median(abs(cl[abs(p) > 1.5 * Q['hours'] / 24])); st = .007; g = abs(p) < H2; j = np.floor((p[g] + H2) / st).astype(int); n = np.bincount(j); xb, yb = np.bincount(j, p[g]) / n, np.bincount(j, cl[g]) / n; s = e / np.sqrt(n); o = abs(xb) > 1.5 * Q['hours'] / 24; yb -= np.average(yb[o], weights=1 / s[o] ** 2); np.savetxt(D + 'folded_light_curve.csv', np.c_[24 * xb, 1e6 * yb, 1e6 * s], delimiter=',', header='hours,flux_change_ppm,error_ppm', comments='', fmt='%.3f'); mb = np.array([f(np.array([u + T0]), P, T0, k, b, arr(P, rho))[0] for u in xb]); print(f'scatter of one exposure {1e6 * e:.0f} ppm; bins outside the dip: scatter {1e6 * yb[o].std():.0f}, formal error {1e6 * np.median(s):.0f} ppm; chi2 of the fit {(((yb + mb) / s) ** 2).sum():.0f} for {len(xb)} bins'); print([(round(24 * a, 1), int(1e6 * v), int(-1e6 * w)) for a, v, w in zip(xb, yb, mb) if abs(a) < .05])
def place():
    r, O, off, Z, S = light(); a, V0, V, xx, yy = pixels(Z, S, Q['P'], Q['T0'], Q['hours'] / 24); Vi = np.linalg.inv(V); c0 = V0 @ Vi @ V0; cd = np.array(Q['arcsec_per_px_matrix']); inv = np.linalg.inv(cd); E = np.arange(-3.6, 3.61, .15); M = np.zeros((len(E),) * 2); W = {}
    for w in (S.w - .05, S.w, S.w + .05):
        for i, e in enumerate(E):
            for j, n in enumerate(E): x, y = inv @ [e, n]; q = phot.psf(xx[a], yy[a], S.x + x, S.y + y, w); A = (q @ Vi @ V0) / (q @ Vi @ q); M[i, j] = c0 - max(A, 0) ** 2 * (q @ Vi @ q)
        W[w] = M.copy(); i, j = np.unravel_index(np.argmin(M), M.shape); print(f'image width {w:.2f} px: chi2 without dip {c0:.0f} for {a.sum()} pixels, on the star {M[len(E) // 2, len(E) // 2]:.1f}, best place {M.min():.1f} at {E[i]:+.2f}" east {E[j]:+.2f}" north')
    M = W[S.w]; R = np.hypot(*np.meshgrid(E, E, indexing='ij')); sc = max(1, M.min() / (a.sum() - 3)); print(f'errors enlarged so that the best place fits (x {sc ** .5:.2f}); chi2 above the best, in the best direction:', [(round(float(r), 1), round(float((min(M[(R > r - .08) & (R < r + .08)]) - M.min()) / sc), 1)) for r in np.arange(.3, 3.4, .3)])
    dx, dy = S.x - Z['xy'][0], S.y - Z['xy'][1]; print('place of the star itself on the average image: %+.2f, %+.2f px from the catalogue; offset predicted from the targets around %+.2f, %+.2f; width %.2f (predicted %.2f)' % (dx, dy, off[0], off[1], S.w, off[2])); T = [('this star', *Z['xy'])] + [(f'G {m:.1f}', x, y) for x, y, m in O if np.hypot(x + dx - S.x, y + dy - S.y) < 7.5 and m < 20.3]; A = np.stack([phot.psf(xx[a], yy[a], x + dx, y + dy, S.w) for _, x, y in T], 1); N = np.linalg.inv(A.T @ Vi @ A); u = N @ (A.T @ Vi @ V0); print('all may lose light at once (e/s):', [(t[0], f'{np.hypot(t[1] - T[0][1], t[2] - T[0][2]) * 3.98:.1f}"', f'{v:.1f} +- {s * sc ** .5:.1f}') for t, v, s in zip(T, u, np.sqrt(np.diag(N)))])
def halves(M):
    lo, hi = M[0][2], M[0][2] + M[0][1] * M[0][3].shape[1]; mid = (lo + hi) / 2; o = [[], []]
    for d, st, l, X in M: i = int((mid - d - l) / st) + 1; j = int((mid + d - l) / st) + 1; o[0].append((d, st, l, X[:, :i])); o[1].append((d, st, l + j * st, X[:, j:]))
    return o
def strength(W, P, T0, d): t, n, e = phot.dips(W, P, T0, d); return float(n.sum() / np.sqrt(e.sum())) if len(n) else 0.
def test(M):
    Q = halves(M); f = [phot.search(q, pmax=30., pmin=.6) for q in Q]; r = []
    for a in (0, 1):
        s, P, T0, d = f[a]; B = Q[1 - a]
        if s <= 0: r.append((0., 0., 0., 0.)); continue
        x = next(x for x in Q[a] if x[0] == d); y = next(x for x in B if x[0] == d); L = x[1] * x[3].shape[1]; n = max(len(phot.dips(Q[a], P, T0, d)[0]), 1); k = abs((y[2] + y[1] * y[3].shape[1] / 2 - T0) / P); dt = k * d * P / (L * np.sqrt(n)) + d / 4; r.append((round(s, 2), round(P, 5), round(max(strength(B, P, T0 + u, d) for u in np.arange(-dt, dt + 1e-9, d / 8)), 2), round(24 * d, 1)))
    same = r[0][1] > 0 and r[1][1] > 0 and abs(r[0][1] / r[1][1] - 1) < .003; return dict(first=r[0], second=r[1], same=bool(same), PASS=bool(same and min(r[0][2], r[1][2]) >= 6))
if __name__ == '__main__':
    s = sys.argv[1]
    if s == 'halves': print(test(light()[4].grid()))
    else: fit(True) if s == 'fitfree' else globals()[s]()
