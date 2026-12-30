"""python3 spitzer_again.py FOLDER   (numpy, scipy, astropy; half a minute)
Second program for the glow, written separately from the first one: light in a circle instead of a fitted star shape.
FOLDER holds the 58 pictures of spitzer_files.csv (549 MB, public at IRSA). Always a change: each visit less the mean of the 23 visits of
2014 to 2019, after that mean has been brought to the sharpness of the visit. North is up in the grid, one pixel is 0.6 arcseconds."""
import csv, os, sys
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter, map_coordinates, shift
from scipy.optimize import least_squares

RA, DEC, PX, HALF = 24.204658, 15.769885, .6, 60        # Hubble's place, pixel and half width of the grid (arcseconds)
UNIT = 23.50443 * PX ** 2                               # MJy/sr -> microjansky in a pixel
CIRCLES = {"3.6": {(2.4, 7.2): 1.215, (3.6, 8.4): 1.125}, "4.5": {(2.4, 7.2): 1.233, (3.6, 8.4): 1.120}}      # circle, outer edge of the ring: share of the light lost (instrument handbook)
N = int(round(HALF / PX)); axis = np.arange(-N, N + 1) * PX; east, north = np.meshgrid(-axis, axis)


def cut(path, de=0., dn=0.):
    with fits.open(path) as h: d = h[0].data.astype(float); w = WCS(h[0].header)
    x, y = w.all_world2pix(RA + (east + de) / 3600 / np.cos(np.radians(DEC)), DEC + (north + dn) / 3600, 0)
    x0, y0 = max(int(np.nanmin(x)) - 6, 0), max(int(np.nanmin(y)) - 6, 0); s = d[y0:int(np.nanmax(y)) + 8, x0:int(np.nanmax(x)) + 8]
    if not s.size: return np.full(x.shape, np.nan)
    bad = ~np.isfinite(s); s = np.where(bad, np.nanmedian(s), s)
    o = map_coordinates(s, [y - y0, x - x0], order=3, mode="constant", cval=np.nan)
    o[map_coordinates(bad.astype(float), [y - y0, x - x0], order=1, mode="constant", cval=1) > .02] = np.nan
    return o


def offset(im, ref, use):
    def rest(p):
        a = shift(np.nan_to_num(im), p, order=3, mode="nearest")[use]; A = np.vstack([a, np.ones_like(a)]).T
        return A @ np.linalg.lstsq(A, ref[use], rcond=None)[0] - ref[use]
    return least_squares(rest, [0, 0], diff_step=.05).x


def sharpen(ref, im, use, K=4):
    "best 9 x 9 kernel plus a tilted sky that turns the mean picture into the visit"
    n = ref.shape[0]; yy, xx = np.mgrid[0:n, 0:n] / n; R = np.nan_to_num(ref); steps = [(i, j) for i in range(-K, K + 1) for j in range(-K, K + 1)]
    A = np.array([np.roll(R, s, (0, 1))[use] for s in steps] + [np.ones(use.sum()), xx[use], yy[use]]).T; y = im[use]
    damp = 2e-5 * np.trace(A.T @ A) / A.shape[1] * np.eye(A.shape[1]); damp[-3:] = 0
    c = np.linalg.solve(A.T @ A + damp, A.T @ y); r = y - A @ c; w = abs(r) < 5 * 1.4826 * np.median(abs(r)); c = np.linalg.solve(A[w].T @ A[w] + damp, A[w].T @ y[w])
    return sum(q * np.roll(R, s, (0, 1)) for q, s in zip(c, steps)) + c[-3] + c[-2] * xx + c[-1] * yy, c[:-3].sum()


def circle(im, e, n, r, ro, sub=3):
    a = np.arange(-int(ro / PX * sub) - sub, int(ro / PX * sub) + sub + 1) / sub * PX; ee, nn = np.meshgrid(a, a); d = np.hypot(ee, nn)
    v = map_coordinates(im, [N + (n + nn) / PX, N - (e + ee) / PX], order=1, mode="constant", cval=np.nan)
    return np.nan if np.isnan(v[d < r]).any() else (v[d < r] - np.nanmedian(v[(d >= r) & (d < ro)])).sum() * UNIT / sub ** 2


files = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "spitzer_files.csv"))))
for band in ("3.6", "4.5"):
    F = [r for r in files if r["micrometers"] == band]; path = [os.path.join(sys.argv[1], r["file"]) for r in F]; date = [r["date"] for r in F]
    P = np.array([cut(p) for p in path]); late = np.array([d > "2014" for d in date]); inner = np.zeros(P[0].shape, bool); inner[8:-8, 8:-8] = True
    use = inner & np.isfinite(P).all(0); ref = P[late].mean(0)
    for i, p in enumerate(path): dy, dx = offset(P[i], ref, use); P[i] = cut(p, dx * PX, -dy * PX)
    ref = P[late].mean(0); use = inner & np.isfinite(P).all(0) & (np.hypot(east, north) > 6); D = []
    for i in range(len(P)): m, s = sharpen(ref if not late[i] else (ref * late.sum() - P[i]) / (late.sum() - 1), P[i], use); D.append((P[i] - m) / s)
    D = np.array(D); ground = gaussian_filter(np.nan_to_num(ref), 2); steep = np.hypot(*np.gradient(ground)); rng = np.random.default_rng(5); like = []
    for e, n in rng.uniform(-45, 45, (60000, 2)):       # other places with background light like this one
        i, j = int(round(N + n / PX)), int(round(N - e / PX))
        if np.hypot(e, n) > 8 and abs(ground[i, j] / ground[N, N] - 1) < .35 and steep[i, j] < max(2 * steep[N, N], .02) and all(np.hypot(e - a, n - b) > 4 for a, b in like): like.append((e, n))
    print(band, "micrometers:", sum(~late), "early and", sum(late), "late visits,", len(like), "places with like background")
    for (r, ro), up in CIRCLES[band].items():
        for name, pick in (("July 2004", ["2004"]), ("January 2005", ["2005"]), ("August 2006", ["2006"]), ("August 2007", ["2007"]), ("January 2008", ["2008"])):
            d = np.nanmean([x for x, t in zip(D, date) if t[:4] in pick], 0); s = np.array([circle(d, e, n, r, ro) * up for e, n in like]); s = s[np.isfinite(s)]
            print("   circle %.1f arcseconds  %-13s %5.1f microjansky, scatter at the like places %.1f" % (r, name, circle(d, 0, 0, r, ro) * up, 1.4826 * np.median(abs(s - np.median(s)))))
