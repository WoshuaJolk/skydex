"""Independent close-pair enumeration. Only the Python standard library is needed."""

from pathlib import Path
from math import radians, sin, cos, asin, sqrt, degrees
import csv, sys


def angle(ra, dec, lon, lat):
    a, b = map(radians, [dec, lat])
    return 7200 * degrees(
        asin(
            sqrt(
                sin((a - b) / 2) ** 2
                + cos(a) * cos(b) * sin(radians(ra - lon) / 2) ** 2
            )
        )
    )


with open(sys.argv[1], encoding="utf-8-sig") as f:
    rows = sorted(
        (float(r["dec"]), float(r["ra"]), int(r["fashi_id"]), float(r["v_opt"]))
        for r in csv.DictReader(f)
    )
pairs = {}
for i, (dec, ra, k, v) in enumerate(rows):
    for j in range(i + 1, len(rows)):
        lat, lon, l, w = rows[j]
        if lat - dec >= 1 / 60:
            break
        if (
            min(abs(ra - lon), 360 - abs(ra - lon))
            * cos(radians(max(abs(dec), abs(lat))))
            > 0.018
        ):
            continue
        d = angle(ra, dec, lon, lat)
        if d < 60:
            pairs[tuple(sorted((k, l)))] = (d, abs(v - w))
with Path(__file__).with_name("pairs.csv").open() as f:
    for p in csv.DictReader(f):
        d, g = pairs.pop((int(p["first"]), int(p["second"])))
        assert abs(d - float(p["arcsec"])) < 1e-6 and abs(g - float(p["gap"])) < 1e-6
assert not pairs
print("Declination sweep agrees for every pair")
