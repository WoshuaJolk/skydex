"""The weak light of 2 May 2021 in the Dark Energy Camera's picture: brightness and direction of motion, and how often such a light turns up by chance.
usage: python3 decam.py 2021.fits.fz 2025.fits.fz > decam.txt      needs numpy, scipy, astropy
2021: the chip with CCDNUM 23 of c4d_210502_040951_ooi_i_v1. 2025: CCDNUM 5 of the i picture of 20 May 2025, 23:59:13 UTC, program 2025A-602953 (both NOIRLab Astro Data Archive)."""
import math, sys
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy import ndimage as nd
RA, DE, FULL = 193.516526, -28.241672, 24.6 * 256 / 3600      # place in sightings.csv, foretold motion during the exposure in arcseconds
def load(f): H = fits.open(f); h = next(x for x in H if x.data is not None and x.data.ndim == 2); return h.data.astype(float), WCS(h.header), h.header["FWHM"], H[0].header["MAGZERO"]
def search(a, wide, m=(0, 0)):
    """light of a star (or a trail) at every pixel, in counts, after taking out the ground"""
    g = np.kron(nd.median_filter(a[::4, ::4], 15), np.ones((4, 4)))[:a.shape[0], :a.shape[1]]; g = np.pad(g, ((0, a.shape[0] - g.shape[0]), (0, a.shape[1] - g.shape[1])), mode="edge"); d = a - nd.gaussian_filter(g, 8); s = 1.4826 * np.median(abs(d - np.median(d))); n = int(3 * wide); yy, xx = np.mgrid[-n:n + 1, -n:n + 1]
    P = sum(np.exp(-((xx - m[0] * q) ** 2 + (yy - m[1] * q) ** 2) / 2 / (wide / 2.355) ** 2) for q in np.linspace(-.5, .5, 7)); P /= P.sum(); return d, s, nd.convolve(np.clip(d, -50 * s, 200 * s), P[::-1, ::-1], mode="constant") / (P * P).sum()
def spread(F): m = np.median(F); return m, 1.4826 * np.median(abs(F - m))
a, w, wide, zero = load(sys.argv[1]); I = np.linalg.inv(w.pixel_scale_matrix * 3600); trail = lambda angle, l=FULL: I @ [math.sin(math.radians(angle)) * l, math.cos(math.radians(angle)) * l]; x0, y0 = w.all_world2pix([[RA, DE]], 0)[0]; X, Y = int(round(x0)), int(round(y0))
for name, m in (("a point", (0, 0)), ("the foretold motion", trail(293)), ("the same length across it", trail(23))):
    d, s, F = search(a, wide, m); md, sp = spread(F[Y - 400:Y + 400, max(0, X - 400):X + 400]); q = F[Y - 4:Y + 5, X - 4:X + 5].max() - md; print("simple filter, %-26s %.1f times the noise, magnitude i %.2f" % (name + ":", q / sp, zero - 2.5 * math.log10(q)))
k = wide / 2.355; noise = 1.4826 * np.median(abs(d - np.median(d)))
for B, deg in ((6, 0), (6, 1), (7, 1), (9, 2), (9, 3)):
    yy, xx = np.mgrid[Y - B:Y + B + 1, X - B:X + B + 1]; z = a[Y - B:Y + B + 1, X - B:X + B + 1].ravel(); u, v = (xx - X) / B, (yy - Y) / B; ground = np.stack([(u ** i * v ** j).ravel() for i in range(deg + 1) for j in range(deg + 1 - i)], 1); c0 = ((z - ground @ np.linalg.lstsq(ground, z, rcond=None)[0]) ** 2).sum() / noise ** 2; out = []
    for name, m in (("point", (0, 0)), ("along", trail(293)), ("across", trail(23))):
        best = (9e9,)
        for x in np.arange(x0 - 5, x0 + 5.01, .25):
            for y in np.arange(y0 - 5, y0 + 5.01, .25):
                p = sum(np.exp(-((xx - x - m[0] * q) ** 2 + (yy - y - m[1] * q) ** 2) / 2 / k / k) for q in np.linspace(-.5, .5, 9)) / 9 / (2 * np.pi * k * k); A = np.c_[p.ravel(), ground]; c = np.linalg.lstsq(A, z, rcond=None)[0]; r = ((z - A @ c) ** 2).sum() / noise ** 2
                if c[0] > 0 and r < best[0]: best = (r, c[0], math.sqrt(np.linalg.inv(A.T @ A)[0, 0]) * noise)
        out.append("%s: fits better by %.0f than no light, %.1f errors, i %.2f" % (name, c0 - best[0], best[1] / best[2], zero - 2.5 * math.log10(best[1])))
    print("fit in a box of %d pixels, ground of degree %d | %s" % (2 * B + 1, deg, " | ".join(out)))
b, w2, wide2, zero2 = load(sys.argv[2]); _, _, F2 = search(b, wide2); m2, s2 = spread(F2[200:-200, 200:-200]); d, s, F = search(a, wide, trail(293)); m1, s1 = spread(F[200:-200, 200:-200]); S = (F - m1) / s1; x, y = w2.all_world2pix([[RA, DE]], 0)[0]; print("the same place in 2025: %.1f times the noise, a light of five times the noise would have i %.1f" % ((F2[int(round(y)), int(round(x))] - m2) / s2, zero2 - 2.5 * math.log10(5 * s2)))
J, Q = np.nonzero((S == nd.maximum_filter(S, 7)) & (S > 4.5)); ok = (J > 30) & (Q > 30) & (J < a.shape[0] - 30) & (Q < a.shape[1] - 30); J, Q = J[ok], Q[ok]; inside = lambda x, y: (x > 30) & (y > 30) & (x < b.shape[1] - 30) & (y < b.shape[0] - 30)
X2, Y2 = w2.all_world2pix(*w.all_pix2world(Q, J, 0), 0); k = inside(X2, Y2); g = np.random.default_rng(1); area = inside(*w2.all_world2pix(*w.all_pix2world(g.uniform(30, a.shape[1] - 30, 20000), g.uniform(30, a.shape[0] - 30, 20000), 0), 0)).mean() * (a.shape[0] - 60) * (a.shape[1] - 60) * .262 ** 2
N = nd.maximum_filter((F2 - m2) / s2, 7); n = sum(1 for x, y in zip(X2[k], Y2[k]) if N[int(round(y)), int(round(x))] < 2.5); print("chance: %d lights of 4.5 times the noise or more in 2021 have nothing in 2025, in %.0f square arcseconds. Within 3 arcseconds of a given place one expects %.4f" % (n, area, n / area * math.pi * 9))
