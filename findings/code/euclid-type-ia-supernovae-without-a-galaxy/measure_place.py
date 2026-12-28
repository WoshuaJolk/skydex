"""Light at one place of a Euclid VIS mosaic cut-out, and how faint a dwarf galaxy would have been seen there.
Needs numpy, scipy, astropy and a cut-out of about 31 arcsec (FITS, from ESA's cut-out service; README.md).
usage: python measure_place.py PICTURE.fits RA_DEG DEC_DEG REDSHIFT"""
import sys
import warnings
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import binary_dilation, gaussian_filter, uniform_filter

warnings.filterwarnings('ignore')
path, ra, dec, z = sys.argv[1], *map(float, sys.argv[2:5])
hdu = [h for h in fits.open(path) if h.data is not None and h.data.ndim == 2][0]
im = hdu.data.astype(float)
to_ujy = 10 ** (.4 * (23.9 - hdu.header['MAGZERO']))
x, y = map(float, WCS(hdu.header).all_world2pix(ra, dec, 0))
mid = np.median(im[im != 0])
sig = 1.4826 * np.median(abs(im - mid))
mask = binary_dilation(uniform_filter(im - mid, 5) > 3 * sig / 5 * 1.3, iterations=3) | (im == 0)
gy, gx = np.mgrid[-12:13, -12:13]


def aperture(a, b, r):
    i, j = int(round(a)), int(round(b))
    return (im[j - 12:j + 13, i - 12:i + 13] * np.clip(r + .5 - np.hypot(gx - (a - i), gy - (b - j)), 0, 1)).sum()


# 1. flux in circles of 0.5 and 1.0 arcsec radius against 400 blank circles of the same picture
rng = np.random.default_rng(2)
blank = {5: [], 10: []}
while len(blank[10]) < 400:
    a, b = rng.uniform(15, im.shape[1] - 15), rng.uniform(15, im.shape[0] - 15)
    if not mask[int(b) - 8:int(b) + 9, int(a) - 8:int(a) + 9].any():
        for r in blank:
            blank[r].append(aperture(a, b, r))
yy, xx = np.indices(im.shape)
d = np.hypot(xx - x, yy - y)
sky = np.median(im[(d > 18) & (d < 35) & ~mask])
for r in blank:
    v = np.array(blank[r])
    s = 1.4826 * np.median(abs(v - np.median(v)))
    print(f'radius {r / 10} arcsec: {(aperture(x, y, r) - sky * np.pi * r * r) / s:.1f} sigma', end='')
    print(f'; 5 sigma limit for a point source: I_E {23.9 - 2.5 * np.log10(5 * s * to_ujy / .85):.1f}' if r == 5 else '')

# 2. planted dwarf galaxies: exponential discs with the sizes of nearby dwarfs, at blank places of the same picture
H = 41
Y, X = np.mgrid[-H:H + 1, -H:H + 1]
R = np.hypot(X, Y)
distance_modulus = 5 * np.log10(4283e6 * z * (1 + z * .77) / 10)
kpc_per_arcsec = 4283e3 * z * (1 + .77 * z) / (1 + z) ** 2 / 206265


def disc(half_light, q, pa, dx, dy):
    o, n = 5, 2 * H + 1
    g = (np.arange(n * o) - (n * o - 1) / 2) / o
    gx, gy = np.meshgrid(g - dx, g - dy)
    f = np.exp(-1.678 * np.hypot(gx * np.cos(pa) + gy * np.sin(pa), (gy * np.cos(pa) - gx * np.sin(pa)) / q) / (half_light / np.sqrt(q)))
    f = f.reshape(n, o, n, o).mean((1, 3))
    return gaussian_filter(f / f.sum(), .76)


def flux(c, r):
    return (c[R <= r] - np.median(c[(R > 25) & (R < 40)])).sum()


rng = np.random.default_rng(11)
mask = binary_dilation(uniform_filter(im - mid, 5) > 3 * sig / 5 * 1.3, iterations=2) | (im == 0)
places = []
for _ in range(40000):
    a, b = rng.integers(H + 1, im.shape[1] - H - 1), rng.integers(H + 1, im.shape[0] - H - 1)
    if not mask[b - 11:b + 12, a - 11:a + 12].any():
        places.append(im[b - H:b + H + 1, a - H:a + H + 1])
    if len(places) == 260:
        break
noise, seen = {}, {}
for M in np.arange(-8, -16.1, -.5):
    n = 0
    for i in rng.choice(len(places), 40, replace=len(places) < 40):
        half_light = max(10 ** (2.30 + .115 * (-8 - M) + rng.normal(0, .2)) / 1e3 / kpc_per_arcsec * 10, .5)
        t, off = rng.uniform(0, 2 * np.pi), 3 * np.sqrt(rng.uniform())
        r = round(max(5, min(half_light, 20)), 1)
        if r not in noise:
            v = np.array([flux(c, r) for c in places])
            noise[r] = 1.4826 * np.median(abs(v - np.median(v)))
        dwarf = 10 ** (.4 * (23.9 - M - distance_modulus)) / to_ujy * disc(half_light, rng.uniform(.5, 1), rng.uniform(0, np.pi), off * np.cos(t), off * np.sin(t))
        n += flux(places[i] + dwarf, r) > 5 * noise[r]
    seen[M] = n / 40
limit = next((M for M in seen if all(seen[k] >= .9 for k in seen if k <= M)), None)
print('share of planted dwarfs seen, by absolute I_E magnitude:', {float(k): float(v) for k, v in seen.items()})
print('at least 90% seen at absolute magnitude', limit, 'and brighter')
