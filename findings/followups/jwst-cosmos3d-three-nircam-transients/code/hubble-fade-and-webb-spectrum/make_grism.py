"""make_grism.py FOLDER : builds grism_2d.npz, the spectrum image of the transient, from public Webb files:
six F444W grism exposures of visit 5893-019-007 (jw05893019007_02101_0000[1-6]_nrcalong_rate.fits and _cal.fits) and, for the light of the neighbours, the F444W image taken before
the transient (jw01727-o026_t098_nircam_clear-f444w_i2d.fits, 6 January 2024) with the F356W image of 5893-019 (x 0.72, transient cut out) where that has no data.
The pixel-to-pixel pattern (flat field) is the median of 24 grism exposures of the same observation (visits 001, 003, 005, 007), each divided by its sky.
Every exposure is straightened along the trace of the transient (rows = pixels across, columns = wavelength). No neighbour is fitted: each pixel of the image is dispersed with a flat spectrum."""
import sys, warnings, numpy as np; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from jwst import datamodels
from scipy.ndimage import map_coordinates, uniform_filter1d; from scipy.interpolate import RectBivariateSpline, CubicSpline
RA, DE = 150.2997821, 2.4189842; D = sys.argv[1] + '/'; NY = 80; LAM = np.arange(3.9, 4.9, .000979); PIX = 9.30135917456858e-14
def flat_sky(I, ok, n=80):
    H, W = I.shape; a = np.full((H // n, W // n), np.nan)
    for i in range(H // n):
        for j in range(W // n):
            v = I[i * n:(i + 1) * n, j * n:(j + 1) * n][ok[i * n:(i + 1) * n, j * n:(j + 1) * n]]
            if v.size > n * n / 2:
                for _ in range(6): m = np.median(v); v = v[v < m + 2 * 1.4826 * np.median(abs(v - m))]
                a[i, j] = np.median(v)
    a = np.where(np.isnan(a), np.nanmedian(a), a); return map_coordinates(a, np.mgrid[:H, :W] / n - .5, order=1, mode='nearest')
def image(f, hw=95):
    h = fits.open(D + f, memmap=True)['SCI']; w = WCS(h.header); x, y = w.all_world2pix(RA, DE, 0); s = np.sqrt(h.header['PIXAR_A2']); r = int(hw / s); x0, y0 = max(0, int(x) - r), max(0, int(y) - r)
    I = np.array(h.data[y0:int(y) + r, x0:int(x) + r], np.float32); ok = np.isfinite(I) & (I != 0); I = np.where(ok, I, 0); I = np.where(ok, I - flat_sky(I, ok), 0).astype(np.float32); return I, ok.astype(np.float32), w, x0, y0, s
A4 = image('jw01727-o026_t098_nircam_clear-f444w_i2d.fits'); A3 = image('jw05893-o019_t019_nircam_clear-f356w_i2d.fits')
x, y = A3[2].all_world2pix(RA, DE, 0); yy, xx = np.ogrid[:A3[0].shape[0], :A3[0].shape[1]]; A3[0][np.hypot(xx + A3[3] - x, yy + A3[4] - y) * A3[5] < .4] = 0
def look(A, ra, de):
    u, v = A[2].all_world2pix(ra.ravel(), de.ravel(), 0); q = [v - A[4], u - A[3]]; return map_coordinates(A[0], q, order=1).reshape(ra.shape), map_coordinates(A[1], q, order=1).reshape(ra.shape) > .99
def names(i): return D + 'jw05893019007_02101_0000%d_nrcalong' % i
# flux scale: slope of the pipeline's calibrated cut-outs (MJy/sr) against the count rate, per wavelength bin
L, Q = [], []
for i in (1, 4):
    r = fits.getdata(names(i) + '_rate.fits', 'SCI'); m = datamodels.open(names(i) + '_cal.fits')
    for s in m.slits:
        if s.meta.wcsinfo.spectral_order != 1: continue
        a, b = np.asarray(s.data), r[s.ystart - 1:s.ystart - 1 + s.ysize, s.xstart - 1:s.xstart - 1 + s.xsize]; w = np.asarray(s.wavelength)
        if a.shape != b.shape: continue
        for l in np.arange(3.9, 4.95, .05):
            k = (w >= l) & (w < l + .05) & np.isfinite(a) & np.isfinite(b)
            if k.sum() < 60: continue
            p, q = a[k], b[k]; o = np.argsort(q); n = len(o) // 4; t = q[o[-n:]].mean() - q[o[:n]].mean()
            if t > .02: L.append(l + .025); Q.append((p[o[-n:]].mean() - p[o[:n]].mean()) / t)
    m.close()
L, Q = np.round(L, 3), np.array(Q); nd = np.unique(L); cv = np.array([np.median(Q[L == l]) for l in nd]); conv = lambda l: np.interp(l, nd, cv)
print('MJy/sr per DN/s at', nd[::4], np.round(cv[::4])); OUT = {k: [] for k in ('d', 'm')}
import glob; R0, R1 = 380, 1260; P = []
for f in sorted(glob.glob(D + 'jw05893019*nrcalong_rate.fits')):
    h = fits.open(f); 
    if h[0].header['PUPIL'] != 'GRISMR' or h[0].header['MODULE'] != 'A': continue
    a = h['SCI'].data[R0:R1].astype(np.float32); a[(h['DQ'].data[R0:R1] & 1) > 0] = np.nan; l = np.nanmedian(a, 0); b = a - l; s = 1.4826 * np.nanmedian(abs(b - np.nanmedian(b))); b = b - np.nanmedian(np.where(abs(b) < 3 * s, b, np.nan), 1)[:, None]
    P.append(np.where(abs(b) < 5 * s, b / np.nanmedian(l), np.nan).astype(np.float16))
P = np.array(P); print('sky exposures', len(P)); PAT = np.zeros((2048, 2048), np.float32)
for y in range(0, R1 - R0, 40):
    b = P[:, y:y + 40].astype(np.float32); m = np.nanmedian(b, 0); s = 1.4826 * np.nanmedian(abs(b - m)); PAT[R0 + y:R0 + y + b.shape[1]] = np.where(np.isfinite(b).sum(0) >= 6, np.nanmedian(np.where(b - m < 2 * s, b, np.nan), 0), np.nan)      # pixels under a source in one exposure are high: cut them
print('pattern, scatter %.4f of the sky' % (1.4826 * np.nanmedian(abs(PAT[R0:R1])))); del P
for i in range(1, 7):
    h = fits.open(names(i) + '_rate.fits'); d = h['SCI'].data.astype(np.float32); bad = ((h['DQ'].data & 1) > 0) | ~np.isfinite(d) | ~np.isfinite(PAT) | (abs(PAT) > .3); d = d / (1 + PAT); M = datamodels.open(names(i) + '_cal.fits'); w = M.slits[0].meta.wcs
    inv, sky, dis = [w.get_transform(*q) for q in (('world', 'detector'), ('detector', 'world'), ('detector', 'grism_detector'))]; f1 = lambda q: float(np.ravel(q)[0]); lg = np.linspace(3.8, 5.05, 26)
    def trace(a, b): g = np.array([[f1(q) for q in dis(a, b, l, 1)[:2]] for l in lg]); return g[:, 0], g[:, 1]
    x0, y0 = [f1(q) for q in inv(RA, DE, 4.4, 1)[:2]]; tx, ty = trace(x0, y0)
    gx = np.arange(int(x0) - 1450, int(x0) + 1450); gy = np.arange(int(y0) - 190, int(y0) + 191); nx, ny = np.linspace(gx[0], gx[-1], 24), np.linspace(gy[0], gy[-1], 8); a, b = np.meshgrid(nx, ny); s = sky(a.ravel(), b.ravel(), np.full(a.size, 4.4), np.ones(a.size))
    ra, de = [RectBivariateSpline(ny, nx, np.array(q).reshape(a.shape))(gy, gx) for q in s[:2]]; p4, k4 = look(A4, ra, de); p3, k3 = look(A3, ra, de); S = np.where(k4, p4, np.where(k3, .72 * p3, 0)); S[S < 0] = np.where(S[S < 0] < -.02, 0, S[S < 0])
    yb = gy[0] - 60; mod = np.zeros((gy.size + 120, 2048), np.float32); knots = np.linspace(gx[0], gx[-1], 13); tr = [trace(q, y0) for q in knots]; TX, TY = np.array([t[0] - q for t, q in zip(tr, knots)]), np.array([t[1] - y0 for t in tr])
    for j, q in enumerate(gx):
        c = S[:, j]
        if not c.any(): continue
        if j % 10 == 0: ax, ay = [np.array([np.interp(q, knots, T[:, n]) for n in range(lg.size)]) for T in (TX, TY)]
        c0, c1 = max(0, int(np.ceil(q + ax[0]))), min(2047, int(q + ax[-1])); col = np.arange(c0, c1 + 1); l = np.interp(col, q + ax, lg); k = (l > 3.88) & (l < 4.96); col, l = col[k], l[k]
        if not col.size: continue
        z = np.interp(col, q + ax, ay) + gy[0] - yb; n = np.floor(z).astype(int); u = z - n; se = 1 / conv(l)
        for v in np.unique(n): g = n == v; e = slice(col[g][0], col[g][-1] + 1); mod[v:v + c.size, e] += np.outer(c, se[g] * (1 - u[g])); mod[v + 1:v + 1 + c.size, e] += np.outer(c, se[g] * u[g])
    rows = np.arange(mod.shape[0]) + yb; I = d[rows[0]:rows[-1] + 1].copy(); B = bad[rows[0]:rows[-1] + 1]; I[B] = np.nan; cc = np.arange(2048); ycen = np.interp(cc, tx, ty) - yb; own = abs(np.arange(len(rows))[:, None] - ycen[None]) < 8
    T = np.where(own | (mod > .004), np.nan, I - mod)                                       # sky: median of source-free pixels per column (15 columns smoothed), then per row
    for _ in range(3): v = T - np.nanmedian(T, 0); T = np.where(abs(v) > 3 * 1.4826 * np.nanmedian(abs(v)), np.nan, T)
    v = np.nanmedian(T, 0); g = np.isfinite(v); bg = uniform_filter1d(np.interp(cc, cc[g], v[g]), 15); br = np.nan_to_num(np.nanmedian(T - bg, 1)); I = I - bg - br[:, None]; good = np.isfinite(I).astype(np.float32); I = np.nan_to_num(I)
    def straight(u, v, hh):
        X = CubicSpline(lg, u)(LAM); Y = CubicSpline(lg, v)(LAM) - yb; P = [Y[None] + np.arange(-hh, hh + 1)[:, None], np.broadcast_to(X, (2 * hh + 1, X.size))]; n = map_coordinates(good, P, order=1); return np.where(n > .6, map_coordinates(I * good, P, order=1) / np.maximum(n, .01), np.nan), map_coordinates(mod, P, order=1)
    q = straight(tx, ty, NY); OUT['d'].append(q[0]); OUT['m'].append(q[1]); k = np.isfinite(OUT['d'][-1]) & (q[1] > .02); print(i, h[0].header['DATE-OBS'], h[0].header['TIME-OBS'], h[0].header['EFFEXPTM'], 'direct place %.1f %.1f' % (x0, y0), 'data/model of the neighbours in the strip %.3f' % (np.sum(OUT['d'][-1][k] * q[1][k]) / np.sum(q[1][k] ** 2)), flush=True); M.close()
def stack(c):
    c = np.array(c); m = np.nanmedian(c, 0); s = 1.4826 * np.nanmedian(abs(c - m)); c = np.where(abs(c - m) > 4 * np.sqrt(s ** 2 + (.15 * np.clip(m, 0, None)) ** 2), np.nan, c); return np.nanmean(c, 0).astype(np.float32)
d, m = np.array(OUT['d']), np.array(OUT['m'])
np.savez_compressed('grism_2d.npz', spectrum=np.round(stack(d) * 1e5).clip(-9000, 32000).astype(np.int16), neighbours=np.round(m.mean(0) * 1e5).clip(-9000, 32000).astype(np.int16), lam=LAM, uJy_per_unit=conv(LAM) * PIX * 1e12 * 1e-5)
np.savez_compressed('grism_halves.npz', odd=np.round(stack(d[::2])[NY - 30:NY + 31] * 1e5).clip(-9000, 32000).astype(np.int16), even=np.round(stack(d[1::2])[NY - 30:NY + 31] * 1e5).clip(-9000, 32000).astype(np.int16))
