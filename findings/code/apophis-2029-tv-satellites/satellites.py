"""Step 3. Distance from Apophis to each satellite, if it still holds its slot in 2029.

python satellites.py --fresh   downloads today's list from CelesTrak and rewrites satellites.csv
python satellites.py           recomputes the distances from the longitudes in satellites.csv"""
import csv
import json
import os
import sys
import urllib.request

import numpy as np

from belt import A, slot, utc

LIST = "https://celestrak.org/NORAD/elements/gp.php?GROUP=geo&FORMAT=json"
DAY = 2461402.5                             # 27 December 2026, 00:00 UTC


def longitude(entry, jd):
    """Mean longitude over one day, or None if the orbit file fails."""
    from astropy.time import Time
    from sgp4 import omm
    from sgp4.api import Satrec
    sat, lons = Satrec(), []
    omm.initialize(sat, {k: str(v) for k, v in entry.items()})
    for h in range(24):
        err, r, _ = sat.sgp4(jd, h / 24)
        if err:
            return None
        g = Time(jd + h / 24, format="jd", scale="ut1").sidereal_time("mean", "greenwich").deg
        lons.append(np.arctan2(r[1], r[0]) - np.radians(g))
    return (np.degrees(np.unwrap(lons).mean()) + 180) % 360 - 180


def closest(lon):
    d = np.linalg.norm(A - slot(lon), axis=1)
    return d.min(), utc(int(d.argmin()))[11:16]


if "--fresh" in sys.argv:
    if not os.path.exists("geo.json"):
        urllib.request.urlretrieve(LIST, "geo.json")
    out = []
    for e in json.load(open("geo.json")):
        lon = longitude(e, DAY)
        if lon is not None:
            d, t = closest(lon)
            out.append([e["OBJECT_NAME"], e["NORAD_CAT_ID"], f"{lon:.2f}", f"{e['INCLINATION']:.2f}", f"{d:.0f}", t])
    out.sort(key=lambda r: float(r[4]))
    with open("satellites.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow("satellite norad_id longitude_east_dec_2026 inclination_deg closest_km_if_on_ring time_utc".split())
        w.writerows(out)

rows = list(csv.DictReader(open("satellites.csv")))
print(len(rows), "satellites; nearest with inclination under 0.2 degrees:")
for r in [r for r in rows if float(r["inclination_deg"]) < 0.2][:10]:
    d, t = closest(float(r["longitude_east_dec_2026"]))
    print(f"  {r['satellite']:<28}{float(r['longitude_east_dec_2026']):7.2f} E  {d:6.0f} km at {t} UTC")
