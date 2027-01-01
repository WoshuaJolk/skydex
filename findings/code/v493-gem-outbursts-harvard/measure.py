# Measures V493 Gem on the Harvard plates in plates.csv, from the plate images of the public DASCH DR7 service, and checks the table.
#   python3 measure.py                 every row of plates.csv
#   python3 measure.py mc35914 i14418  any other plates, such as those in search.csv
# Each image is shifted to fit the catalogue stars. The darkness of the star is then compared with isolated APASS DR9 stars
# around it (stars.csv: blue magnitudes, VizieR II/336). Darkness is in units of the image noise, after slight smoothing.
# A star counts as seen when its darkness is 5 or more and its darkest point lies within about 5 arcsec of its catalogue place.
# Moving the image by a fraction of a pixel changes magnitudes by up to about 0.2, so the image centre is fixed.
# It counts as bright at magnitude 14.3 or brighter. Needs numpy, scipy and astropy.
import base64, csv, gzip, io, json, os, subprocess, sys, warnings
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter, map_coordinates
from scipy.signal import fftconvolve
warnings.filterwarnings("ignore")
RA, DEC = 108.363596, 20.931275
API = "https://api.starglass.cfa.harvard.edu/public/dasch/dr7/cutout"
HERE = os.path.dirname(os.path.abspath(__file__))
STEP, HALF = 1.5, 540.0                     # arcsec per pixel, half width
COS = np.cos(np.radians(DEC))
stars = [(-(float(r["ra"]) - RA) * COS * 3600, (float(r["dec"]) - DEC) * 3600, float(r["b_mag"])) for r in csv.DictReader(open(os.path.join(HERE, "stars.csv")))]
near = [s for s in stars if max(abs(s[0]), abs(s[1])) < HALF - 50]
alone = sorted((s for s in near if np.hypot(s[0], s[1]) > 60 and not any(o is not s and np.hypot(o[0] - s[0], o[1] - s[1]) < 35 and o[2] < s[2] + 2 for o in stars)), key=lambda s: s[2])
axis = np.arange(-HALF, HALF + 1, STEP)
gx, gy = np.meshgrid(axis, axis)

def image(plate):
    body = json.dumps(dict(plate_id=plate, solution_number=0, center_ra_deg=108.36367, center_dec_deg=20.93147))
    for _ in range(4):
        r = subprocess.run(["curl", "-s", "-m", "90", "-X", "POST", API, "-H", "content-type: application/json", "-d", body], capture_output=True, text=True).stdout
        try: raw = base64.b64decode(json.loads(r)); break
        except Exception: raw = b""
    if raw[:2] == b"\x1f\x8b": raw = gzip.decompress(raw)
    h = fits.open(io.BytesIO(raw)); h = h[0] if h[0].data is not None else h[1]
    x, y = WCS(h.header).celestial.world_to_pixel_values(RA - gx / 3600 / COS, DEC + gy / 3600)
    p = map_coordinates(h.data.astype(float), [y, x], order=1, cval=np.nan)
    p = np.nan_to_num(p - np.nanmedian(p))
    return -p if np.percentile(p, 99.7) < -np.percentile(p, 0.3) else p      # stars always positive

def falling(d):                             # best line that never rises, through the darkness of stars sorted bright to faint
    blocks = []
    for v in d:
        blocks.append([v, 1])
        while len(blocks) > 1 and blocks[-2][0] < blocks[-1][0]:
            (v1, n1), (v2, n2) = blocks.pop(), blocks.pop(); blocks.append([(v1 * n1 + v2 * n2) / (n1 + n2), n1 + n2])
    return np.concatenate([[v] * n for v, n in blocks])

def magnitude(b, d, v):                     # b, d: magnitudes and darkness of the comparison stars; v: darkness to convert
    f = falling(d); u = np.unique(f)[::-1]; m = np.array([b[f == x].mean() for x in u])
    if v >= u[0]: return float(m[0]), "bright end"       # at least this bright
    if v <= u[-1]: return float(m[-1]), "faint end"
    return float(np.interp(-v, -u, m)), ""

def measure(plate, x=0.0, y=0.0):           # x, y: arcsec west and north of the star
    f = gaussian_filter(image(plate), 2.5); f -= np.median(f); f /= 1.4826 * np.median(abs(f))
    model = np.zeros_like(f)
    for sx, sy, b in near:
        if b < 15: model[int(round((sy + HALF) / STEP)), int(round((sx + HALF) / STEP))] += 10 ** (-0.2 * (b - 13))
    c = fftconvolve(np.clip(f, -3, 40), gaussian_filter(model, 4)[::-1, ::-1], mode="same")
    o, r = len(axis) // 2, int(60 / STEP); w = c[o - r:o + r + 1, o - r:o + r + 1]
    i, j = np.unravel_index(w.argmax(), w.shape); dy, dx = (i - r) * STEP, (j - r) * STEP
    def dark(x, y, k=4):
        i, j = int(round((y + dy + HALF) / STEP)), int(round((x + dx + HALF) / STEP)); q = f[i - k:i + k + 1, j - k:j + k + 1]
        a, b = np.unravel_index(q.argmax(), q.shape); return float(q.max()), bool(0 < a < 2 * k and 0 < b < 2 * k)
    b = np.array([s[2] for s in alone]); d = np.array([dark(s[0], s[1])[0] for s in alone]); ok = d > 5
    if ok.sum() < 5: return None
    depth = 0.0                             # as faint as 4 of every 5 comparison stars are still seen
    for i in range(len(b)):
        if ok[max(0, i - 2):i + 3].mean() >= 0.8: depth = b[i]
        elif i > 4: break
    b, d = b[ok], d[ok]; v, centred = dark(x, y); m, end = magnitude(b, d, v)
    scatter = np.median([abs(magnitude(np.delete(b, i), np.delete(d, i), d[i])[0] - b[i]) for i in range(len(b))])
    return dict(seen=v >= 5 and centred and end != "faint end", mag=m, end=end, darkness=v, depth=round(float(depth), 1), stars=len(b), scatter=scatter)

def line(m): return "%s, magnitude %.2f %s, darkness %.1f, %d stars, typical error %.2f, depth %.1f" % ("seen" if m["seen"] else "not seen", m["mag"], m["end"], m["darkness"], m["stars"], m["scatter"], m["depth"])

if __name__ == "__main__":
    if sys.argv[1:]:
        for k in sys.argv[1:]: m = measure(k); print(k, line(m) if m else "too few comparison stars")
        sys.exit()
    rows = list(csv.DictReader(open(os.path.join(HERE, "plates.csv"))))
    with ThreadPoolExecutor(3) as pool: res = list(pool.map(lambda r: measure(r["plate"]), rows))
    bad = 0
    for r, m in zip(rows, res):
        if m is None: ok = not (r["magnitude"] or r["fainter_than"])
        elif r["magnitude"]: ok = m["seen"] and abs(m["mag"] - float(r["magnitude"])) < 0.06 and (m["mag"] <= 14.3) == r["state"].startswith("bright") and ("at least" in r["state"]) == (m["end"] == "bright end")
        else: ok = bool(r["fainter_than"]) and not m["seen"] and abs(m["depth"] - float(r["fainter_than"])) < 0.06
        bad += not ok; print(r["date_ut"], r["plate"], r["state"], r["magnitude"] or r["fainter_than"] and ">" + r["fainter_than"], "|", line(m) if m else "too few comparison stars", "| ok" if ok else "| DIFFERS")
    print("rows that differ:", bad); sys.exit(bad > 0)
