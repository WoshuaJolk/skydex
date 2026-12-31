"""Is a "red" photograph of the first Palomar survey in the SuperCOSMOS archive really the red one? Compares the grain of the background in the archive's own scan (pixel server in Edinburgh) with the scans of the red and of
the blue photograph at the Space Telescope Science Institute. Two scans of one photograph have the same grain (correlation about 0.9), two photographs don't (about 0.1).
python3 blue.py 500 1149     tests these fields, 3 x 3 arcmin at the centre (or 1 degree away, if that doesn't settle it)
python3 blue.py              tests all 814 and writes blue.csv. Needs astropy, scipy and the file plates.json of fetch.py"""
import csv, gzip, io, json, os, re, sys, time, urllib.parse, urllib.request, warnings
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter, map_coordinates, maximum_filter
warnings.filterwarnings("ignore"); HERE = os.path.dirname(os.path.abspath(__file__)); SIZE, N = 3., 160                  # arcmin; compared pixels of 1 arcsec


def get(url, data=None):
    for k in range(6):
        try: return urllib.request.urlopen(url, urllib.parse.urlencode(data).encode() if data else None, timeout=120).read()
        except OSError: time.sleep(5 * (k + 1))
    raise OSError(url)


def edinburgh(field, ra, de):
    h = ra / 15; a = abs(de); c = "%02d %02d %05.2f %s%02d %02d %04.1f" % (int(h), int(h * 60 % 60), h * 3600 % 60, "-" if de < 0 else "+", int(a), int(a * 60 % 60), a * 3600 % 60)
    for band in "AP":                                                                                                     # first Palomar survey, north and south of the celestial equator
        t = get("http://www-wfau.roe.ac.uk/sss/cgi-bin/pixel.cgi", dict(coords=c, equinox=2, size=SIZE, waveband=band, gif=0)).decode("latin1"); m, l = re.search(r"plate\s+E\s*(\d+)", t), re.search(r"href=(http://\S+?\.fits\.gz)", t)
        if m and l and int(m.group(1)) == field: b = get(l.group(1)); return fits.open(io.BytesIO(gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b))[0]


def space_telescope(color, ra, de): return fits.open(io.BytesIO(get("https://archive.stsci.edu/cgi-bin/dss_search?" + urllib.parse.urlencode(dict(v="poss1_" + color, r="%.6f" % ra, d="%.6f" % de, e="J2000", h=SIZE, w=SIZE, f="fits", c="none", fov="NONE", v3="")))))[0]


def place(h):
    """the scans of the Space Telescope Science Institute have their own formula for the places (AMDX1 and so on), which astropy knows; Edinburgh's have an ordinary tangent plane"""
    if "AMDX1" in h: return WCS(h)
    w = WCS(naxis=2); w.wcs.ctype = "RA---TAN", "DEC--TAN"; w.wcs.crval, w.wcs.crpix, w.wcs.cd = [h["CRVAL1"], h["CRVAL2"]], [h["CRPIX1"], h["CRPIX2"]], [[h["CD1_1"], h["CD1_2"]], [h["CD2_1"], h["CD2_2"]]]; return w


def grain(hdu, ra, de):
    """background without stars, on a grid of 1 arcsec around the place; and where the stars are"""
    g = (np.arange(N) - N / 2) / 3600; y, x = np.meshgrid(g, g, indexing="ij"); w = place(hdu.header); d = np.squeeze(hdu.data).astype(float); im = map_coordinates(d, w.all_world2pix(ra - x / np.cos(np.radians(de + y)), de + y, 0)[::-1], order=1, mode="nearest")
    im = (im - np.median(im)) / (1.4826 * np.median(abs(im - np.median(im))) + 1e-9); stars = maximum_filter(gaussian_filter(im, 1) > 2.2, 9); im = np.clip(im, -3, 3); return gaussian_filter(im, 1) - gaussian_filter(im, 6), stars


def agreement(a, b):
    """largest correlation of the two grains for shifts up to 5 arcsec"""
    r = -1
    for dy in range(-5, 6):
        for dx in range(-5, 6): z = np.roll(b[0], (dy, dx), (0, 1)); ok = ~(a[1] | np.roll(b[1], (dy, dx), (0, 1))); ok[:8] = ok[-8:] = False; ok[:, :8] = ok[:, -8:] = False; r = max(r, np.corrcoef(a[0][ok], z[ok])[0, 1])
    return r


def test(p):
    """at the centre of the field; if that doesn't settle it (no picture, a nebula, a server that doesn't answer), 1 degree away"""
    r = dict(field=p["number"], plate_id=p["plate"], agrees_with_red="", agrees_with_blue="", photograph="?")
    for x, y in ((0, 0), (0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (-1, -1)):
        de = p["de"] + y if abs(p["de"] + y) < 89 else p["de"] - 1; ra = (p["ra"] + x / np.cos(np.radians(de))) % 360
        try: a = grain(edinburgh(int(p["number"]), ra, de), ra, de)
        except Exception: continue
        v = {}
        for c in ("red", "blue"):
            try: v[c] = agreement(a, grain(space_telescope(c, ra, de), ra, de))
            except Exception: pass                                                                                        # about twenty blue photographs can't be had there
        for c, d in (("red", "blue"), ("blue", "red")):
            if v.get(c, 0) > max(.4, v.get(d, 0) + .2): r["photograph"] = c
        r.update({"agrees_with_" + c: "%.2f" % v[c] for c in v})
        if r["photograph"] != "?": break
    return r


if __name__ == "__main__":
    P, seen = [], set()
    for p in json.load(open(os.path.join(os.environ.get("DATA", os.path.join(HERE, "data")), "plates.json"))):
        if p["survey"] in (5, 9) and p["number"] not in seen: seen.add(p["number"]); P.append(p)
    P = sorted((p for p in P if not sys.argv[1:] or p["number"] in sys.argv[1:]), key=lambda p: int(p["number"])); R = []
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(test, P): R.append(r); sys.argv[1:] and print(r)
    if not sys.argv[1:]:
        with open(os.path.join(os.environ.get("OUT", HERE), "blue.csv"), "w", newline="") as f: w = csv.DictWriter(f, R[0].keys(), lineterminator="\n"); w.writeheader(); w.writerows(R)
        print({k: sum(r["photograph"] == k for r in R) for k in {r["photograph"] for r in R}})
