"""The light of 24 October 2011 in CFHT's picture: place against Pan-STARRS's star list, brightness, and which motion fits its shape.
usage: python3 cfht.py cfht.fits stars.csv > cfht.txt      needs numpy, scipy, astropy
cfht.fits: chip 25 of exposure 1421454p (Canadian Astronomy Data Centre). stars.csv: Pan-STARRS DR2 mean table within 0.04 degrees with raMean, decMean, rMeanPSFMag, nDetections (MAST)."""
import csv, math, sys
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy import ndimage as nd
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
RA, DE, SCALE, MOTION, EXPOSURE = 53.691269, 44.821520, .187, 23.7, 150.146      # place in sightings.csv, arcseconds per pixel, arcseconds an hour, seconds
H = next(x for x in fits.open(sys.argv[1]) if x.data is not None and x.data.ndim == 2); a = H.data.astype(float); d = a - np.median(a[a > 0])
g = nd.gaussian_filter(d, 1.7); sg = 1.4826 * np.median(abs(g - np.median(g))); J, I = np.nonzero((g == nd.maximum_filter(g, 7)) & (g > 5 * sg)); k = (J > 12) & (I > 40) & (J < a.shape[0] - 12) & (I < a.shape[1] - 40); J, I = J[k], I[k]
def center(x, y, n=5):
    for _ in range(4):
        i, j = int(round(x)), int(round(y)); b = d[j - n:j + n + 1, i - n:i + n + 1]
        if b.shape != (2 * n + 1, 2 * n + 1): return np.nan, np.nan
        yy, xx = np.mgrid[j - n:j + n + 1, i - n:i + n + 1]; f = np.clip(b - np.median(b[[0, -1]]), 0, None) * np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / 2 / 2.2 ** 2); x, y = (f * xx).sum() / f.sum(), (f * yy).sum() / f.sum()
    return x, y
P = np.array([center(float(x), float(y)) for x, y in zip(I, J)]); ok = np.isfinite(P[:, 0]); P = P[ok]; height = g[J[ok], I[ok]] / sg
def flat(ra, de): r, q, r0, q0 = map(np.radians, (ra, de, RA, DE)); c = np.sin(q0) * np.sin(q) + np.cos(q0) * np.cos(q) * np.cos(r - r0); return np.stack([np.degrees(np.cos(q) * np.sin(r - r0) / c) * 3600, np.degrees((np.cos(q0) * np.sin(q) - np.sin(q0) * np.cos(q) * np.cos(r - r0)) / c) * 3600], 1)
R = np.array([[float(q[c]) for c in ("raMean", "decMean", "rMeanPSFMag", "nDetections")] for q in csv.DictReader(open(sys.argv[2]))]); X = flat(R[:, 0], R[:, 1])[(R[:, 2] > 17) & (R[:, 2] < 21.3) & (R[:, 3] > 8)]; T = cKDTree(X)
U = flat(*WCS(H.header).all_pix2world(P[:, 0], P[:, 1], 0)); b = height > 30; D = np.array([X[q] - p for p in U[b] for q in T.query_ball_point(p, 60)]); h, e1, e2 = np.histogram2d(D[:, 0], D[:, 1], bins=120); i, j = np.unravel_index(h.argmax(), h.shape); V = U + [(e1[i] + e1[i + 1]) / 2, (e2[j] + e2[j + 1]) / 2]
def curve(p, n=3): x, y = p[:, 0] / 1000 - 1, p[:, 1] / 2300 - 1; return np.stack([x ** i * y ** j for i in range(n + 1) for j in range(n + 1 - i)], 1)
for r in (2., 1., .4, .25, .2): q, m = T.query(V[b]); o = q < r; M = np.linalg.lstsq(curve(P[b][o]), X[m[o]], rcond=None)[0]; V = curve(P) @ M; rest = X[m[o]] - V[b][o]
print("stars used %d, typical distance from the list %.3f east %.3f north arcseconds" % (o.sum(), *(1.48 * np.median(abs(rest), 0))))
L = np.hypot(*V.T).argmin(); x0, y0 = P[L]; print("the light: %.1f times the noise in the smoothed picture" % height[L]); w = []
for i in np.nonzero(b & (height < 400) & (np.hypot(P[:, 0] - x0, P[:, 1] - y0) < 900))[0][:60]:
    x, y = P[i]; ii, jj = int(round(x)), int(round(y)); z = d[jj - 8:jj + 9, ii - 8:ii + 9]
    if z.shape == (17, 17): yy, xx = np.mgrid[jj - 8:jj + 9, ii - 8:ii + 9]; w.append(abs(least_squares(lambda p: (p[0] * np.exp(-((xx - p[1]) ** 2 + (yy - p[2]) ** 2) / 2 / p[3] ** 2) + p[4] - z).ravel(), [z.max(), x, y, 1.8, 0]).x[3]))
w = np.median(w); print("stars are %.2f arcseconds wide" % (w * 2.355 * SCALE)); B = 9; ii, jj = int(round(x0)), int(round(y0)); yy, xx = np.mgrid[jj - B:jj + B + 1, ii - B:ii + B + 1]; z = d[jj - B:jj + B + 1, ii - B:ii + B + 1]; s = d[jj - 150:jj + 100, ii - 150:ii + 150]; noise = 1.4826 * np.median(abs(s - np.median(s)))
use = ~nd.binary_dilation(z < -8 * noise); print("pixels left out (dead column): %d of %d" % ((~use).sum(), use.size))
at = lambda x, y: (curve(np.array([[x, y]])) @ M)[0]; Q = np.linalg.pinv(np.stack([(at(x0 + 1, y0) - at(x0 - 1, y0)) / 2, (at(x0, y0 + 1) - at(x0, y0 - 1)) / 2], 1)); full = MOTION * EXPOSURE / 3600
def fit(angle, length):
    m = Q @ [math.sin(math.radians(angle)) * length, math.cos(math.radians(angle)) * length]; star = lambda x, y: sum(np.exp(-((xx - x - m[0] * q) ** 2 + (yy - y - m[1] * q) ** 2) / 2 / w ** 2) for q in np.linspace(-.5, .5, 11)) / 11 / (2 * np.pi * w * w)
    return least_squares(lambda p: ((p[0] * star(p[1], p[2]) + p[3] + p[4] * (xx - ii) + p[5] * (yy - jj) - z)[use] / noise), [z.max() * 20, x0, y0, 0, 0, 0], x_scale=[100, .3, .3, 1, 1, 1])
for name, angle, length in (("a point", 0, 0), ("the foretold motion", 279, full), ("the same length across it", 9, full), ("half the motion", 279, full / 2), ("one and a half times", 279, full * 1.5), ("twice the motion", 279, full * 2)):
    r = fit(angle, length); C = np.linalg.inv(r.jac.T @ r.jac); print("%-27s chi-square %.0f for %d pixels, light %.1f times its error, magnitude r %.2f, place %.2f east %.2f north of the listed one, error %.2f" % (name, 2 * r.cost, use.sum(), r.x[0] / math.sqrt(C[0, 0]), H.header["PHOT_C"] + 2.5 * math.log10(EXPOSURE) - 2.5 * math.log10(r.x[0]), *at(r.x[1], r.x[2]), math.sqrt(C[1, 1]) * SCALE))
print("chi-square by direction (degrees from north to east):", ", ".join("%d: %.0f" % (q, 2 * fit(q, full).cost) for q in range(0, 180, 15)))
