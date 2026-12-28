#!/usr/bin/env python3
"""Download the clean one-time detections used by audit.py from Fink's public Rubin API.

    python3 harvest.py VISIT "YYYY-MM-DD HH:MM" > out.csv      (time in UTC)

The four attached visits:
    2026070800171 "2026-07-09 05:34"    r
    2026071200736 "2026-07-13 06:53"    r
    2026071300475 "2026-07-14 05:39"    r
    2026071300527 "2026-07-14 06:17"    i
Times in the output are TAI (UTC + 37 s). Detections are kept if they have
reliability > 0.95, positive flux, no dipole flag and template flux under 1000 nJy.

Queries a 1.8 x 1.8 deg box around RA 286.87, Dec -23.45; alerts fill only part of it. The API returns at most 100
objects per call, so a full tile is split into four. Standard library only.
"""
import csv, datetime as dt, json, math, sys, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor

API = "https://api.lsst.fink-portal.org/api/v1/conesearch"
COLS = ",".join("r:" + c for c in (
    "diaSourceId visit detector band midpointMjdTai ra dec psfFlux templateFlux "
    "reliability isDipole isNegative").split()) + ",f:firstDiaSourceMjdTaiFink"  # needed for date filters


def cone(ra, dec, radius, start, stop):
    q = {"ra": ra, "dec": dec, "radius": radius, "n": 100, "startdate": start,
         "stopdate": stop, "columns": COLS, "output-format": "json"}
    req = urllib.request.Request(API, data=json.dumps(q).encode(), headers={
        "Content-Type": "application/json", "User-Agent": "python-urllib"})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                rows = json.load(r)
            break
        except (urllib.error.URLError, TimeoutError) as e:
            if getattr(e, "code", 500) < 500 or attempt == 4:
                raise
            time.sleep(2 ** attempt)
    if not isinstance(rows, list):
        raise RuntimeError(str(rows))
    return rows


def tile(ra, dec, half, start, stop, depth=0):
    rows = cone(round(ra, 6), round(dec, 6), round(half * 1.4143 * 3600 + 1, 1), start, stop)
    if len(rows) < 100:
        return rows
    if depth > 6:
        raise RuntimeError(f"tile at {ra:.4f} {dec:.4f} still full")
    h, c = half / 2, math.cos(math.radians(dec))
    return [x for a in (-h, h) for b in (-h, h)
            for x in tile(ra + a / c, dec + b, h, start, stop, depth + 1)]


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    visit, when = int(sys.argv[1]), dt.datetime.fromisoformat(sys.argv[2])
    start, stop = ((when + dt.timedelta(minutes=m)).strftime("%Y-%m-%d %H:%M:%S") for m in (-4, 6))
    half, c = 0.075, math.cos(math.radians(23.45))
    centres = [(286.87 + (i - 5.5) * 2 * half / c, -23.45 + (j - 5.5) * 2 * half)
               for i in range(12) for j in range(12)]
    with ThreadPoolExecutor(4) as ex:
        found = {x["r:diaSourceId"]: x for rows in ex.map(lambda p: tile(*p, half, start, stop), centres)
                 for x in rows if x["r:visit"] == visit}
    w = csv.writer(sys.stdout)
    w.writerow(["visit", "band", "mjd_tai", "detector", "ra_deg", "dec_deg", "mag", "dia_source_id"])
    for k, x in sorted(found.items()):
        if ((x["r:reliability"] or 0) > 0.95 and not x["r:isNegative"] and not x["r:isDipole"]
                and abs(x["r:templateFlux"] or 0) < 1000):
            w.writerow([visit, x["r:band"], x["r:midpointMjdTai"], x["r:detector"], x["r:ra"], x["r:dec"],
                        round(31.4 - 2.5 * math.log10(x["r:psfFlux"]), 3), k])


if __name__ == "__main__":
    main()
