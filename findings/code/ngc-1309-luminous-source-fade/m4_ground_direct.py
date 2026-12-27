"""Measurement 4, the ground-based images against Hubble: python m4_ground_direct.py template.npz output.json image [image ...]
The Hubble images of October 2025 (F555W and F814W, 0.1 arcsec per pixel, the source taken out, from m4_template.py) are blurred to the star shape of each ground-based image and fitted to it.
What is left at the Hubble place is the light of the source on that night. Unit: microjansky for a star of equal light per hertz in both Hubble filters, so the scale is Hubble's own.
The same measurement at the places of 300 other stars and at 300 random places gives the error. The output also holds what is left around the source, 12 arcsec wide, for the figure. Needs numpy, scipy, astropy and the raw images."""
import sys, os, json, numpy as np, warnings
from astropy.io import fits; from astropy.wcs import WCS; from scipy import ndimage as nd, optimize as op, fft
warnings.filterwarnings('ignore'); RA, DEC = 50.527596, -15.410719; ST = .1
Z = np.load(sys.argv[1]); T5, T8, stars = Z['f555w'], Z['f814w'], Z['stars']; N = len(T5); c0 = N // 2; CR = np.cos(np.radians(DEC)); k = (np.arange(N) - c0) * ST; X, Y = np.meshgrid(k, k); NF = fft.next_fast_len(2 * N)
empty = nd.binary_dilation(nd.uniform_filter(np.abs(T8), 5) < 1e-3, iterations=6).astype(float)   # corner that the images of 2025 do not reach
ft = lambda a: fft.rfft2(a, (NF, NF)); FT = [ft(T5), ft(T8)]


def moffat(w, b, q=0., u=0.):
    al = w / 2 / np.sqrt(2 ** (1 / b) - 1); m = (1 + (X ** 2 * (1 + q) + Y ** 2 * (1 - q) + 2 * u * X * Y) / al ** 2) ** -b; return m / m.sum()


def pixel(K, px):                                   # the light one detector pixel collects
    n = px / ST; h = int(np.ceil(n / 2 + .5)); e = np.arange(-h, h + 1); v = np.clip(np.minimum(e + .5, n / 2) - np.maximum(e - .5, -n / 2), 0, None); v /= v.sum(); return nd.convolve1d(nd.convolve1d(K, v, axis=0), v, axis=1)


conv = lambda F, K: fft.irfft2(F * ft(K), (NF, NF))[c0:c0 + N, c0:c0 + N]
at = lambda A, x, y: nd.map_coordinates(A, [y / ST + c0, x / ST + c0], order=3)


def load(f):
    h = fits.open(f)
    for e in h:
        if e.data is None or e.data.ndim != 2: continue
        w = WCS(e.header); x, y = w.wcs_world2pix(RA, DEC, 0); ny, nx = e.data.shape
        if not (40 < x < nx - 40 and 40 < y < ny - 40): continue
        px = np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix))) * 3600; r = int(21.5 / px); i, j = int(round(float(y))), int(round(float(x))); i0, j0 = max(i - r, 0), max(j - r, 0); a = e.data[i0:i + r + 1, j0:j + r + 1].astype(float)
        yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; ra, de = w.wcs_pix2world(xx + j0, yy + i0, 0); return a, (ra - RA) * 3600 * CR, (de - DEC) * 3600, px, e.header, h[0].header, (w, i0, j0)


def run(f):
    d = load(f)
    if d is None: print(f, 'source not on this detector'); return None
    a, xe, yn, px, hd, h0, (wcs, i0, j0) = d; good = np.isfinite(a) & (a != 0) & (np.abs(xe) < 21.4) & (np.abs(yn) < 21.4) & (nd.map_coordinates(empty, [yn / ST + c0, xe / ST + c0], order=0, cval=1) < .5)
    sd = 1.48 * np.nanmedian(np.abs(np.diff(a, axis=1))) / np.sqrt(2); sky = [np.ones_like(xe), xe / 20, yn / 20, xe * yn / 400, (xe / 20) ** 2, (yn / 20) ** 2]; m = good & (np.hypot(xe, yn) > 1.5)      # the source itself has no say in the fit
    solve = lambda B, q: np.linalg.lstsq(np.stack([b[q] for b in B], 1), a[q], rcond=None)[0]
    # step 1: width of the star shape, shift, share of the two filters
    def parts(p): K = pixel(moffat(p[0], 3., p[3], p[4]), px); return [at(conv(F, K), xe - p[1], yn - p[2]) for F in FT]
    def cost(p):
        if not .4 < p[0] < 3.5: return np.full(m.sum(), 1e3)
        B = parts(p) + sky; return np.arctan((sum(c * b for c, b in zip(solve(B, m), B)) - a)[m] / sd / 6) * 6
    w0 = min(((cost([w, 0, 0, 0, 0]) ** 2).sum(), w) for w in (.8, 1.1, 1.5))[1]; p = op.least_squares(cost, [w0, 0, 0, 0, 0], diff_step=.02, x_scale=[.2, .1, .1, .1, .1], max_nfev=14).x; w = p[0]; x, y = xe - p[1], yn - p[2]; B = parts(p) + sky; q = m
    for _ in range(5): s = solve(B, q); e = a - sum(c * b for c, b in zip(s, B)); q = m & (np.abs(e) < 5 * 1.48 * np.median(np.abs(e[q])))
    a5, a8 = s[:2]
    # step 2: free star shape
    F = ft((a5 * T5 + a8 * T8) / (a5 + a8)); Ks = [pixel(moffat(w * s, b, p[3], p[4]), px) for s, b in ((1, 3.), (.75, 3.), (1.35, 3.), (1., 2.), (2.2, 3.))]; Ks += [nd.gaussian_filter(Ks[0], .6, order=o) for o in ((0, 1), (1, 0), (0, 2), (2, 0), (1, 1))]; B = [at(conv(F, K), x, y) for K in Ks] + sky; q = m
    for _ in range(4): s = solve(B, q); e = a - sum(c * b for c, b in zip(s, B)); q = m & (np.abs(e) < 5 * 1.48 * np.median(np.abs(e[q])))
    K = sum(c * b for c, b in zip(s, Ks)); tot = K.sum(); E = e / tot; hs = np.exp(-(X ** 2 + Y ** 2) / 2 / .045 ** 2); P = conv(ft(hs / hs.sum()), K / tot)
    def light(x0, y0): u = good & (np.hypot(x - x0, y - y0) < 1.6 * w); A = np.stack([at(P, x[u] - x0, y[u] - y0), np.ones(u.sum())], 1); return float(np.linalg.lstsq(A, E[u], rcond=None)[0][0]) if u.sum() > 5 else np.nan
    r = np.random.default_rng(3); C = [t for t in stars if np.hypot(t[0], t[1]) > 3.5 and max(abs(t[0]), abs(t[1])) < 18]; C = [C[i] for i in np.sort(r.permutation(len(C))[:300])]; D = []
    while len(D) < 300:
        u, v = r.uniform(-17, 17, 2)
        if np.hypot(u, v) > 3.5: D.append((u, v))
    g = (np.arange(61) - 30) * .2; u, v = np.meshgrid(g, g); u, v = wcs.wcs_world2pix(RA + (u + p[1]) / 3600 / CR, DEC + (v + p[2]) / 3600, 0); stamp = nd.map_coordinates(np.nan_to_num(E), [v - i0, u - j0], order=1)
    n = lambda v: 1.48 * np.nanmedian(np.abs(v - np.nanmedian(v))); c, d = np.array([light(t[0], t[1]) for t in C]), np.array([light(*t) for t in D]); zp = 23.9 + 2.5 * np.log10(tot / (px / ST) ** 2)
    o = dict(file=os.path.basename(f), start=str(h0.get('DATE-OBS') or hd.get('DATE-OBS'))[:16], band=str(h0.get('FILTER') or hd.get('FILTER'))[:4].strip(), seeing_arcsec=round(float(w), 2), share_F555W=round(float(a5 / (a5 + a8)), 2), zero_point=round(float(zp), 2), light_microJy=round(light(0, 0), 3), scatter_stars=round(float(n(c)), 3), scatter_empty=round(float(n(d)), 3), stars=np.round(c, 2).tolist(), empty=np.round(d, 2).tolist(), stamp=np.round(stamp, 5).tolist()); print({a: b for a, b in o.items() if a not in ('stars', 'empty', 'stamp')}, flush=True); return o


if __name__ == '__main__':
    O = []
    for f in sys.argv[3:]:
        r = run(f)
        if r: O.append(r); json.dump(O, open(sys.argv[2], 'w'))
