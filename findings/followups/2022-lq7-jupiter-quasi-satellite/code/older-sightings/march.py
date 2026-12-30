"""The Dark Energy Camera's picture of 27 March 2021: is there a light where the orbit with the light of 2 May foretells 2022 LQ7, and where the orbit without it does?
usage: python3 march.py 2021-03-27.fits.fz 2015a.fits.fz 2015b.fits.fz 2015c.fits.fz 2021-05-01.fits.fz > march.txt      needs numpy, scipy, astropy. Five minutes.
2021-03-27: the chip with CCDNUM 28 of c4d_210327_041550_ooi_i_v1. 2015a, 2015b: CCDNUM 53 and 52 of the r pictures of 6 June 2015, 02:18 and 02:22 UTC. 2015c: CCDNUM 41 of the r picture of 27 April 2015, 02:31 UTC.
2021-05-01: CCDNUM 54 of the i picture of 05:22 UTC. The later pictures only say where a star stands.
Marks, written down before the picture was measured: at least 4 times the noise in the search area around the first place, at most 1 in 100 random places as strong, nothing there in 2015."""
import math, sys
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy import ndimage as nd
# places for the middle of the exposure (04:16:59 UTC) from orbits with weighting A; half length of the search area in arcseconds: two errors and 0.3
PLACES = (("with the light of 2 May", 200.097435, -29.376538, .9), ("without it", 200.097950, -29.376792, 2.2)); HALF_WIDTH, LONG_AXIS = .5, math.radians(121)
SPEED, TOWARDS, SECONDS, MARK = 22.5, 267, 138, 4.   # arcseconds an hour, degrees from north over east

def load(name): H = fits.open(name); h = next(x for x in H if x.data is not None and x.data.ndim == 2); return h.data.astype(float), WCS(h.header), h.header["FWHM"], H[0].header["MAGZERO"]
def flat(a):
    """the picture minus its ground (median of 129 by 129 pixels), and the scatter of a pixel"""
    g = nd.zoom(nd.median_filter(a[::4, ::4], 33), 4, order=1)[:a.shape[0], :a.shape[1]]; d = a - np.pad(g, ((0, a.shape[0] - g.shape[0]), (0, a.shape[1] - g.shape[1])), mode="edge"); return d, 1.4826 * np.median(abs(d - np.median(d)))
def shape(wide, m, n=None): k = wide / 2.3548; n = n or int(2.5 * wide + max(map(abs, m))); y, x = np.mgrid[-n:n + 1, -n:n + 1]; P = sum(np.exp(-((x - m[0] * q) ** 2 + (y - m[1] * q) ** 2) / 2 / k / k) for q in np.linspace(-.5, .5, 11)); return P / P.sum()
def light(d, s, wide, m): P = shape(wide, m); Q = P - P.mean(); return nd.convolve(np.clip(d, -20 * s, 60 * s), Q[::-1, ::-1], mode="constant") / (P * Q).sum()
a, w, wide, zero = load(sys.argv[1]); I = np.linalg.inv(w.pixel_scale_matrix * 3600); d, s = flat(a); q = SPEED * SECONDS / 3600; trail = I @ np.array([math.sin(math.radians(TOWARDS)) * q, math.cos(math.radians(TOWARDS)) * q]); F = light(d, s, wide, trail)
later = []
for f in sys.argv[2:]:
    b, v, wide2, _ = load(f); e, s2 = flat(b); G = light(e, s2, wide2, (0, 0)); c = G[100:-100, 100:-100]; m = np.median(c); later.append((v, nd.maximum_filter((G - m) / (1.4826 * np.median(abs(c - m))), footprint=np.hypot(*np.mgrid[-12:13, -12:13]) <= 11.5), b.shape))
inside = lambda x, y, n: (x > 25) & (y > 25) & (x < n[1] - 25) & (y < n[0] - 25)
print("27 March 2021, a trail of %.2f arcseconds" % q)
for name, ra, de, half in PLACES:
    st = np.arange(-half, half + .01, .13); sn, cs = math.sin(LONG_AXIS), math.cos(LONG_AXIS); E = [(e, n) for e in st for n in st if ((e * sn + n * cs) / half) ** 2 + ((e * cs - n * sn) / HALF_WIDTH) ** 2 <= 1]; O = np.array([I @ np.array(q) for q in E])
    def best(F, x, y): v = nd.map_coordinates(F, [y + O[:, 1], x + O[:, 0]], order=1); return v.max(), E[v.argmax()]
    at = lambda x, y: nd.map_coordinates(F, [[y], [x]], order=1)[0]
    g = np.random.default_rng(27); X, Y = g.uniform(30, a.shape[1] - 30, 60000), g.uniform(30, a.shape[0] - 30, 60000); R, D = w.all_pix2world(X, Y, 0); keep, covered = np.ones(60000, bool), np.zeros(60000, bool)
    for j, (v, G, n) in enumerate(later):
        x, y = v.all_world2pix(R, D, 0); k = inside(x, y, n); z = np.zeros(60000); z[k] = G[np.round(y[k]).astype(int), np.round(x[k]).astype(int)]; keep &= ~(k & (z >= 3.5)); covered |= k & (j < 3)
    keep &= covered; P = list(zip(X[keep], Y[keep])); c = np.array([at(*q) for q in P]); mid = np.median(c); e = 1.4826 * np.median(abs(c - mid)); c = (c - mid) / e; b = (np.array([best(F, *q)[0] for q in P]) - mid) / e
    x, y = w.all_world2pix([(ra, de)], 0)[0]; v, o = best(F, x, y); here = (at(x, y) - mid) / e; v = (v - mid) / e
    print("\nplace foretold %s: %.6f %.6f, search area %.1f by %.1f arcseconds to each side" % (name, ra, de, half, HALF_WIDTH)); print("light exactly there: %.1f times the noise; strongest in the search area: %.1f, %.2f east %.2f north of the place, i %.2f" % (here, v, *o, zero - 2.5 * math.log10(max(v * e, 1))))
    print("random places without a star: %d; as strong exactly there: %d; as strong in the same search area: %d; %.0f times the noise or more: %d" % (len(P), (c >= here).sum(), (b >= v).sum(), MARK, (b >= MARK).sum()))
    r = []
    for u, G, n in later[:2]:
        i, j = u.all_world2pix([(ra, de)], 0)[0]
        if inside(i, j, n): r.append("%.1f" % G[int(round(j)), int(round(i))])
    print("strongest light within 3 arcseconds on 6 June 2015: " + " and ".join(r) + " times the noise")
    if half < 1:
        T = shape(wide, trail, 14); print("a light of five times the noise has i %.1f. Planted lights that reach %.0f times the noise:" % (zero - 2.5 * math.log10(5 * e), MARK))
        for mag in (22.8, 23., 23.2, 23.4, 23.6, 23.8):
            hit = []
            for x, y in P[:300]:
                o = I @ np.array(E[g.integers(len(E))]) * .8; i, j = x + o[0], y + o[1]; i0, j0 = int(round(i)), int(round(j))
                if 60 < i0 < a.shape[1] - 60 and 60 < j0 < a.shape[0] - 60: z = d[j0 - 45:j0 + 46, i0 - 45:i0 + 46].copy(); z[31:60, 31:60] += 10 ** (.4 * (zero - mag)) * nd.shift(T, (j - j0, i - i0), order=1); hit.append((best(light(z, s, wide, trail), x - i0 + 45, y - j0 + 45)[0] - mid) / e)
            print("  i %.1f: %.0f of 100" % (mag, 100 * np.mean(np.array(hit) >= MARK)))
