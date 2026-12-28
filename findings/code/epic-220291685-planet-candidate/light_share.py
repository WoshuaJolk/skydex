"""Share of the light in the photometric aperture that comes from EPIC 220291685 itself, measured on the median image.

The star sits in the wing of the much brighter K2 targets EPIC 220291406 and EPIC 220291474.  Its own image (two pixel-integrated Gaussians) and a smooth
wing (exponential of a quadratic surface) are fitted together to the unsaturated pixels around it, for three radii.
Needs numpy, scipy and astropy, and the pixel file that check_signal.py downloads.   Run: python light_share.py
"""
import gzip, io
from pathlib import Path

import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
from scipy.special import erf

FILE, RA, DEC, G = "ktwo220291474-c08_lpd-targ.fits.gz", 11.476285, 2.458687, 17.350
BRIGHT, LIMIT, COLUMN = (5.2, 5.1), 6000., False          # pixel position of the bright star; brightest pixel used (e/s); leave out its bleed column

with fits.open(io.BytesIO(gzip.decompress(Path(__file__).with_name(FILE).read_bytes()))) as h:
    good = h[1].data["QUALITY"] == 0; M = np.nanmedian(h[1].data["FLUX"][good], 0); x0, y0 = WCS(h[2].header).all_world2pix([[RA, DEC]], 0)[0]
yy, xx = np.mgrid[:M.shape[0], :M.shape[1]]; X, Y = xx - x0, yy - y0; d = np.hypot(X, Y); ap = d < 1.6
use0 = np.isfinite(M) & (np.hypot(xx - BRIGHT[0], yy - BRIGHT[1]) > 1.9) & (M < LIMIT)
if COLUMN: use0 &= ~((abs(xx - BRIGHT[0]) < 1) & (yy < 7))


def image(x, y, s, k):
    e = lambda u, w: erf((u + .5) / w / 2 ** .5) - erf((u - .5) / w / 2 ** .5)
    return .25 * e(xx - x, s) * e(yy - y, s * k)


def star(p): return p[6] * ((1 - p[11]) * image(x0 + p[9], y0 + p[10], p[7], p[8]) + p[11] * image(x0 + p[9], y0 + p[10], 2.2 * p[7], p[8]))
def wing(p): return np.exp(np.clip(p[0] + p[1] * X + p[2] * Y + p[3] * X * X + p[4] * X * Y + p[5] * Y * Y, -20, 12)) + 5


err = np.sqrt(np.abs(M) + (.08 * M) ** 2 + 16); shares = []
for r in (3., 3.6, 4.2):
    use = use0 & (d < r)
    prior = lambda p: np.r_[p[9:11] / .15, (p[7] - .62) / .15, (p[8] - 1) / .15, (p[11] - .15) / .1, p[3:6]]
    z = least_squares(lambda p: np.r_[((star(p) + wing(p) - M) / err)[use], prior(p)], [5, 0, -.8, 0, 0, 0, 1.74e5 * 10 ** (-.4 * (G - 12)), .62, 1, 0, 0, .15], loss="soft_l1", max_nfev=4000)
    e = np.linalg.pinv(z.jac.T @ z.jac)[6, 6] ** .5; s = star(z.x)[ap].sum() / M[ap].sum(); shares.append(s)
    print(f"pixels within {r:.1f}: {use.sum()} used, star {z.x[6]:.0f} +- {e:.0f} e/s, aperture {M[ap].sum():.0f} e/s, share of the star {s:.3f} +- {s * e / z.x[6]:.3f}")
print(f"mean share {np.mean(shares):.3f}")