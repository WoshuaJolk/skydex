"""Brightness change of the nucleus J0905-0156 between pairs of public images (DECam z, KiDS i).

Usage: python images.py FOLDER   (FOLDER holds the FITS files named in README.md)
Writes images.csv (every object measured) and cutouts.npz (small cut-outs for the figure), and prints a summary.

Method: each image is put on one sky grid with the help of Gaia stars. The sharper image of a pair is blurred to the
other one with a free-form blurring pattern, found from unsaturated field objects more than 9 arcsec from the nucleus.
Then the images are subtracted and the light within 2 arcsec is summed. Fluxes are microjansky (AB zero points of the headers).
"""
import os, sys, warnings
import numpy as np, pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
from scipy.signal import fftconvolve
warnings.filterwarnings('ignore')
RA, DEC = 136.312913, -1.934277
NUCLEUS, STAR = 5763373325527754368, 5763373325527256704
D = sys.argv[1].rstrip('/') + '/'
G = pd.read_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gaia_field.csv')).fillna(dict(pmra=0, pmdec=0))
IN, IS = [int(np.where(G.source_id == s)[0][0]) for s in (NUCLEUS, STAR)]
spread = lambda q: 1.4826 * np.nanmedian(abs(q - np.nanmedian(q)))


def sky(year):
    t = year - 2017.5
    return (G.ra + t * G.pmra / 3.6e6 / np.cos(np.radians(G.dec))).values, (G.dec + t * G.pmdec / 3.6e6).values


def load(name, pix, half):
    h = fits.open(D + name); e = h[1] if len(h) > 1 else h[0]; H, P = e.header, h[0].header
    a = e.data.astype(float); mjd = P.get('MJD-OBS') or H.get('MJD-OBS'); year = 2000 + (mjd - 51544.5) / 365.25
    zero = P.get('MAGZERO') or H.get('MAGZERO') or 0.0                     # KiDS images: zero point 0
    s = 10 ** (-.4 * (zero - 23.9)); full = H.get('SATURATE') or P.get('SATURATE')
    limit = .7 * full * s if full else np.inf; hole = ~np.isfinite(a); a[hole] = np.nanmedian(a); a *= s
    w = WCS(H).celestial; ny, nx = a.shape; x, y = w.all_world2pix(*sky(year), 0)
    k = (x > 30) & (x < nx - 30) & (y > 30) & (y < ny - 30) & G.phot_g_mean_mag.between(16.3, 20.3).values & (G.ruwe < 1.3).values
    off = []                                                              # measured minus Gaia place of field stars
    for u, v in zip(x[k], y[k]):
        i, j = int(round(u)), int(round(v)); c = a[j-6:j+7, i-6:i+7] - np.median(a[j-20:j+21, i-20:i+21]); yy, xx = np.mgrid[-6:7, -6:7]; p = np.array([u - i, v - j])
        for _ in range(20):
            W = np.exp(-((xx - p[0])**2 + (yy - p[1])**2) / 8) * c; p = p + 2 * (np.array([(W * xx).sum(), (W * yy).sum()]) / W.sum() - p) if W.sum() > 0 else p + 99
        off.append((p[0] + i - u, p[1] + j - v))
    off = np.array(off); g = np.hypot(*(off - np.median(off, 0)).T) < 1; A = np.c_[np.ones(g.sum()), x[k][g] - nx / 2, y[k][g] - ny / 2]; shift = np.linalg.lstsq(A, off[g], rcond=None)[0]
    gx, gy = np.meshgrid(np.arange(2 * half + 1) - half, np.arange(2 * half + 1) - half)
    X, Y = w.all_world2pix(RA - gx.ravel() * pix / 3600 / np.cos(np.radians(DEC)), DEC + gy.ravel() * pix / 3600, 0); B = np.c_[np.ones(len(X)), X - nx / 2, Y - ny / 2] @ shift; X, Y = X + B[:, 0], Y + B[:, 1]
    native = abs(np.linalg.det(w.pixel_scale_matrix)) * 3600**2; sh = gx.shape
    im = map_coordinates(a, [Y, X], order=3, cval=np.nan).reshape(sh) * pix**2 / native; bad = (map_coordinates(hole.astype(float), [Y, X], order=1, cval=1).reshape(sh) > .01) | (map_coordinates((a > limit).astype(float), [Y, X], order=1, cval=0).reshape(sh) > .01) | ~np.isfinite(im)
    return dict(name=name, mjd=mjd, year=year, im=np.where(np.isfinite(im), im - np.nanmedian(im), 0), bad=bad, pix=pix, half=half)


yy0, xx0 = np.mgrid[-40:41, -40:41]


def light(im, x, y, radius, pix, background=True):
    i, j = int(round(x)), int(round(y)); c = im[j-40:j+41, i-40:i+41]; r = np.hypot(xx0 - (x - i), yy0 - (y - j)) * pix; w = np.clip((radius - r) / pix + .5, 0, 1)
    return (c * w).sum() - (np.median(c[(r > 5.5) & (r < 8)]) * w.sum() if background else 0)


def pair(label, new, old, largest, hk=9):
    pix, half = new['pix'], new['half']; year = .5 * (new['year'] + old['year']); r, d = sky(year)
    x = -(r - RA) * np.cos(np.radians(DEC)) * 3600 / pix + half; y = (d - DEC) * 3600 / pix + half
    inside = (x > 45) & (x < 2 * half - 45) & (y > 45) & (y < 2 * half - 45)
    ok = np.array([inside[i] and not (new['bad'] | old['bad'])[int(y[i])-14:int(y[i])+15, int(x[i])-14:int(x[i])+15].any() for i in range(len(G))]); far = np.hypot(x - half, y - half) * pix > 9
    stars = [i for i in np.where(ok & far)[0] if 16.5 < G.phot_g_mean_mag[i] < 19.5 and G.ruwe[i] < 1.3]
    sharp = lambda q: np.median([light(q['im'], x[i], y[i], .7, pix) / light(q['im'], x[i], y[i], 3, pix) for i in stars])
    ref, mov = (new, old) if sharp(new) < sharp(old) else (old, new); a, b = ref['im'], mov['im']; F = np.array([light(a, x[i], y[i], 3, pix) if ok[i] else np.nan for i in range(len(G))])
    use = [i for i in np.where(ok & far)[0] if 60 < F[i] < largest and np.hypot(G.pmra[i], G.pmdec[i]) * abs(new['year'] - old['year']) < 60]; h = int(3.2 / pix); m = np.zeros(a.shape, bool)
    for i in use: m[int(y[i])-h:int(y[i])+h+1, int(x[i])-h:int(x[i])+h+1] = True
    m &= ~(new['bad'] | old['bad']); I = np.argwhere(m); pad = np.pad(b, hk)
    M = np.array([pad[I[:, 0] + hk - j, I[:, 1] + hk - i] for j in range(-hk, hk + 1) for i in range(-hk, hk + 1)] + [np.ones(len(I))]); wt = 1 / (spread(a)**2 + spread(b)**2 + (.01 * np.maximum(a[m], 0))**2)
    N = (M * wt) @ M.T; damp = np.eye(len(N)) * 1e-5 * np.trace(N[:-1, :-1]) / (len(N) - 1); damp[-1, -1] = 0; s = np.linalg.solve(N + damp, (M * wt) @ a[m]); K = s[:-1].reshape(2 * hk + 1, -1); mod = fftconvolve(b, K, mode='same') + s[-1]
    diff = (a - mod) * (1 if ref is new else -1); O = []
    for i in list(np.where(ok & far)[0]) + [IS, IN]:
        f = light(a, x[i], y[i], 2, pix)
        if i in (IN, IS) or 30 < f < largest: O.append((label, 'nucleus' if i == IN else 'star' if i == IS else 'field', G.source_id[i], round(f, 1), round(light(diff, x[i], y[i], 2, pix, False), 1)))
    in2 = np.median([light(a, x[i], y[i], 2, pix) / light(a, x[i], y[i], 4, pix) for i in stars]); rng = np.random.default_rng(0); Z = []
    clear = ~fftconvolve((new['bad'] | old['bad']).astype(float), np.ones((41, 41)), mode='same').round().astype(bool)
    while len(Z) < 1500:
        u, v = rng.uniform(60, 2 * half - 60, 2)
        if clear[int(v), int(u)] and np.hypot(u - half, v - half) * pix > 9: Z.append(light(diff, u, v, 2, pix, False))
    q = int(1.6 / pix); c = diff[half-q:half+q+1, half-q:half+q+1]; v, u = np.mgrid[-q:q+1, -q:q+1]; p = np.zeros(2)
    for _ in range(40): W = np.exp(-((u - p[0])**2 + (v - p[1])**2) / 2 / (.55 / pix)**2) * c; p = p + 2 * (np.array([(W * u).sum(), (W * v).sum()]) / W.sum() - p)
    n = O[-1][4]; T = [o for o in O if o[1] == 'field' and 60 < o[3] < 700]; rel = np.array([o[4] / o[3] for o in T])
    print(f"{label}: nucleus {n:+.0f} within 2 arcsec, {n / in2:+.0f} as a point ({in2:.2f} of a star's light lies within 2 arcsec); star next door {O[-2][4]:+.0f} of {O[-2][3]:.0f}; "
          f"{len(T)} field objects change by {spread(rel) * 100:.1f}% (largest {abs(rel).max() * 100:.1f}%); random places {spread(np.array(Z)):.1f}, as high as the nucleus: {(np.array(Z) >= n).sum()} of {len(Z)}; "
          f"place of the change: {np.hypot(*p) * pix:.2f} arcsec from the nucleus; {len(use)} objects set the blurring", flush=True)
    s = slice(half - 40, half + 41); return O, {k: v[s, s] for k, v in dict(new=a if ref is new else mod, old=a if ref is old else mod, diff=diff).items()}


z = [load(f, .263, 560) for f in ('decam_2016-03-01.fits', 'decam_2017-03-26.fits', 'decam_2018-02-24.fits')]
rows, cut = [], {}
for label, a, b, big in (('DECam z, 26 Mar 2017 minus 1 Mar 2016', z[1], z[0], 1500), ('DECam z, 26 Mar 2017 minus 24 Feb 2018', z[1], z[2], 1500)):
    o, c = pair(label, a, b, big); rows += o; cut.update({('a_' if b is z[0] else 'b_') + k: v for k, v in c.items()})
i = [load(f, .2, 850) for f in ('kids_i_2012.fits', 'kids_i_2018.fits')]
for big in (600, 1200):
    o, c = pair(f'KiDS i, 6 Feb 2018 minus 8 May 2012 (blurring from objects under {big})', i[1], i[0], big)
rows += o
pd.DataFrame(rows, columns=['pair', 'object', 'gaia_dr4', 'flux_uJy', 'change_uJy']).to_csv('images.csv', index=False); np.savez_compressed(D + 'cutouts.npz', **cut)
