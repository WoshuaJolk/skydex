"""Pan-STARRS images (hips2fits, CDS) of TIC 422288503: the star is taken away with the average image of other stars in the field; what is left within 4 arcsec, and how faint a neighbour would have shown"""
import io, sys, urllib.request, urllib.parse, threading, warnings, numpy as np; warnings.filterwarnings('ignore'); from astropy.io import fits; from scipy.ndimage import shift, maximum_filter, median_filter; from scipy.optimize import minimize
S = {'TIC 422288503': (202.779038, -12.470131)}; I = {}; px = .25; NN = {'TIC 422288503': 1401}
def get(n, b):
    ra, dec = S[n]; N = NN[n]; u = 'https://alasky.cds.unistra.fr/hips-image-services/hips2fits?' + urllib.parse.urlencode(dict(hips=f'CDS/P/PanSTARRS/DR1/{b}', ra=ra, dec=dec, fov=N * px / 3600, width=N, height=N, projection='TAN', format='fits'))
    for _ in range(3):
        try: I[n, b] = np.squeeze(fits.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'python-research'}), timeout=60).read()))[0].data).astype(float); return
        except Exception as e: I[n, b] = repr(e)[:150]
T = [threading.Thread(target=get, args=(n, b), daemon=True) for n in S for b in 'riz']; [t.start() for t in T]; [t.join(100) for t in T]
w = 16; yy, xx = np.mgrid[-w:w + 1, -w:w + 1]
def cen(m, x, y):
    for _ in range(4): a = m[y - 3:y + 4, x - 3:x + 4]; a = a - np.median(m[y - w:y + w + 1, x - w:x + w + 1]); a = np.clip(a, 0, None); g = np.mgrid[-3:4, -3:4]; dy, dx = [(q * a).sum() / a.sum() for q in g]; ny, nx = int(round(y + dy)), int(round(x + dx)); 
    return x + dx, y + dy
for i, n in enumerate(S):
    N = NN[n]
    for j, b in enumerate('riz'):
        m = I.get((n, b))
        if not isinstance(m, np.ndarray): print(n, b, m); continue
        m = np.nan_to_num(m, nan=np.nanmedian(m)); m = 2 * np.sinh(m / 1.0857362)        # Pan-STARRS stacks are stored on an asinh scale: back to brightness
        bg = np.median(m); sg = 1.4826 * np.median(abs(m - bg)); c = N // 2; pk = m[c - 4:c + 5, c - 4:c + 5]; q = np.unravel_index(np.argmax(pk), pk.shape); x0, y0 = c - 4 + q[1], c - 4 + q[0]; f0 = m[y0, x0] - bg; mx = maximum_filter(m, 25); P = []
        for y, x in zip(*np.where((m == mx) & (m - bg > .12 * f0) & (m - bg < 8 * f0))):
            if min(x, y, N - 1 - x, N - 1 - y) < 25 or (abs(x - x0) < 3 and abs(y - y0) < 3): continue
            X, Y = cen(m, x, y); s = shift(m[y - w - 2:y + w + 3, x - w - 2:x + w + 3] - bg, (y - Y, x - X), order=3)[2:-2, 2:-2]; s -= np.median(s[np.hypot(xx, yy) > 13]); P.append(s / s[np.hypot(xx, yy) < 4].sum())
        if len(P) < 4: print(n, b, 'too few comparison stars', len(P)); continue
        P = np.array(P); q0 = np.hypot(xx, yy) * px < 4
        for keep in (.6, .6, .6): psf = np.median(P, 0); dv = np.sqrt((((P - psf) / psf.max())[:, q0] ** 2).mean(1)); P = P[np.argsort(dv)[:max(10, int(keep * len(P)))]]
        psf = np.median(P, 0); dv = np.sort(np.sqrt((((P - psf) / psf.max())[:, q0] ** 2).mean(1))); r2 = np.hypot(xx, yy); X, Y = cen(m, x0, y0)
        def left(q, st, ps):
            z = shift(st, (-q[1], -q[0]), order=3)[2:-2, 2:-2]; u = r2 < 5; A = np.c_[ps[u], np.ones(u.sum())]; k = np.linalg.lstsq(A, z[u], rcond=None)[0]; return float((((z - k[0] * ps - k[1])[r2 < 7]) ** 2).sum()) / k[0] ** 2
        def centre(st, ps, q0): return minimize(left, q0, args=(st, ps), method='Nelder-Mead', options=dict(maxfev=90, xatol=.005, fatol=1e-9)).x
        cut = lambda x, y: m[y - w - 2:y + w + 3, x - w - 2:x + w + 3] - bg; P = np.array([shift(np.pad(z, 2, mode='edge'), (-q[1], -q[0]), order=3)[2:-2, 2:-2] for z in P for q in [centre(np.pad(z, 2, mode='edge'), psf, (0., 0.))]]); P /= P[:, r2 < 4].sum(1)[:, None, None]; psf = np.median(P, 0); q = centre(cut(x0, y0), psf, (X - x0, Y - y0)); X, Y = x0 + q[0], y0 + q[1]; s = shift(cut(x0, y0), (-q[1], -q[0]), order=3)[2:-2, 2:-2]; A = np.c_[psf[r2 < 5], np.ones((r2 < 5).sum())]; k = np.linalg.lstsq(A, s[r2 < 5], rcond=None)[0]; R = (s - k[0] * psf - k[1]) / (k[0] * psf.max()); Ps = 1.4826 * np.median(abs(P / P[:, w:w + 1, w:w + 1] - psf / psf.max()), 0); e = np.hypot(Ps, sg / (k[0] * psf.max())); 
        lim = [(u, round(float(-2.5 * np.log10(3 * np.median(e[abs(r2 * px - u) < .2]) + 1e-9)), 1)) for u in (.7, 1., 1.3, 1.7, 2.2, 3.)]; o = np.argsort(np.where((r2 * px < 4) & (r2 * px > .6), R / e, -9), axis=None)[::-1]; got = []
        for z in o:
            y, x = np.unravel_index(z, R.shape)
            if R[y, x] / e[y, x] < 4 or len(got) > 4: break
            if all(np.hypot(y - a, x - d) > 4 for a, d, *_ in got): got.append((y, x, round(float(R[y, x] / e[y, x]), 1), round(float(-2.5 * np.log10(R[y, x])), 1)))
        own = np.sqrt((R[q0] ** 2).mean()); print(f'   {n} {b}: average leftover within 4 arcsec {own:.4f} of the peak; the clean comparison stars {dv[0]:.4f} to {dv[-1]:.4f}')
        print(f'{n} {b}: {len(P)} comparison stars; width of the image {2 * np.sqrt((psf > psf.max() / 2).sum() / np.pi) * px:.2f}"; star {np.hypot(X - c, Y - c) * px:.2f}" from the given place; left over (east, north, sigma, magnitudes fainter):', [(round(float(-(x - w) * px), 1), round(float((y - w) * px), 1), a, d) for y, x, a, d in got], '| neighbour seen at 3 sigma if at most so many mag fainter:', lim)
