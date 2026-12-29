"""Do the asteroids stand where the listed time puts them on the short exposures, and to the minute? These are the 613 Palomar Quick V photographs
(20 minutes) and the 96 Quick V photographs from the UK Schmidt (4 minutes).

For every photograph the 8 brightest asteroids down to V = 19.2 (17.5 for the UK Schmidt) are looked up on the image with a filter of the shape of their
trail, up to 9 minutes on either side of the listed time; for the corrected photographs at the corrected time, too. Writes quick_v_asteroids.csv (one row
per asteroid), quick_v_images.csv (one row per photograph) and quick_v_control.txt. About 3,500 small images come from the archive's server the first time."""
import csv, math, os, time, urllib.parse, urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from orbits import NAME, NUM, places
from plates import *

CUT = os.path.join(DATA, "quick_v"); os.makedirs(CUT, exist_ok=True); LOG = ukst_log()
SURVEY = {"Pal-QV": ("quickv", PALOMAR, 19.2), "SERC-QV": ("phase2_gsc1", SIDING_SPRING, 17.5)}      # name on the image server, telescope, faintest asteroid
ASIDE = [(25, 0), (-25, 0), (0, 25), (0, -25), (28, 28), (-28, -28)]  # control: the same filter this many arcsec east and north of the right place


def exposure(r): return 20.0 if r["Survey"] == "Pal-QV" else LOG[r["number"]]["exp"]


def expected(r, j, most=8):
    _, site, vmax = SURVEY[r["Survey"]]; ra, de, v = places(j, site); x, y = ((ra - r["ra"] + 180) % 360 - 180) * math.cos(math.radians(r["dec"])), de - r["dec"]
    i = np.where((abs(x) < 2.9) & (abs(y) < 2.9) & (v > 10) & (v < vmax))[0]; i = i[np.argsort(v[i])][:most]
    if not len(i): return []
    a, d, _ = places(j + 1 / 24, site, i); mx, my = ((a - ra[i] + 180) % 360 - 180) * 3600 * np.cos(np.radians(de[i])), (d - de[i]) * 3600
    return [dict(k=int(k), ra=float(ra[k]), de=float(de[k]), v=float(v[k]), mx=float(p), my=float(q), rate=math.hypot(p, q)) for k, p, q in zip(i, mx, my)]


def image(r, e, when):
    """header and pixels, 3 arcmin around the predicted place, or None if the server has no image of this very photograph there"""
    f = os.path.join(CUT, f"{r['plateID']}_{when}_{NUM[e['k']]}.fits")
    if not os.path.exists(f):
        q = urllib.parse.urlencode(dict(v=SURVEY[r["Survey"]][0], r=f"{e['ra']:.6f}", d=f"{e['de']:.6f}", e="J2000", h=3, w=3, f="fits")); b = b""
        for k in range(4):
            try:
                with urllib.request.urlopen("https://archive.stsci.edu/cgi-bin/dss_search?" + q, timeout=90) as h: b = h.read()
                if b.startswith(b"SIMPLE") or b"Calibration and image data no" in b: break
            except OSError: pass
            time.sleep(2 * (k + 1))
        if not b: raise SystemExit("no answer from the image server")      # an error page after four tries means a damaged place in the archive's own data
        open(f, "wb").write(b if b.startswith(b"SIMPLE") else b""); time.sleep(0.2)
    b = open(f, "rb").read(); h = {}; i = 0
    if not b: return None
    while b[i:i + 4] != b"END ":
        c = b[i:i + 80].decode("ascii", "replace"); i += 80
        if c[8:10] == "= ": h[c[:8].strip()] = c[10:].split(" /")[0].strip().strip("'").strip()
    if h.get("PLATEID") != r["plateID"]: return None
    o = (i + 2879) // 2880 * 2880; nx, ny = int(h["NAXIS1"]), int(h["NAXIS2"])
    return h, np.frombuffer(b[o:o + nx * ny * 2], ">i2").reshape(ny, nx).astype("f8")


def trail(e, im, exp, aside=(0, 0)):
    """slide a trail of the exposure's length along the track: (signal in units of the sky's grain, minutes from the predicted time, arcsec across), or None at the image's edge"""
    h, A = im; F = lambda k: float(h[k]); a0, d0, a, d = map(math.radians, (F("CRVAL1"), F("CRVAL2"), e["ra"], e["de"])); c = math.sin(d0) * math.sin(d) + math.cos(d0) * math.cos(d) * math.cos(a - a0)
    X, Y = math.degrees(math.cos(d) * math.sin(a - a0) / c) * 3600 + aside[0], math.degrees((math.cos(d0) * math.sin(d) - math.sin(d0) * math.cos(d) * math.cos(a - a0)) / c) * 3600 + aside[1]
    ny, nx = A.shape; yy, xx = np.mgrid[1:ny + 1, 1:nx + 1]; dx, dy = xx - F("CRPIX1"), yy - F("CRPIX2"); E, N = (F("CD1_1") * dx + F("CD1_2") * dy) * 3600 - X, (F("CD2_1") * dx + F("CD2_2") * dy) * 3600 - Y
    ux, uy, rate = e["mx"] / e["rate"], e["my"] / e["rate"], e["rate"] / 60; al, ac = E * ux + N * uy, E * uy - N * ux; half = exp / 2 * rate; near = (abs(ac) < 10) & (abs(al) < half + 9 * rate + 12)
    if not (np.hypot(E, N).min() < 1.5 and E.max() > 20 and E.min() < -20 and N.max() > 20 and N.min() < -20): return None
    sky = np.median(A); s = 1.4826 * np.median(abs(A - sky)) or 1.0; al, ac, B = al[near], ac[near], np.clip(A[near] - sky, -4 * s, 8 * s) / s

    def signal(t, q):
        z = np.exp(-(ac - q) ** 2 / 4.5) / (1 + np.exp(-(half - abs(al - t * rate)) / 0.8)); z = z - z.mean(); return float((B * z).sum() / math.sqrt((z * z).sum()))
    g, t, q = max((signal(t, q), t, q) for t in np.arange(-9, 9.1, 1.0) for q in (-1.2, -.4, .4, 1.2))
    return max((signal(p, w), p, w) for p in np.arange(t - 1, t + 1.01, 0.1) for w in np.arange(q - .4, q + .41, .2))


def photograph(job):
    r, when, j = job; out = []; control = [0, 0]
    for e in expected(r, j):
        im = image(r, e, when); m = trail(e, im, exposure(r)) if im else None
        if not m: continue
        for a in ASIDE:
            c = trail(e, im, exposure(r), a)
            if c: control[0] += c[0] > 6 and abs(c[1]) <= 8; control[1] += 1
        out.append(dict(survey=r["Survey"], plate_label=r["plateLabel"], when=when, UT=cal(j), asteroid=NUM[e["k"]], name=NAME[e["k"]], V=f"{e['v']:.1f}", arcsec_per_hour=f"{e['rate']:.0f}", signal=f"{m[0]:.1f}", minutes=f"{m[1]:+.1f}", across_arcsec=f"{m[2]:+.1f}", found=int(m[0] > 6 and abs(m[1]) <= 8)))
    return out, control


if __name__ == "__main__":
    fix = {(c["survey"], c["plate_label"]): c for c in csv.DictReader(open(os.path.join(HERE, "corrections.csv"), newline=""))}; jobs = []
    for r in sorted((r for r in stsci() if r["Survey"] in SURVEY), key=lambda r: (r["Survey"], r["number"])):
        c = fix.get((r["Survey"], r["plateLabel"])); right = c and c["corrected_UT_middle"]
        if parse(r["listed"]): jobs.append((r, "listed", parse(r["listed"])))
        if right and "T" in right: jobs.append((r, "corrected", parse(right)))
    with ThreadPoolExecutor(3) as pool: res = list(pool.map(photograph, jobs))
    rows = [x for o, _ in res for x in o]; control = np.sum([c for _, c in res], 0); table = []
    for (r, when, j), (o, _) in zip(jobs, res):
        f = [float(x["minutes"]) for x in o if x["found"]]
        table.append(dict(survey=r["Survey"], plate_label=r["plateLabel"], when=when, UT=cal(j), asteroids=len(o), found=len(f), minutes=f"{np.median(f):+.1f}" if f else "", brightest_missing=min((x["V"] for x in o if not x["found"]), default="")))
    for name, t in (("quick_v_asteroids.csv", rows), ("quick_v_images.csv", table)):
        with open(os.path.join(HERE, name), "w", newline="") as h: w = csv.DictWriter(h, t[0].keys()); w.writeheader(); w.writerows(t)
    open(os.path.join(HERE, "quick_v_control.txt"), "w").write(f"{control[0]} trails found at {control[1]} places beside the right one\n")
    print(len(rows), "asteroids;", Counter((t["survey"], t["when"], "none expected" if not t["asteroids"] else "found" if t["found"] else "missing") for t in table), "| control", control)
