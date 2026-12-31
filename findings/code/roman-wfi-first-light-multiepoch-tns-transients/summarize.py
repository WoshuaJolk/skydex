#!/usr/bin/env python3
"""Recompute every count and brightness change quoted on the page from the two CSV tables.

Standard library only:  python3 summarize.py
"""
import csv
import math
import pathlib
from collections import Counter, defaultdict
from datetime import datetime
from itertools import combinations

HERE = pathlib.Path(__file__).resolve().parent
cat = list(csv.DictReader(open(HERE / "catalog.csv")))
phot = list(csv.DictReader(open(HERE / "photometry.csv")))


def sep_arcsec(a, b):
    ra1, de1, ra2, de2 = (math.radians(float(v)) for v in (a["ra_deg"], a["dec_deg"], b["ra_deg"], b["dec_deg"]))
    h = math.sin((de2 - de1) / 2) ** 2 + math.cos(de1) * math.cos(de2) * math.sin((ra2 - ra1) / 2) ** 2
    return math.degrees(2 * math.asin(math.sqrt(h))) * 3600


assert len({r["designation"] for r in cat}) == len(cat)
assert {p["designation"] for p in phot} == {r["designation"] for r in cat}
print("objects:", len(cat), "| photometry points:", len(phot))
print("by TNS report:", dict(Counter(r["tns_report"] for r in cat)))
print("by field:", dict(Counter(r["field"] for r in cat)))
print("by TNS type:", dict(Counter(r["tns_type"] for r in cat)))
print("closest pair in the list: %.1f arcsec" % min(sep_arcsec(a, b) for a, b in combinations(cat, 2)))
mags = [float(r["discovery_mag_ab"]) for r in cat]
print("discovery magnitude range: %.2f to %.2f AB" % (min(mags), max(mags)))

series = defaultdict(list)
for p in phot:
    series[p["designation"], p["filter"]].append(p)
print("\nFirst-to-last change in the same filter (positive = fading):")
rows = []
for (name, band), pts in series.items():
    pts.sort(key=lambda p: p["utc_mid"])
    a, b = pts[0], pts[-1]
    days = (datetime.fromisoformat(b["utc_mid"]) - datetime.fromisoformat(a["utc_mid"])).total_seconds() / 86400
    if days < 1:
        continue
    dm = float(b["mag_ab"]) - float(a["mag_ab"])
    err = math.hypot(float(a["mag_err"]), float(b["mag_err"]))
    rows.append((abs(dm) / err, name, band, days, dm, err))
for s, name, band, days, dm, err in sorted(rows, reverse=True):
    print(f"  {name} {band}  {dm:+.2f} +/- {err:.2f} mag over {days:4.1f} d  ({s:.1f} sigma)")
multi = {r[1] for r in rows}
print("objects with same-filter data on more than one date:", len(multi))
print("of these, change of 3 sigma or more:", sorted({r[1] for r in rows if r[0] >= 3}))
