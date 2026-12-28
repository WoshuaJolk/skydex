"""Reporting-grade astrometry: plate solution of one CCD against Gaia DR3 (proper motions applied to the exposure date), centroids with a window
matched to the object's trail, and error estimates. Library used by decam_measure.py and vst_measure.py."""
import os, urllib.request, urllib.parse, numpy as np, warnings; warnings.filterwarnings('ignore')
import truststore; truststore.inject_into_ssl()
from scipy import ndimage as ndi
GD = 'data/tess3i/gaia/'; os.makedirs(GD, exist_ok=True)
def gaia(ra, dec, rad_arcmin, year):
    """Gaia DR3 stars (VizieR I/355/gaiadr3, Harvard mirror) around a point, moved to the given epoch: ra, dec (deg), G, BP-RP"""
    p = GD + 'g_%.3f_%.3f_%d.tsv' % (ra, dec, rad_arcmin)
    if not os.path.exists(p) or os.path.getsize(p) < 2000:
        q = urllib.parse.urlencode({'-source': 'I/355/gaiadr3', '-c': '%.6f %+.6f' % (ra, dec), '-c.rm': rad_arcmin, '-out': 'RA_ICRS,DE_ICRS,pmRA,pmDE,Gmag,BP-RP', '-out.max': 50000}); open(p, 'w').write(urllib.request.urlopen('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?' + q, timeout=300).read().decode(errors='replace'))
    R = []
    for l in open(p):
        c = l.rstrip('\n').split('\t')
        try: R.append([float(c[0]), float(c[1])] + [float(x) if x.strip() else np.nan for x in c[2:6]])
        except (ValueError, IndexError): pass
    R = np.array(R).reshape(-1, 6); dt = year - 2016.; pm = np.nan_to_num(R[:, 2:4]); return np.c_[R[:, 0] + pm[:, 0] * dt / 3.6e6 / np.cos(np.radians(R[:, 1])), R[:, 1] + pm[:, 1] * dt / 3.6e6, R[:, 4], R[:, 5]]
def tan(ra, dec, ra0, dec0):
    a, d, a0, d0 = np.radians(ra), np.radians(dec), np.radians(ra0), np.radians(dec0); c = np.sin(d0) * np.sin(d) + np.cos(d0) * np.cos(d) * np.cos(a - a0); return np.degrees(np.cos(d) * np.sin(a - a0) / c) * 3600, np.degrees((np.cos(d0) * np.sin(d) - np.sin(d0) * np.cos(d) * np.cos(a - a0)) / c) * 3600
def untan(xi, eta, ra0, dec0):
    x, y, a0, d0 = np.radians(np.asarray(xi) / 3600), np.radians(np.asarray(eta) / 3600), np.radians(ra0), np.radians(dec0); r = np.hypot(x, y); c = np.arctan(r); s = np.where(r > 0, np.sin(c) / np.where(r > 0, r, 1), 1.)
    return np.degrees(a0 + np.arctan2(x * s, np.cos(d0) * np.cos(c) - y * s * np.sin(d0))) % 360, np.degrees(np.arcsin(np.cos(c) * np.sin(d0) + y * s * np.cos(d0)))
def background(img):
    bg = ndi.median_filter(img[::4, ::4], 25); bg = ndi.zoom(bg, 4, order=1)[:img.shape[0], :img.shape[1]]; bg = np.pad(bg, ((0, img.shape[0] - bg.shape[0]), (0, img.shape[1] - bg.shape[1])), mode='edge'); d = img - bg; return d, 1.4826 * np.median(np.abs(d - np.median(d)))
def centroid(d, sig, x0, y0, fw, trail=(0., 0.), it=12):
    """windowed centroid; the window is the seeing disc drawn out along the trail (pixels the object moved during the exposure). Returns x, y, flux, S/N, sx, sy (pixel errors)"""
    s = fw / 2.355; L = np.hypot(*trail); hw = int(3 * fw + L / 2) + 3; tk = np.linspace(-.5, .5, max(int(L / (s / 2)) + 1, 1)) if L > 0 else np.array([0.]); cx, cy = float(x0), float(y0)
    for _ in range(it):
        ix, iy = int(round(cx)), int(round(cy))
        if iy - hw < 0 or ix - hw < 0 or iy + hw + 1 > d.shape[0] or ix + hw + 1 > d.shape[1]: return None
        c = d[iy - hw:iy + hw + 1, ix - hw:ix + hw + 1]; Y, X = np.mgrid[-hw:hw + 1, -hw:hw + 1]; X = X + ix; Y = Y + iy; w = sum(np.exp(-((X - cx - t * trail[0]) ** 2 + (Y - cy - t * trail[1]) ** 2) / (2 * s * s)) for t in tk) / len(tk); ww = w * c; tot = ww.sum()
        if tot <= 0: return None
        nx, ny = (ww * X).sum() / tot, (ww * Y).sum() / tot; nx, ny = cx + 2 * (nx - cx), cy + 2 * (ny - cy); done = np.hypot(nx - cx, ny - cy) < .003; cx, cy = nx, ny
        if done: break
    dist = np.min([np.hypot(X - cx - t * trail[0], Y - cy - t * trail[1]) for t in tk], axis=0); ap = dist < 1.5 * fw; an = (dist > 2.5 * fw) & (dist < 4 * fw); f = (c[ap] - np.median(c[an])).sum(); sn = f / (sig * np.sqrt(ap.sum()))
    return cx, cy, f, sn, 1.3 * np.sqrt(s * s + trail[0] ** 2 / 12) / max(sn, 1e-9), 1.3 * np.sqrt(s * s + trail[1] ** 2 / 12) / max(sn, 1e-9)
def stars(d, sig, fw, thr=12.):
    sm = ndi.gaussian_filter(d, fw / 2.355); ss = 1.4826 * np.median(np.abs(sm - np.median(sm))); pk = (sm == ndi.maximum_filter(sm, int(3 * fw) | 1)) & (sm > thr * ss); out = []
    for y, x in zip(*np.nonzero(pk)):
        c = centroid(d, sig, x, y, fw)
        if c and c[3] > thr and d[int(round(c[1])), int(round(c[0]))] < 30000: out.append(c)
    return np.array(out).reshape(-1, 6)
def poly(x, y, order): return np.stack([x ** i * y ** j for i in range(order + 1) for j in range(order + 1 - i)], -1)
def solve(S, G, guess, ra0, dec0, shape, order=3, search=450):
    """S: star centroids (x, y, ...); G: Gaia (ra, dec, ...); guess(ra, dec) -> approximate pixel. Returns dict with to_sky(x, y), to_pix(ra, dec), rms (arcsec), n"""
    gx, gy = guess(G[:, 0], G[:, 1]); ok = (gx > -search) & (gx < shape[1] + search) & (gy > -search) & (gy < shape[0] + search); G = G[ok]; gx, gy = gx[ok], gy[ok]; b = S[S[:, 3] > 25] if (S[:, 3] > 25).sum() > 30 else S
    dx = (b[:, 0][:, None] - gx[None]).ravel(); dy = (b[:, 1][:, None] - gy[None]).ravel(); k = (np.abs(dx) < search) & (np.abs(dy) < search); Hh, xe, ye = np.histogram2d(dx[k], dy[k], bins=int(2 * search / 4), range=[[-search, search]] * 2); Hs = ndi.uniform_filter(Hh, 3) * 9; i, j = np.unravel_index(Hs.argmax(), Hs.shape); peak = Hs[i, j]; sx, sy = xe[i] + 2, ye[j] + 2
    xi, eta = tan(G[:, 0], G[:, 1], ra0, dec0); xs, ys = S[:, 0] / 1000 - shape[1] / 2000, S[:, 1] / 1000 - shape[0] / 2000; mi = None; tol = 8.
    for rnd, o in enumerate((1, 1, order, order, order)):
        if mi is None: px, py = gx + sx, gy + sy
        else: P = poly(xi[:, None][:, 0] / 1000, eta / 1000, o_prev) ; px, py = (P @ cinv[0]) * 1000 + shape[1] / 2, (P @ cinv[1]) * 1000 + shape[0] / 2
        dd = np.hypot(S[:, 0][:, None] - px[None], S[:, 1][:, None] - py[None]); gi = dd.argmin(1); m = dd.min(1) < tol; back = dd.argmin(0); m &= back[gi] == np.arange(len(S)); si = np.flatnonzero(m); gj = gi[m]
        if len(si) < 10: return None
        A = poly(xs[si], ys[si], o); cf = [np.linalg.lstsq(A, xi[gj], rcond=None)[0], np.linalg.lstsq(A, eta[gj], rcond=None)[0]]; rx, ry = A @ cf[0] - xi[gj], A @ cf[1] - eta[gj]; sgm = 1.4826 * np.median(np.hypot(rx, ry)); keep = np.hypot(rx, ry) < max(3 * sgm, .05)
        A = A[keep]; si, gj = si[keep], gj[keep]; cf = [np.linalg.lstsq(A, xi[gj], rcond=None)[0], np.linalg.lstsq(A, eta[gj], rcond=None)[0]]; rx, ry = A @ cf[0] - xi[gj], A @ cf[1] - eta[gj]
        B = poly(xi[gj] / 1000, eta[gj] / 1000, o); cinv = [np.linalg.lstsq(B, xs[si], rcond=None)[0], np.linalg.lstsq(B, ys[si], rcond=None)[0]]; o_prev = o; mi = si; tol = 4. if rnd < 2 else 2.5
    def to_sky(x, y): A_ = poly(np.atleast_1d(x) / 1000 - shape[1] / 2000, np.atleast_1d(y) / 1000 - shape[0] / 2000, order); return untan(A_ @ cf[0], A_ @ cf[1], ra0, dec0)
    def to_pix(ra, dec): a, b_ = tan(np.atleast_1d(ra), np.atleast_1d(dec), ra0, dec0); B_ = poly(a / 1000, b_ / 1000, order); return (B_ @ cinv[0]) * 1000 + shape[1] / 2, (B_ @ cinv[1]) * 1000 + shape[0] / 2
    return dict(to_sky=to_sky, to_pix=to_pix, rms=(float(np.sqrt((rx ** 2).mean())), float(np.sqrt((ry ** 2).mean()))), n=int(len(si)), peak=float(peak), shift=(float(sx), float(sy)), si=si, gj=gj, G=G, scale=float(np.sqrt(abs(cf[0][poly(np.array([1.]), np.array([0.]), order)[0].argmax()]))))
