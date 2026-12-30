"""Measures one star in the public ATLAS images (NASA Planetary Data System, Small Bodies Node). Needs numpy, scipy, astropy.
Usage: python3 atlas_photometry.py TOI-3908 OUT.csv
Each image is read as a 0.16-degree cutout, measured in memory and not kept. The light within 4 pixels of the star is divided by that of
field stars in the same cutout. The image headers hold the lens distortion twice (TPV and SIP); one of the two has to be left out."""
import concurrent.futures as cf, csv, io, json, math, os, sys, threading, time, urllib.parse, urllib.request, warnings
import numpy as np
from astropy import log
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import maximum_filter
warnings.simplefilter("ignore"); log.setLevel("ERROR")
HEAD = {"User-Agent": "archive-client/1.0"}
R, GAIN, FLOOR = 4.0, 1.9, .006      # aperture radius (pixels), electrons per count, least error of a field star


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=HEAD), timeout=240).read()


def bjd(mjd, ra, dec):
    """UTC MJD to barycentric time (BTJD = BJD - 2457000), good to a few seconds."""
    d = mjd - 51544.5; g = math.radians(357.529) + math.radians(.98560028) * d; q = math.radians(280.459) + math.radians(.98564736) * d
    s = q + math.radians(1.915) * np.sin(g) + math.radians(.02) * np.sin(2 * g); r = 1.00014 - .01671 * np.cos(g); e = math.radians(23.439); a, b = math.radians(ra), math.radians(dec)
    way = -r * (np.cos(s) * math.cos(b) * math.cos(a) + math.cos(e) * np.sin(s) * math.cos(b) * math.sin(a) + math.sin(e) * np.sin(s) * math.sin(b))
    return mjd + 2400000.5 - 2457000 + (69.2 + 499.0 * way) / 86400


def image(row):
    h = fits.open(io.BytesIO(get(row["cutout_url"]))); w = WCS(h[0].header, naxis=2); w.sip = None
    return h[0].data.astype(float), h[0].header, w


def measure(im, x, y):
    a, b = int(round(x)), int(round(y))
    if not (16 <= a < im.shape[1] - 16 and 16 <= b < im.shape[0] - 16):
        return [np.nan] * 3
    s = im[b - 15:b + 16, a - 15:a + 16]; Y, X = np.mgrid[-15:16, -15:16]; d = np.hypot(X - (x - a), Y - (y - b)); ring = s[(d > 9) & (d < 15)]
    m = np.median(ring); ring = ring[abs(ring - m) < 4 * 1.4826 * np.median(abs(ring - m)) + 1]; sky = 2.5 * np.median(ring) - 1.5 * ring.mean(); cx, cy = x - a, y - b
    for _ in range(6):
        w = np.clip(s - sky, 0, None) * np.exp(-((X - cx) ** 2 + (Y - cy) ** 2) / 8); t = w.sum()
        if t <= 0:
            return [np.nan] * 3
        cx, cy = (w * X).sum() / t, (w * Y).sum() / t
    if math.hypot(cx - (x - a), cy - (y - b)) > 2.5:
        return [np.nan] * 3
    d = np.hypot(X - cx, Y - cy)
    return [((s - sky) * np.clip(R + .5 - d, 0, 1)).sum(), s[d < 3].max(), 1.4826 * np.median(abs(ring - np.median(ring)))]


def main(name, out):
    here = os.path.dirname(os.path.abspath(__file__)); star = [r for r in csv.DictReader(open(os.path.join(here, "stars.csv"))) if r["star"] == name][0]
    ra, dec, c = float(star["ra"]), float(star["dec"]), math.cos(math.radians(float(star["dec"])))
    src = [r["source"] for r in json.loads(get("https://catch-api.astro.umd.edu/status/sources")) if r["source"].startswith("atlas_")]
    rows = [r for r in json.loads(get("https://catch-api.astro.umd.edu/fixed?" + urllib.parse.urlencode({"ra": ra, "dec": dec, "radius": .15, "sources": src}, doseq=True)))["data"] if r["filter"] in "oc"]
    found = []
    for r in sorted((r for r in rows if r["filter"] == "o"), key=lambda r: -r["maglimit"])[:3]:       # field stars seen in all three deepest images
        im, h, w = image(r); m = np.median(im); n = 1.4826 * np.median(abs(im - m)); y, x = np.where((im == maximum_filter(im, 7)) & (im > m + 25 * n) & (im < .8 * h["SATURATE"])); found.append(np.column_stack(w.all_pix2world(x, y, 0)))
    far = lambda p, q: np.hypot((p[0] - q[:, 0]) * c, p[1] - q[:, 1]) * 3600
    field = np.array([p for p in found[0] if all(far(p, q).min() < 2.5 for q in found[1:]) and far((ra, dec), p[None])[0] > 20]); field = np.array([p for p in field if np.sort(far(p, field))[1] > 16])
    lock, turn = threading.Lock(), [0.]

    def one(r):
        for k in range(3):
            with lock:
                wait = turn[0] - time.time(); turn[0] = max(turn[0], time.time()) + .2
            time.sleep(max(wait, 0))
            try:
                im, h, w = image(r); x, y = w.all_world2pix(np.r_[ra, field[:, 0]], np.r_[dec, field[:, 1]], 0)
                return r, h["SATURATE"], h["EXPTIME"], np.array([measure(im, a, b) for a, b in zip(x, y)])
            except Exception as ex:
                print(repr(ex)[:150], flush=True)
                time.sleep(3 * (k + 1))
    with cf.ThreadPoolExecutor(2) as pool:
        got = [g for g in pool.map(one, rows) if g]
    table = []
    for band in "oc":
        g = [q for q in got if q[0]["filter"] == band]; F = np.array([q[3] for q in g]); sat = np.array([q[1] for q in g], float)
        ok = F[:, :, 1] / sat[:, None] < 1.2; light = np.where(ok & (F[:, :, 0] > 0), F[:, :, 0], np.nan); f, C = light[:, 0], light[:, 1:]
        use = np.isfinite(C).mean(0) > .7; C, noise = C[:, use], F[:, 1:, 2][:, use] * math.sqrt(math.pi) * R * 1.05; l = np.log(C); err = np.sqrt((C / GAIN + noise ** 2) / C ** 2 + FLOOR ** 2)
        base = np.nanmedian(l - np.nanmedian(l, 1)[:, None], 0)
        for k in range(12):
            w = np.where(np.isfinite(l), 1 / err ** 2, 0); zero = np.nansum((l - base) * w, 1) / w.sum(1); d = l - base - zero[:, None]; base = base + np.nanmedian(d, 0); d = l - base - zero[:, None]
            if k in (5, 8):
                l = np.where(abs(d) > 4.5 * err, np.nan, l)
        e = np.where(np.isfinite(l), 1 / err ** 2, 0).sum(1) ** -.5; v = np.exp(np.log(f) - zero)
        for q, a, b, p in zip(g, v, e, F[:, 0, 1] / sat):
            if np.isfinite(a) and b < .02:
                mid = q[0]["mjd_start"] + q[2] / 2 / 86400
                table.append([f"{bjd(mid, ra, dec):.5f}", band, q[0]["product_id"].split(":")[-1], f"{a:.5g}", f"{b:.4f}", f"{p:.2f}"])
    table.sort(key=lambda r: float(r[0]))
    with open(out, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["btjd", "filter", "image", "light", "error_of_field_stars", "peak_over_saturation"]); w.writerows(table)


if __name__ == "__main__":
    main(*sys.argv[1:3])
