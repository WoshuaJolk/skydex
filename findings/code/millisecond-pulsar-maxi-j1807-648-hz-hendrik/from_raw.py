"""Measure the pulsation from the public NICER files. Needs numpy, scipy and astropy.

Usage: python3 from_raw.py 2023_07 6200840113 [more observation numbers of the same month]
"""
import os
import sys
import tempfile
import urllib.request
import numpy as np
from astropy.coordinates import get_body_barycentric
from astropy.io import fits
from astropy.time import Time
from scipy.interpolate import CubicSpline

RA, DEC = np.radians(272.03144), np.radians(13.25150)
F, X, PB, TA = 647.687210, 0.0351137, 7645.0879, 5123.70  # Hz, light-seconds, seconds, seconds after REF
REF = (60133 - 56658) * 86400.0  # MJD 60133 (TDB) in seconds after MJD 56658
N = np.array([np.cos(DEC) * np.cos(RA), np.cos(DEC) * np.sin(RA), np.sin(DEC)])
BASE = "https://nasa-heasarc.s3.amazonaws.com/nicer/data/obs/"


def barycenter(events, orbit):
    t, h = events["TIME"] + events_header.get("TIMEZERO", 0), events_header
    _, i = np.unique(orbit["TIME"], return_index=True)
    xyz = np.stack([orbit[k][i] for k in "XYZ"], 1).astype(float)
    if abs(xyz).max() > 1e5:
        xyz /= 1e3
    g = np.arange(t.min() - 3, t.max() + 4, 2.0)
    tt = Time(np.full(len(g), h["MJDREFI"] + h["MJDREFF"]), g / 86400, format="mjd", scale="tt")
    tdb = tt.tdb
    earth = get_body_barycentric("earth", tdb, ephemeris="builtin").xyz.to_value("km").T
    delay = (earth + CubicSpline(orbit["TIME"][i], xyz)(g)) @ N / 299792.458
    delay += ((tdb.jd1 - tt.jd1) + (tdb.jd2 - tt.jd2)) * 86400
    return t + CubicSpline(g, delay)(t)


def power(t, f):
    phase = f * (t - X * np.sin(2 * np.pi * (t - TA) / PB))
    return 2 * abs(np.exp(2j * np.pi * (phase % 1)).sum()) ** 2 / len(t)


month, total, count = sys.argv[1], {}, 0
with tempfile.TemporaryDirectory() as d:
    for obs in sys.argv[2:]:
        for path, name in ((f"xti/event_cl/ni{obs}_0mpu7_cl.evt.gz", "e.gz"), (f"auxil/ni{obs}.orb.gz", "o.gz")):
            urllib.request.urlretrieve(f"{BASE}{month}/{obs}/{path}", os.path.join(d, name))
        with fits.open(os.path.join(d, "e.gz")) as e, fits.open(os.path.join(d, "o.gz")) as o:
            ev, events_header = e["EVENTS"].data, e["EVENTS"].header
            t = barycenter(ev, o["ORBIT"].data)[(ev["PI"] >= 80) & (ev["PI"] < 800)] - REF
        gaps = np.flatnonzero(np.diff(t) > 100) + 1
        for part in np.split(t, gaps):
            for s in np.array_split(part, max(1, round((part[-1] - part[0]) / 700))):
                if len(s) < 1000:
                    continue
                count += 1
                for f in (F, F / 2, 700.123, 611.3):
                    total[f] = total.get(f, 0) + power(s, f)
print(f"{count} segments, noise alone gives {2 * count} +- {2 * count ** 0.5:.0f}")
for f, z in total.items():
    print(f"{f:.4f} Hz: {z:.0f}")
