"""Measurement 4, first step: python m4_template.py folder_with_drc_files template.npz [blue]
Ties the Hubble images of February 2019 (programme 15205, visits 01 to 04) and October 2025 (17907) together by their common stars, averages those of 2025 with the source at the centre,
takes the source out, adds pixels in pairs (0.1 arcsec) and writes the result with a list of stars. "blue" uses F435W and F555W in place of F555W and F814W, for blue filters. Needs numpy, scipy, astropy and the raw images."""
import sys, glob, numpy as np, warnings
from astropy.io import fits; from astropy.wcs import WCS; from scipy import ndimage as nd
warnings.filterwarnings('ignore'); D = sys.argv[1] + '/'; RA, DEC = 50.527596, -15.410719; ST = .05; N = 1001; c0 = N // 2; k = (np.arange(N) - c0) * ST; X, Y = np.meshgrid(k, k); EE = dict(f435w=.83, f555w=.84, f814w=.81)   # part of a star's light within 0.15 arcsec


def load(f): s = fits.open(f)['SCI']; w = WCS(s.header); return np.nan_to_num(s.data.astype(float)) * s.header['PHOTFLAM'] * s.header['PHOTPLAM'] ** 2 / 2.99792458e18 * 1e29, w, np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix))) * 3600   # microjansky per pixel


def grid(im, off=(0, 0)): a, w, px = im; x, y = w.wcs_world2pix(RA + (X + off[0]) / 3600 / np.cos(np.radians(DEC)), DEC + (Y + off[1]) / 3600, 0); return nd.map_coordinates(a, [y, x], order=3) * (ST / px) ** 2


def centre(a, xy):
    x, y = xy
    for _ in range(8):
        i, j = int(round(y)), int(round(x)); v = a[i - 4:i + 5, j - 4:j + 5]
        if v.shape != (9, 9): return np.nan, np.nan
        yy, xx = np.mgrid[i - 4:i + 5, j - 4:j + 5]; g = np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / 2) * (v - np.median(v)); s = g.sum()
        if s <= 0: return np.nan, np.nan
        dx, dy = (g * (xx - x)).sum() / s * 2, (g * (yy - y)).sum() / s * 2; x += dx; y += dy
        if max(abs(x - xy[0]), abs(y - xy[1])) > 2: return np.nan, np.nan
        if np.hypot(dx, dy) < 1e-3: break
    return x, y


def circle(a, xy):                                  # light within 0.15 arcsec minus the ring from 0.35 to 0.6 arcsec
    i, j = int(round(xy[1])), int(round(xy[0])); v = a[i - 14:i + 15, j - 14:j + 15]
    if v.shape != (29, 29): return np.nan
    yy, xx = np.mgrid[-14:15, -14:15].astype(float); yy += i - xy[1]; xx += j - xy[0]; s = (np.arange(5) - 2) / 5; m = np.mean([[np.hypot(xx + p, yy + q) * ST < .15 for p in s] for q in s], axis=(0, 1)); q = np.hypot(xx, yy) * ST; r = v[(q > .35) & (q < .6)]; b = np.median(r)
    for _ in range(3): r = r[np.abs(r - b) < 2.5 * 1.48 * np.median(np.abs(r - b)) + 1e-12]; b = np.median(r)
    return (m * (v - b)).sum()


def tie(im, ref, xy, near):                         # where this image shows a star, relative to ref (arcsec)
    f = lambda a: (lambda h: np.minimum(h, np.percentile(h, 99.7)))(np.clip(nd.gaussian_filter(a, 1.) - nd.gaussian_filter(a, 4.), 0, None)); A, B = f(grid(im)), f(ref); c = np.fft.fftshift(np.fft.irfft2(np.fft.rfft2(A - A.mean()) * np.conj(np.fft.rfft2(B - B.mean())), A.shape))[c0 - 30:c0 + 31, c0 - 30:c0 + 31]
    i, j = np.unravel_index(c.argmax(), c.shape); s = np.array([j - 30, i - 30]) * ST; g = grid(im, s); e = (np.array([centre(g, q) for q in xy]) - xy) * ST; z = (near > 7) & np.isfinite(e[:, 0]); r = z; m = np.median(e[r], 0)
    for _ in range(5): r = z & (np.hypot(*(e - m).T) < .03); m = np.median(e[r], 0)
    return s + m


def mean(L): L = np.array(L); d = np.median(L, 0); s = 1.48 * np.median(np.abs(L - d), 0); ok = np.abs(L - d) < 4 * np.maximum(s, np.median(s)); return (L * ok).sum(0) / np.maximum(ok.sum(0), 1)   # without cosmic rays


def find(d, sharp=None):
    s = nd.gaussian_filter(d, .9) - nd.gaussian_filter(d, 2.5); p = (s == nd.maximum_filter(s, 7)) & (s > 12 * 1.48 * np.median(np.abs(s - np.median(s)))); P = np.array(sorted([(s[i, j], j, i) for i, j in zip(*np.where(p)) if 20 < i < N - 20 and 20 < j < N - 20], reverse=True)); xy = np.array([centre(d, q[1:]) for q in P]); xy = xy[np.isfinite(xy[:, 0])]
    near = np.array([np.sort(np.hypot(*(xy - q).T))[1] for q in xy])
    if sharp is None: return xy, near
    xy = np.array([centre(sharp, q) for q in xy]); ok = np.isfinite(xy[:, 0]); return xy[ok], near[ok]


if __name__ == '__main__':
    one = lambda s: sorted(glob.glob(D + s)); r0 = grid(load(one('hst_15205_01_acs_wfc_f814w*')[0])); xy, near = find(r0); S = {}
    for f in ('f814w', 'f555w'): S[f] = mean([grid(im, tie(im, r0, xy[:400], near[:400])) for im in (load(one(f'hst_15205_0{v}_acs_wfc_{f}*')[0]) for v in '1234')])
    xy, near = find(S['f814w'] + S['f555w'], S['f814w']); t = np.hypot(*(xy - c0).T).argmin(); t0 = (xy[t] - c0) * ST; O = {}; use = ('f435w', 'f555w') if 'blue' in sys.argv else ('f555w', 'f814w')
    for f in use: O[f] = mean([grid(im, tie(im, S['f814w'], xy[:500], near[:500]) + t0) for im in map(load, one(f'hst_17907_0*_{f}*'))])
    q = xy - (xy[t] - c0); cat = [(q - c0) * ST]; yy, xx = np.mgrid[-14:15, -14:15]; R = np.hypot(xx, yy)
    for f in use:
        cat.append(np.array([circle(O[f], z) for z in q])[:, None] / EE[f]); T = []
        for z in q[near > 12][:60]:                 # star shape from bright lonely stars
            c = centre(O[f], z); i, j = (int(round(c[1])), int(round(c[0]))) if np.isfinite(c[0]) else (0, 0); v = O[f][i - 14:i + 15, j - 14:j + 15] if i > 14 and j > 14 else np.zeros(0)
            if v.shape == (29, 29): v = nd.shift(v, (i - c[1], j - c[0]), order=3); v = v - np.median(v[(R > 10) & (R < 14)]); T.append(v / v[R <= 3].sum())
        a = circle(O[f], (c0, c0)); O[f][c0 - 14:c0 + 15, c0 - 14:c0 + 15] -= np.median(T, 0) * (R < 12) * a; print(f, 'light of the source taken out, within 0.15 arcsec:', round(a, 3), 'microJy')
    pair = lambda a: nd.shift(a, (.5, .5), order=1)[:-1, :-1].reshape(500, 2, 500, 2).sum((1, 3)); q = np.delete(np.hstack(cat + [near[:, None] * ST]), t, 0); np.savez(sys.argv[2], f555w=pair(O[use[0]]), f814w=pair(O[use[1]]), stars=q[np.isfinite(q).all(1)])
