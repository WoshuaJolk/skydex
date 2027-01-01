# Measures the star of August 1934 on Harvard plates b58964 and b58973, from the public DASCH DR7 images. About 120 small downloads, one to three minutes.
#   python3 measure.py
# 1. Brightness: darkness summed within 20 arcsec of each image's centre, sky removed, compared with single Tycho-2 stars of blue magnitude 8.9 to 12.3
#    (stars.csv, B = BT - 0.24 (BT - VT)) through the best line that never rises. Leaving each star out in turn shows the error.
# 2. Place: the centre of the darkest half of the image, against the catalogue place, for the star and for its neighbour HD 111980.
# 3. Ghosts: the darkness at the same offset from other bright stars, as a share of each star's own darkness.
# Needs numpy, scipy and astropy. Set CACHE to a folder to keep the images.
import base64, csv, gzip, io, json, os, subprocess, sys, warnings
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter, label
warnings.filterwarnings("ignore")
RA, DEC = 193.263351, -18.464523            # Gaia DR3 3510296356072166528; its own motion since 1934 is under 0.1 arcsec
API = "https://api.starglass.cfa.harvard.edu/public/dasch/dr7/cutout"
HERE = os.path.dirname(os.path.abspath(__file__)); CACHE = os.environ.get("CACHE")
cosd = lambda d: np.cos(np.radians(d))

def image(plate, ra, dec, solution=0):
    f = CACHE and os.path.join(CACHE, "%s_%d_%.4f_%.4f.fits" % (plate, solution, ra, dec)); raw = b""
    if f and os.path.exists(f): raw = open(f, "rb").read()
    body = json.dumps(dict(plate_id=plate, solution_number=solution, center_ra_deg=ra, center_dec_deg=dec))
    for _ in range(0 if raw else 4):
        try: raw = base64.b64decode(json.loads(subprocess.run(["curl", "-s", "-m", "60", "-X", "POST", API, "-H", "content-type: application/json", "-d", body], capture_output=True, text=True).stdout)); break
        except Exception: pass
    if not raw: return None
    if f: open(f, "wb").write(raw)
    if raw[:2] == b"\x1f\x8b": raw = gzip.decompress(raw)
    h = fits.open(io.BytesIO(raw)); h = h[0] if h[0].data is not None else h[1]; p = h.data.astype(float); p = np.nan_to_num(p - np.nanmedian(p))
    return (-p if np.percentile(p, 99.7) < -np.percentile(p, 0.3) else p), WCS(h.header).celestial      # stars always positive

def star(im, ra, dec, box=14):              # box: how far to look for the image, in pixels of 1.44 arcsec
    p, w = im; x, y = map(float, w.world_to_pixel_values(ra, dec)); i, j = int(round(y)), int(round(x))
    if min(i, j) < 62 or max(i, j) > p.shape[0] - 63: return None
    q = p[i - 60:i + 61, j - 60:j + 61]; f = gaussian_filter(q, 1.5); b = f[60 - box:61 + box, 60 - box:61 + box]
    a = np.unravel_index(b.argmax(), b.shape); a = (a[0] + 60 - box, a[1] + 60 - box); L = label(f > 0.5 * f[a])[0]; M = L == L[a]
    yy, xx = np.mgrid[:121, :121]; ci, cj = (yy * M).sum() / M.sum(), (xx * M).sum() / M.sum(); R = np.hypot(yy - ci, xx - cj)
    s = q - np.median(q[(R > 42) & (R < 55)]); u, v = w.pixel_to_world_values(j - 60 + cj, i - 60 + ci)
    return dict(dark=float(s[R < 14].sum()), peak=float(f[a]), dx=(float(u) - ra) * cosd(dec) * 3600, dy=(float(v) - dec) * 3600)

def falling(d):                             # best line that never rises, through the darkness of stars sorted bright to faint
    B = []
    for v in d:
        B.append([v, 1])
        while len(B) > 1 and B[-2][0] < B[-1][0]: (v1, n1), (v2, n2) = B.pop(), B.pop(); B.append([(v1 * n1 + v2 * n2) / (n1 + n2), n1 + n2])
    return np.concatenate([[v] * n for v, n in B])
def mag(b, d, v): f = falling(d); u = np.unique(f)[::-1]; return float(np.interp(-v, -u, [b[f == x].mean() for x in u]))

if __name__ == "__main__":
    S = [dict(name=r["name"], ra=float(r["ra_1934"]), dec=float(r["dec_1934"]), B=float(r["b_mag"]), r=float(r["arcmin"])) for r in csv.DictReader(open(os.path.join(HERE, "stars.csv")))]
    for plate in sys.argv[1:] or ["b58964", "b58973"]:
        def one(s):
            im = image(plate, s["ra"], s["dec"]); m = im and star(im, s["ra"], s["dec"])
            return m and dict(s, **m, ghost=star(im, s["ra"] - 151.9 / 3600 / cosd(s["dec"]), s["dec"] + 153.4 / 3600, 10))
        t = star(image(plate, RA, DEC), RA, DEC)
        with ThreadPoolExecutor(6) as pool: M = [m for m in pool.map(one, S) if m and m["peak"] > 0.2 * t["peak"] and np.hypot(m["dx"], m["dy"]) < 40]
        C = sorted((m for m in M if m["r"] < 50), key=lambda m: m["B"]); b = np.array([m["B"] for m in C]); d = np.array([m["dark"] for m in C])
        e = np.array([mag(np.delete(b, i), np.delete(d, i), d[i]) - b[i] for i in range(len(b))])[(b > 9) & (b < 11.3)]
        n = next(m for m in M if m["name"] == "6114-1018-1")
        print("%s  blue magnitude %.1f, from %d stars; error of the %d stars of 9 to 11.3: two in three within %.1f" % (plate, mag(b, d, t["dark"]), len(b), len(e), np.percentile(abs(e), 68)))
        print("  place, east and north of the catalogue: star %.1f %.1f, HD 111980 %.1f %.1f, difference %.1f %.1f arcsec" % (t["dx"], t["dy"], n["dx"], n["dy"], t["dx"] - n["dx"], t["dy"] - n["dy"]))
        g = sorted(((m["ghost"]["peak"] / m["peak"], m["name"], m["B"]) for m in M if m["B"] < 10.6 and m["ghost"] and m is not n), reverse=True)
        print("  same offset beside %d other stars brighter than 10.6, share of the star's darkness: " % len(g) + ", ".join("%.2f (%s, %.1f)" % x for x in g[:4]), "| beside HD 111980: %.2f" % (n["ghost"]["peak"] / n["peak"]))
