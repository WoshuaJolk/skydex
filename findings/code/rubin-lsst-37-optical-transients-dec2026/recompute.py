#!/usr/bin/env python3
"""Recompute the catalogue numbers for the 37 Rubin transients.

python3 recompute.py          uses the attached detections.csv
python3 recompute.py --live   reads the public Fink LSST broker instead
Detections published after 2026-12-31 are ignored so that both modes agree.
"""
import csv, json, math, os, sys, urllib.parse, urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
API = "https://api.lsst.fink-portal.org/api/v1/sources?"
LAST_MJD = 61404.5
BAD = ["pixelFlags_bad", "pixelFlags_cr", "pixelFlags_crCenter", "pixelFlags_saturated", "pixelFlags_saturatedCenter",
       "pixelFlags_streak", "pixelFlags_edge", "isDipole", "isNegative", "glint_trail"]


def table(name):
    with open(os.path.join(HERE, name)) as f:
        return list(csv.DictReader(f))


def live(row):
    q = urllib.parse.urlencode({"diaObjectId": row["rubin_dia_object_id"], "output-format": "json"})
    with urllib.request.urlopen(API + q, timeout=60) as r:
        rows = json.load(r)
    out = []
    for x in rows:
        flux, err, snr = x["r:psfFlux"] or 0, x["r:psfFluxErr"], x["r:snr"] or 0
        if flux > 0 and snr >= 5 and flux / err >= 5 and not any(x.get("r:" + k) for k in BAD) and x["r:midpointMjdTai"] < LAST_MJD:
            out.append((x["r:midpointMjdTai"], x["r:band"], flux, err))
    return row["tns_name"], sorted(out)


catalog = table("catalog.csv")
if "--live" in sys.argv:
    with ThreadPoolExecutor(3) as pool:
        data = dict(pool.map(live, catalog))
else:
    data = defaultdict(list)
    for d in table("detections.csv"):
        data[d["tns_name"]].append((float(d["mjd_tai"]), d["band"], float(d["flux_njy"]), float(d["flux_err_njy"])))

bad = 0
for row in catalog:
    d = data[row["tns_name"]]
    top = max(d, key=lambda p: p[2])
    got = (len(d), len({int(p[0]) for p in d}), d[0][1], top[1])
    want = (int(row["n_detections"]), int(row["n_nights"]), row["discovery_band"], row["brightest_band"])
    first, peak = (31.4 - 2.5 * math.log10(p[2]) for p in (d[0], top))
    ok = (got == want and abs(first - float(row["discovery_mag_ab"])) < 0.002 and abs(peak - float(row["brightest_mag_ab"])) < 0.006
          and abs(d[-1][0] - d[0][0] - float(row["span_days"])) < 0.06)
    bad += not ok
    print(f"{row['tns_name']}  {got[0]:3d} detections  {got[1]:2d} nights  brightest {peak:.2f} {top[1]}  {'matches' if ok else 'DIFFERS'}")
print(f"{len(catalog)} transients, {sum(map(len, data.values()))} detections, {bad} differ from catalog.csv")
sys.exit(bool(bad))
