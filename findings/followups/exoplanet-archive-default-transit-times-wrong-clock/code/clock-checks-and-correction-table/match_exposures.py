#!/usr/bin/env python3
"""Which clock is a published light curve on? Matches its time stamps to the exposure start times in the public
Las Cumbres Observatory archive. Offset = true mid-exposure time (BJD_TDB) minus printed time, in seconds.

Usage: python3 match_exposures.py LIGHT_CURVE_DIR COORDS.csv [PLANET ...] > out.csv
LIGHT_CURVE_DIR/<planet>/*_LC.txt: the follow-up files offered on hatsouth.org (one row per exposure).
COORDS.csv: columns pl_name, ra, dec (degrees). The nights are read from light_curve_clocks.csv beside this file.
Needs numpy, pandas, astropy and network access. This is separate code from the one that made light_curve_clocks.csv."""
import glob, json, os, re, sys, time, urllib.parse, urllib.request
import numpy as np, pandas as pd, astropy.units as u
from astropy.coordinates import EarthLocation, SkyCoord
from astropy.time import Time

SITES = {"lsc": (-30.1674, -70.8046, 2198), "cpt": (-32.3805, 20.8101, 1804), "coj": (-31.2729, 149.0708, 1168), "elp": (30.6702, -104.0151, 2070)}


def printed_times(folder, night):
    t = [2400000 + float(m.group(2)) for f in glob.glob(folder + "/*_LC.txt") for line in open(f) if line[0] != "#"
         for m in [re.search(r"\b(24)?(5\d{4}\.\d+)\b", line)] if m]
    t = np.unique(t)
    return t[abs(t - night) < 1.2]


def frames(t, ra, dec):
    q = dict(start=Time(t.min() - .03, format="jd").isot, end=Time(t.max() + .03, format="jd").isot, covers=f"POINT({ra} {dec})", limit=100, include_related_frames="false")
    url, found = "https://archive-api.lco.global/frames/?" + urllib.parse.urlencode(q), {}
    while url:
        for attempt in range(4):
            try:
                page = json.load(urllib.request.urlopen(url, timeout=40)); break
            except OSError:
                if attempt == 3: raise
                time.sleep(3)
        for f in page["results"]:
            if "-e" in f["basename"]:  # science exposures; raw and reduced copies share the first part of the name
                found[f["basename"].split("-e")[0]] = (f["DATE_OBS"].rstrip("Z"), float(f["EXPTIME"]), f["SITEID"], f["INSTRUME"])
        url = page.get("next")
    return sorted(found.values())


def match(t, exposures, star):
    """The camera whose exposures give the largest number of equal offsets (within 1.5 s).
    Searched from -10 to 80 s: regular exposures also match when shifted by one whole exposure."""
    best = (0, np.nan, "", "")
    for cam in {x[2:] for x in exposures}:
        g = [x for x in exposures if x[2:] == cam and cam[0] in SITES]
        if not g: continue
        lat, lon, h = SITES[cam[0]]
        mid = Time([x[0] for x in g], scale="utc", location=EarthLocation(lat=lat * u.deg, lon=lon * u.deg, height=h * u.m)) + np.array([x[1] / 2 for x in g]) * u.s
        true = (mid.tdb + mid.light_travel_time(star)).jd
        d = ((true[None] - t[:, None]) * 86400).ravel(); d = d[(d > -10) & (d < 80)]
        if len(d) < 5: continue
        n, at = max((int(np.sum(abs(d - x) < 1)), x) for x in np.arange(-10, 80, .25))
        if n > best[0]: best = (n, float(np.median(d[abs(d - at) < 1.5])), *cam)
    return best


if __name__ == "__main__":
    if len(sys.argv) < 3: sys.exit(__doc__)
    nights = pd.read_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), "light_curve_clocks.csv")); nights = nights[nights.archive.str.contains("Las Cumbres")]
    pos = pd.read_csv(sys.argv[2]).set_index("pl_name")
    print("planet,night_jd,exposures_in_table,exposures_matched,offset_s,site,camera,offset_in_light_curve_clocks_s")
    for r in nights.drop_duplicates(["planet", "night_jd"]).itertuples():
        if len(sys.argv) > 3 and r.planet not in sys.argv[3:]: continue
        t = printed_times(os.path.join(sys.argv[1], r.planet), r.night_jd); key = [k for k in pos.index if k.replace(" A b", " b") == r.planet + " b"]
        if not len(t) or not key: continue
        p = pos.loc[key[0]]; n, off, site, cam = match(t, frames(t, p["ra"], p["dec"]), SkyCoord(p["ra"], p["dec"], unit="deg"))
        print(f"{r.planet},{r.night_jd},{len(t)},{n},{off:.2f},{site},{cam},{r.offset_s}", flush=True)
