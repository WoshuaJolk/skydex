"""pix2.py EPIC C P T0 D [C P T0 D ...] : which star loses the light, for weak signals.  Like pix.py, but with the full noise covariance between the pixels (pointing jitter moves light from one pixel to the next, so the errors of neighbouring pixels belong together):
the same dip is fitted at 1,200 other periods and phases; from these amplitudes the covariance; then every place is fitted with the image shape (generalised least squares). Several campaigns are added up."""
import numpy as np, sys, warnings; warnings.filterwarnings('ignore'); import pix, common as K, phot
from astropy.wcs import WCS
def look(x, C, P, T, D, n=1200, seed=1, say=print):
    k = f'c{C:02d}'; h = pix.tpf(x, k); d = h[1].data; t = d['TIME'].astype('f8'); q = d['QUALITY']; Fl = d['FLUX'].astype('f8'); p = np.c_[d['POS_CORR1'], d['POS_CORR2']].astype('f8'); ap = np.isfinite(Fl).mean(0) > .5; ok = np.isfinite(t) & ((q & phot.BAD) == 0) & np.isfinite(p).all(1); ok[ok] &= np.isfinite(Fl[ok][:, ap]).all(1); t, Fl, p = t[ok], Fl[ok], p[ok]; p = np.c_[p, (t - t[0]) / 40]; img = np.where(ap, np.median(Fl, 0), np.nan)
    yy, xx = np.nonzero(ap); s = np.maximum(np.median(Fl, 0)[ap], 50.); R = K.flat(((Fl[:, ap] - np.median(Fl, 0)[ap]) / s + 1).T.astype('f4'), t, p, True); ok = np.isfinite(R).all(0); R, t = R[:, ok] * s[:, None], t[ok]; sc = K.sig(R); R = np.clip(R, -5 * sc[:, None], 5 * sc[:, None])
    # whiten in time: the summed light must not carry single wild exposures
    tot = R.sum(0); st = 1.4826 * np.median(abs(tot)); g = abs(tot) < 4 * st; R, t = R[:, g], t[g]
    def amp(P, T): m = K.shape((t - T + P / 2) % P - P / 2, D); w = m - m.mean(); return -(R @ w) / (w @ w)
    L = amp(P, T); r = np.random.default_rng(seed); A = []
    while len(A) < n:
        f = 1 / P * r.uniform(.8, 1.25)
        if min(abs(f * P * a - b) for a in (1, 2) for b in (1, 2)) > .02: A.append(amp(1 / f, t[0] + r.uniform(0, 1 / f)))
    A = np.array(A); V = np.cov(A.T); V += np.diag(np.diag(V)) * .02; W = np.linalg.inv(V) * (n - len(L) - 2) / (n - 1); w = WCS(h[2].header); ra, de, km = h[0].header['RA_OBJ'], h[0].header['DEC_OBJ'], h[0].header.get('KEPMAG'); G = [g for g in pix.gaia(ra, de) if np.isfinite(g[5]) and g[5] < 20.5]; yr = 2015.0 + (np.median(t) + 2454833 - 2457023.5) / 365.25 - 2016; S = []
    for g in G: X, Y = w.all_world2pix([[g[1] + np.nan_to_num(g[3]) * yr / 3.6e6 / np.cos(np.radians(g[2])), g[2] + np.nan_to_num(g[4]) * yr / 3.6e6]], 0)[0]; S.append((X, Y, g[5], g))
    x0 = w.all_world2pix([[ra, de]], 0)[0]; me = min(S, key=lambda q: np.hypot(q[0] - x0[0], q[1] - x0[1]) + .25 * abs(q[2] - (km or q[2]))); O = [q[:3] for q in S if q is not me]; X, Y, wd, fl, seen = phot.place(img, ap, me[:2], me[2], O, (0., 0., .5)); dx, dy = X - me[0], Y - me[1]
    def fit(a, b, L=L): m = phot.psf(xx, yy, a, b, wd); v = m @ W @ m; c = m @ W @ L / v; return L @ W @ L - c * c * v, c, 1 / np.sqrt(v)
    B = []
    for a, b, m, g in S: c = fit(a + dx, b + dy); B.append((c[0], 'TARGET' if g is me[3] else f'G {m:.1f}', round(float(np.hypot(a - me[0], b - me[1])) * 3.98, 1), c[1] / c[2], 1e6 * c[1] / phot.FG(m), 1e6 * c[2] / phot.FG(m), g[0]))
    # free place: offsets from the target in arcsec east/north so that campaigns can be added
    M = np.array(w.pixel_scale_matrix); gx, gy = np.meshgrid(np.arange(-12, 12.1, .5), np.arange(-12, 12.1, .5)); e = np.linalg.solve(M, np.stack([gx.ravel(), gy.ravel()]) / 3600); Q = np.array([fit(X + a, Y + b)[0] if xx.min() - .5 < X + a < xx.max() + .5 and yy.min() - .5 < Y + b < yy.max() + .5 else np.nan for a, b in e.T]).reshape(gx.shape); n0 = L @ W @ L
    say(f'EPIC {x} {k}: {ap.sum()} pixels, {len(t)} exposures, target G {me[2]:.2f} at x {X:.2f} y {Y:.2f}, light {fl / phot.FG(me[2]):.2f} of Gaia, width {wd:.2f} | chi2 without dip {n0:.1f}'); B.sort(key=lambda q: q[0])
    for q in B[:5]: say(f'   chi2 {q[0]:6.1f}  {q[1]:7s} {q[2]:5.1f}" away  dip {q[3]:5.1f} sigma = {q[4]:.0f} +- {q[5]:.0f} ppm of its light  Gaia {q[6]}')
    i = np.nanargmin(Q); say(f'   best free place {np.nanmin(Q):.1f} at {gx.ravel()[i]:+.1f}" east {gy.ravel()[i]:+.1f}" north'); return gx, gy, Q, n0, B
if __name__ == '__main__':
    a = sys.argv[2:]; T = [look(int(sys.argv[1]), int(a[i]), *map(float, a[i + 1:i + 4])) for i in range(0, len(a), 4)]
    if len(T) > 1:
        gx, gy = T[0][:2]; Q = sum(x[2] for x in T); i = np.nanargmin(Q); c = Q[(gx == 0) & (gy == 0)][0]; z = Q - np.nanmin(Q); print(f'together: chi2 without dip {sum(x[3] for x in T):.1f}, at the target {c:.1f}, best free place {np.nanmin(Q):.1f} at {gx.ravel()[i]:+.1f}" east {gy.ravel()[i]:+.1f}" north; places within 2.3 / 6.2 / 11.8 of the best: up to {np.hypot(gx, gy)[z < 2.3].max():.1f}" / {np.hypot(gx, gy)[z < 6.2].max():.1f}" / {np.hypot(gx, gy)[z < 11.8].max():.1f}" from the target')
