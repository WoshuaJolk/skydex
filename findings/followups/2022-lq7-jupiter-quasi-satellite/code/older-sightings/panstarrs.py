"""Adds Pan-STARRS's single pictures of autumn 2011 along the foretold path of 2022 LQ7 and compares with random places without a star.
usage: python3 panstarrs.py paths.csv [table.csv] > panstarrs.txt      needs numpy, scipy, astropy
paths.csv: picture, day (MJD, middle), right ascension, declination, from the orbit with both sightings. The pictures come from the open copy at Amazon (about 60 MB, by byte ranges)
and are kept in the folder cuts/. The Pan-STARRS places are 0.19 arcseconds west and 0.15 north of the star list's, which is taken out here."""
import csv, glob, http.client, io, math, os, sys, time
import numpy as np
from astropy.io import fits
from scipy import ndimage as nd
COLOR = {"g": .55, "r": -.15, "i": -.35}      # a dark, slightly reddish body: magnitude in the filter minus V

class Far(io.RawIOBase):
    """a file on the server, read in blocks of one megabyte. Every answer but 206 stops the program"""
    def __init__(s, path): s.path, s.kept, s.at, s.n = "/panstarrs/ps1/public" + path, {}, 0, None; s.block(0)
    def block(s, k):
        if k not in s.kept:
            c = http.client.HTTPSConnection("stpubdata.s3.amazonaws.com", timeout=60); c.request("GET", s.path, headers={"Range": "bytes=%d-%d" % (k << 20, (k + 1 << 20) - 1)}); r = c.getresponse()
            if r.status != 206: sys.exit("answer %d for %s" % (r.status, s.path))
            s.kept[k] = r.read(); s.n = int(r.getheader("Content-Range").split("/")[1]); time.sleep(.3)
        return s.kept[k]
    def readable(s): return True
    def seekable(s): return True
    def tell(s): return s.at
    def seek(s, o, w=0): s.at = (0, s.at, s.n)[w] + o; return s.at
    def read(s, n=-1):
        n = s.n - s.at if n is None or n < 0 else min(n, s.n - s.at); a, e = s.at, s.at + max(n, 0); s.at = e
        return b"".join(s.block(k) for k in range(a >> 20, (max(e, a + 1) - 1 >> 20) + 1))[a - (a >> 20 << 20):][:e - a]
    def readinto(s, b): d = s.read(len(b)); b[:len(d)] = d; return len(d)

def cut(name, ra, de, size=300):
    """a piece of 75 by 75 arcseconds around the place, in counts"""
    f = "cuts/" + name + ".npz"
    if not os.path.exists(f):
        p = name.split("."); u = fits.open(Far("/rings.v3.skycell/%s/%s/%s.fits" % (p[3], p[4], name)), lazy_load_hdus=True, memmap=False)[1]; h = u.header
        r0, d0, r, d = map(math.radians, (h["CRVAL1"], h["CRVAL2"], ra, de)); c = math.sin(d0) * math.sin(d) + math.cos(d0) * math.cos(d) * math.cos(r - r0)
        t = np.degrees([math.cos(d) * math.sin(r - r0) / c, (math.cos(d0) * math.sin(d) - math.sin(d0) * math.cos(d) * math.cos(r - r0)) / c]); M = np.array([[h.get("PC00%d00%d" % (i, j), float(i == j)) * h["CDELT%d" % i] for j in (1, 2)] for i in (1, 2)])
        x, y = np.linalg.solve(M, t) + [h["CRPIX1"] - 1, h["CRPIX2"] - 1]; i, j = int(round(x)) - size // 2, int(round(y)) - size // 2; o = np.full((size, size), np.nan); ny, nx = u.shape; a, b, c, d = max(0, j), min(ny, j + size), max(0, i), min(nx, i + size)
        if b > a and d > c: o[a - j:b - j, c - i:d - i] = u.section[a:b, c:d]
        os.makedirs("cuts", exist_ok=True)
        np.savez(f, o=o.astype(np.float32), x=x - i, y=y - j, zero=float(h["FPA.ZP"]) + 2.5 * math.log10(float(h["EXPTIME"])), seeing=float(h["CHIP.SEEING"]))
    z = np.load(f); return z["o"].astype(float), float(z["x"]) + .75, float(z["y"]) + .6, float(z["zero"]), float(z["seeing"])

rng = np.random.default_rng(5); q = rng.uniform(-28, 28, (20000, 2)); q = q[np.hypot(*q.T) > 3]; g = np.arange(-1.6, 1.61, .1); GE, GN = np.meshgrid(g, g); A = []; table = []
for r in csv.DictReader(open(sys.argv[1])):
    name, day = r["picture"], float(r["mjd_middle"]); o, x, y, zero, see = cut(name, float(r["ra_deg"]), float(r["dec_deg"])); i, j = int(round(x)), int(round(y)); band = name.split(".wrp.")[1][0]
    if not np.isfinite(o[j - 5:j + 6, i - 5:i + 6]).all(): table.append([name, "%.4f" % day, band, "gap", "", "", ""]); continue
    ok = np.isfinite(o); d = np.where(ok, o - np.median(o[ok]), 0); d = np.where(ok, d - nd.zoom(nd.median_filter(d[::3, ::3], 15), 3, order=1)[:300, :300], 0); w = max(see, 2.7) / 2.355 * 1.05
    F = nd.gaussian_filter(d, w) * 4 * math.pi * w * w; e = 1.4826 * np.median(abs(F[ok] - np.median(F[ok]))); c = 10 ** (.4 * (zero - COLOR[band])) * 1e-9
    at = lambda E, N: nd.map_coordinates(F, [y + np.asarray(N) / .25, x - np.asarray(E) / .25], order=1); free = nd.map_coordinates(nd.minimum_filter(ok.astype(float), 7), [y + q[:, 1] / .25, x - q[:, 0] / .25], order=0) > .5
    A.append((c, e, at(q[:, 0], q[:, 1]), at(GE, GN), free, round(day - 55800))); table.append([name, "%.4f" % day, band, "yes", "%.1f" % (22.5 - 2.5 * math.log10(5 * e / c)), "%.1f" % (at([0.], [0.])[0] / e), "%.1f" % (at([.2], [.5])[0] / e)])
c, e = np.array([a[0] for a in A]), np.array([a[1] for a in A]); Q, G = np.array([a[2] for a in A]), np.array([a[3] for a in A]); night = np.array([a[5] for a in A]); clean = np.array([a[4] for a in A]).all(0) & (abs(Q / e[:, None]) < 5).all(0)
def add(X, k): w = c[k] / e[k] ** 2; return np.tensordot(w, X[k], 1) / math.sqrt((c[k] ** 2 / e[k] ** 2).sum())
for title, k in [("all", night > 0)] + [("19 October", night == 54), ("the others", night != 54)] + [("night %d" % n, night == n) for n in sorted(set(night))]:
    s, t = add(G, k), add(Q, k)[clean]; j = np.unravel_index(s.argmax(), s.shape)
    print("%-11s pictures %2d | at the foretold place %.1f, 0.2 east and 0.5 north of it %.1f, best %.1f at %.1f east %.1f north | %d random places without a star: scatter %.2f, highest %.1f" % (title, k.sum(), s[16, 16], s[21, 18], s.max(), GE[j], GN[j], len(t), 1.4826 * np.median(abs(t - np.median(t))), t.max()))
    if title == "all": print("            magnitude (V) of the best light: %.1f" % (22.5 - 2.5 * math.log10(s.max() / math.sqrt((c ** 2 / e ** 2).sum()))))
if len(sys.argv) > 2: csv.writer(open(sys.argv[2], "w"), lineterminator="\n").writerows([["picture", "mjd_middle", "filter", "covers_the_place", "faintest_v_at_5_errors", "light_at_foretold_place_in_errors", "light_0.2_east_0.5_north_in_errors"]] + table)
