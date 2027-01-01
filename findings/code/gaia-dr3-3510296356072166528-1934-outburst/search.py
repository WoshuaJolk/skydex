# Looks for the star on every plate in search.csv, from the public DASCH DR7 images, and compares the result with the table.
#   python3 search.py            all 1,659 images (ten minutes or more)
#   python3 search.py b58964     named plates only
# Each image is lined up on the bright neighbour HD 111980, moved to its place that year. The star passes if the darkest point
# in a square of 30 arcsec around its place is more than 8 times the noise and lies less than 15 arcsec from the centre. Needs measure.py beside it, and numpy, scipy and astropy.
import csv, os, sys
import numpy as np
from concurrent.futures import ThreadPoolExecutor
from scipy.ndimage import gaussian_filter, map_coordinates
import measure as M
c = M.cosd(M.DEC); ax = np.arange(-540, 541, 1.5); gx, gy = np.meshgrid(ax, ax)      # arcsec, west and north positive

def grid(v): return int(round((v + 540) / 1.5))
def peak(f, x, y, k):                                   # darkest point within k steps of x, y: its strength and its own place
    i, j = grid(y), grid(x); q = f[i - k:i + k + 1, j - k:j + k + 1]; a, b = np.unravel_index(q.argmax(), q.shape); return float(q.max()), ax[j - k + b], ax[i - k + a]

def lined_up(r):                                        # the image in units of its noise, how far HD 111980 is from its catalogue place, and its strength
    im = M.image(r["plate"], 193.26335, -18.46452, int(r["solution"]))
    if im is None: return None
    t = float(r["date_ut"][:4]) + (float(r["date_ut"][5:7]) - 0.5) / 12 - 2000
    hx = -(193.3127206 - M.RA) * c * 3600 - 0.2994 * t; hy = (-18.5222259 - M.DEC) * 3600 - 0.7958 * t
    x, y = im[1].world_to_pixel_values(M.RA - gx / 3600 / c, M.DEC + gy / 3600); p = map_coordinates(im[0], [y, x], order=1, cval=np.nan); cover = np.isfinite(p).mean()
    f = gaussian_filter(np.nan_to_num(p - np.nanmedian(p)), 2.5); f -= np.median(f); f /= 1.4826 * np.median(abs(f))
    if peak(-f, hx, hy, 30)[0] > peak(f, hx, hy, 30)[0]: f = -f         # some scans are negatives: HD 111980 shows which way up the image is
    h, x, y = peak(f, hx, hy, 30); i, j = grid(y), grid(x); q = np.clip(f[i - 15:i + 16, j - 15:j + 16], 0, None); q = np.where(q > 0.5 * q.max(), q, 0); yy, xx = np.mgrid[-15:16, -15:16]
    dx = x + 1.5 * (q * xx).sum() / q.sum() - hx; dy = y + 1.5 * (q * yy).sum() / q.sum() - hy
    return f, dx, dy, h, int(h > 12 and cover > 0.5 and np.hypot(dx, dy) < 40)

def one(r):                                             # usable, strength, passes, the darkest point's offset east and north, and the neighbour's strength
    if not r["date_ut"]: return r, (0, 0., 0, 0., 0., 0.)   # no date, so the neighbour cannot be placed
    L = lined_up(r)
    if L is None: return r, None
    f, dx, dy, h, usable = L; s, x, y = peak(f, dx, dy, 10)
    return r, (usable, s, int(s > 8 and np.hypot(x - dx, y - dy) < 15), dx - x, y - dy, h)

if __name__ == "__main__":
    R = [r for r in csv.DictReader(open(os.path.join(M.HERE, "search.csv"))) if not sys.argv[1:] or r["plate"] in sys.argv[1:]]; bad = 0
    with ThreadPoolExecutor(4) as pool:
        for r, v in pool.map(one, R):
            ok = v and v[0] == int(r["usable"]) and (not v[0] or (v[2] == int(r["passes_rule"]) and all(abs(a - float(r[k])) < 0.1 for a, k in ((v[1], "strength"), (v[3], "east_arcsec"), (v[4], "north_arcsec"), (v[5], "neighbour_strength"))))); bad += not ok
            if not ok or sys.argv[1:] or v[2]: print(r["date_ut"], r["plate"], "strength %.1f, passes %d, offset %.1f %.1f" % v[1:5] if v else "no image", r["note"], "" if ok else "| DIFFERS from the table: " + r["strength"])
    print("images", len(R), "that differ:", bad)
