#!/usr/bin/env python3
"""Reproduce three numbers for the eclipsing binary Gaia DR4 4637526573201659264 from public data.

  1. loss of far-ultraviolet light, 28-29 Nov to 30-31 Dec 2017   (AstroSat UVIT DR1, VizieR J/ApJS/275/34)
  2. depth of the eclipse in the g band                           (ASAS-SN Sky Patrol V3)
  3. orbital period, without using the UVIT dates                 (measurements.csv, doi:10.5281/zenodo.25674967)

These are short, simple methods. The full fit in the note gives 4.7 +/- 0.5 percent in g and 1112.9 +/- 1.1 d.

Usage: python3 reproduce.py [folder]     The folder (default: skydex_data) keeps the downloads for the next run.
Needs Python 3.9 or later and numpy. No account or key. Takes less than a minute. Licence: MIT.
The Gaia rows of measurements.csv are ESA/Gaia/DPAC data under CC BY-NC 3.0 IGO. They are downloaded, not included here.
"""
import csv
import pathlib
import sys
import urllib.parse
import urllib.request

import numpy as np

STAR = "4637526573201659264"
RA, DEC = 31.33791, -74.54888            # J2000, degrees
PERIOD, MID_ECLIPSE = 1112.9, 2461474.4  # days and BJD, both from the note; used only to fold the g-band data
FOLDER = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "skydex_data")

VIZIER = ["https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?", "https://vizier.cds.unistra.fr/viz-bin/asu-tsv?"]
UVIT_QUERY = urllib.parse.urlencode({
    "-source": "J/ApJS/275/34/uvit_dr1", "-c": f"{RA} {DEC}", "-c.rm": "30", "Filter": "CaF2",  # CaF2 is F148W
    "-out": "PIDTID,RAJ2000,DEJ2000,APERmag12,e_APERmag12,SNR,ExpMap", "-out.max": "99999"})
ASASSN = f"https://asassn-v3.ifa.hawaii.edu/v3/stars/Gaia%20DR4%20{STAR}/lc?format=csv"
ZENODO = "https://zenodo.org/records/25674967/files/measurements.csv?download=1"


def fetch(name, urls, must_contain):
    """Download once, check that the answer is the expected table, and keep it."""
    path = FOLDER / name
    if not path.exists():
        for url in urls:
            try:
                request = urllib.request.Request(url, headers={"User-Agent": "reproduce.py"})
                text = urllib.request.urlopen(request, timeout=50).read().decode("utf-8", "replace")
            except OSError as problem:
                print(f"  {url.split('/')[2]}: {problem}")
                continue
            if must_contain in text:
                FOLDER.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
                break
        else:
            sys.exit(f"could not download {name}")
    return [line for line in path.read_text(encoding="utf-8").splitlines() if line and not line.startswith("#")]


def uv_loss():
    """Match the F148W sources of the two visits and compare the star with all others brighter than 20 mag in November."""
    visits = {"G08_006T03": [], "A04_066T01": []}
    for line in fetch("uvit.tsv", [v + UVIT_QUERY for v in VIZIER], "G08_006T03"):
        cell = [c.strip() for c in line.split("\t")]
        if cell[0] in visits and all(cell[1:7]) and float(cell[5]) >= 8 and float(cell[6]) > 0.8:  # not at the edge
            visits[cell[0]].append([float(c) for c in cell[1:5]])
    nov, dec = (np.array(visits[v]) for v in ("G08_006T03", "A04_066T01"))

    def offsets(shift):  # position differences in arcsec: every November source against every December source
        x = (dec[None, :, 0] - nov[:, None, 0]) * np.cos(np.radians(DEC)) * 3600 - shift[0]
        y = (dec[None, :, 1] - nov[:, None, 1]) * 3600 - shift[1]
        return x, y, np.hypot(x, y)

    x, y, r = offsets((0, 0))
    first = r.argmin(1), np.arange(len(nov))
    good = r[first[1], first[0]] < 3
    shift = np.median(x[first[1], first[0]][good]), np.median(y[first[1], first[0]][good])
    _, _, r = offsets(shift)
    pairs = [(i, j) for i, j in enumerate(r.argmin(1)) if r[i, j] < 1.2 and r[:, j].argmin() == i]
    a, b = nov[[i for i, _ in pairs]], dec[[j for _, j in pairs]]
    bright = np.round(a[:, 2], 2) < 20                         # rounded to 0.01 mag, as in the note
    a, b = a[bright], b[bright]
    star = np.hypot((a[:, 0] - RA) * np.cos(np.radians(DEC)), a[:, 1] - DEC).argmin()
    change = b[:, 2] - a[:, 2]
    change -= np.median(np.delete(change, star))
    percent = 100 * (10 ** (-0.4 * change) - 1)
    noise = np.hypot(a[:, 3], b[:, 3])                         # catalogue errors of the two magnitudes
    scatter = 1.4826 * np.median(np.abs(np.delete(change, star)))
    extra = max(scatter ** 2 - np.median(noise ** 2), 0)       # part of the scatter that these errors do not explain
    error = 0.921 * (100 + percent) * np.sqrt(noise ** 2 + extra)
    others = np.delete(percent, star)
    print(f"1. Far-UV (F148W) loss: {-percent[star]:.1f} +/- {error[star]:.1f} percent "
          f"({a[star, 2]:.3f} to {b[star, 2]:.3f} mag)")
    print(f"   {len(others)} other sources brighter than 20 mag; largest change {np.abs(others).max():.1f} percent")
    with open(FOLDER / "uvit_changes.csv", "w", encoding="utf-8") as out:   # the points plotted on the entry page
        out.write("ra_deg,dec_deg,mag_nov_2017,change_percent,error_percent,target\n")
        for k in np.argsort(a[:, 2]):
            out.write(f"{a[k, 0]:.5f},{a[k, 1]:.5f},{a[k, 2]:.3f},{percent[k]:.2f},{error[k]:.2f},{int(k == star)}\n")


def g_depth():
    """Fold ASAS-SN g on the period: mean level near mid-eclipse against the level away from both minima."""
    rows = list(csv.DictReader(fetch("asassn.csv", [ASASSN], "bjd,mag")))
    rows = [x for x in rows if x["band"] == "g" and x["detected"] == "1" and x["quality"] == "0"
            and x["mag"] and float(x["mag_err"]) < 0.1]
    t, m = (np.array([float(x[k]) for x in rows]) for k in ("bjd", "mag"))
    camera = np.array([x["camera"] for x in rows])
    for c in set(camera):
        m[camera == c] -= np.median(m[camera == c])
    keep = np.abs(m) < 0.3
    t, m = t[keep], m[keep]
    block = np.floor(t / 4)                                    # averages over 4 days
    blocks = np.unique(block)
    time = np.array([t[block == k].mean() for k in blocks])
    flux = np.array([100 * (10 ** (-0.4 * np.median(m[block == k])) - 1) for k in blocks])
    phase = (time - MID_ECLIPSE + PERIOD / 2) % PERIOD - PERIOD / 2   # days from mid-eclipse
    hidden, normal = np.abs(phase) < 24, (np.abs(phase) > 40) & (np.abs(phase) < 350)
    depth = flux[normal].mean() - flux[hidden].mean()
    error = np.hypot(flux[hidden].std() / hidden.sum() ** 0.5, flux[normal].std() / normal.sum() ** 0.5)
    print(f"2. Eclipse depth in g: {depth:.1f} +/- {error:.1f} percent ({len(t)} measurements, {hidden.sum()} averages in eclipse)")


def period():
    """Search for two dips per orbit, 54 and 80 days wide, each with a free date and a free depth in every band."""
    rows = list(csv.DictReader(fetch("measurements.csv", [ZENODO], "bjd,date_ut")))
    rows = [x for x in rows if x["quantity"] == "brightness change" and x["used_in_fit"] == "yes"]
    bands = []
    for name in sorted({(x["source"], x["band"]) for x in rows}):
        table = np.array([[float(x[k]) for k in ("bjd", "value", "error")] for x in rows if (x["source"], x["band"]) == name])
        bands.append((table[:, 0], table[:, 1], 1 / (table[:, 2] ** 2 + 1)))  # 1 percent added to every error
    best = (0, 0)
    for p in np.arange(700, 1500, 1.0):
        n = int(p // 6)                                        # phase bins of about 6 days
        near, wide = round(27 / p * n), round(40 / p * n)      # half widths of the two dips, in bins
        away = np.abs((np.arange(n)[None, :] - np.arange(n)[:, None] + n // 2) % n - n // 2)
        total = np.where(away > near + wide, 0.0, -np.inf)     # the two dips must not overlap
        for t, y, w in bands:
            k = ((t / p) % 1 * n).astype(int)
            sw, sy = np.bincount(k, w, n), np.bincount(k, w * y, n)

            def dip(half):
                shifts = range(-half, half + 1)
                return sum(np.roll(sw, s) for s in shifts), sum(np.roll(sy, s) for s in shifts)

            (w1, y1), (w2, y2) = dip(near), dip(wide)
            w0, y0 = sw.sum() - w1[:, None] - w2[None, :], sy.sum() - y1[:, None] - y2[None, :]
            with np.errstate(divide="ignore", invalid="ignore"):
                gain = np.nan_to_num(y1 ** 2 / w1)[:, None] + np.nan_to_num(y2 ** 2 / w2)[None, :] + y0 ** 2 / w0
            total += gain - sy.sum() ** 2 / sw.sum()
        best = max(best, (total.max(), p))
    print(f"3. Best period: {best[1]:.0f} d (searched 700 to 1500 d, ASAS-SN and Gaia photometry, UVIT dates not used)")


if __name__ == "__main__":
    uv_loss()
    g_depth()
    period()
