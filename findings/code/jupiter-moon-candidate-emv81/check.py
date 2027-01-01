# Copyright (c) 2027 Mars Projects LLC. MIT License.
"""A quick check.

    python check.py [de440s.bsp]           how far do my positions, and the two that others reported, lie from the orbit in
                                           orbits.csv? Nothing is fitted.
    python check.py 2018 [de440s.bsp]      the harder way: leaves out all positions of that year, fits the orbit to the
                                           others, and shows where it puts the object in the year left out

Reads the position files (.psv), orbits.csv and sighting_2026.csv. Takes a few seconds.
All distances are position minus orbit, in arcseconds.
"""
import csv
import os
import sys

import numpy as np

from jupiter_orbit import ARCSEC, HERE, Fit, Planets, Positions, compare, read_positions

words = sys.argv[1:]
name = "EMv81"
year = next((w for w in words if len(w) == 4 and w.isdigit()), None)
planets = Planets(next((w for w in words if w.endswith(".bsp")), "de440s.bsp"))
with open(os.path.join(HERE, "sighting_2026.csv"), encoding="utf-8") as f:
    others = [dict(trkSub=r["tracklet"], stn=r["station"], obsTime=r["time_utc"], ra=r["ra_deg"], dec=r["dec_deg"], rmsRA="0.1", rmsDec="0.1")
              for r in csv.DictReader(line for line in f if line[0] != "#")]
with open(os.path.join(HERE, "orbits.csv"), encoding="utf-8") as f:
    orbit = next((r for r in csv.DictReader(line for line in f if line[0] != "#") if r["object"] == name), None)
state, epoch = np.array([float(orbit[k]) for k in ("x", "y", "z", "vx", "vy", "vz")]), float(orbit["epoch_jd_tdb"])
rows = read_positions()[name]

if year is None:
    off = -compare(state[None], epoch, Positions(rows, planets))[0]
    print("\n%s: my positions against the orbit in orbits.csv, which was fitted to them\n  label   time (UTC)        telescope   east   north  distance  error" % name)
    for r, (east, north) in zip(rows, off):
        print("  %-6s  %s  %-9s %+6.2f  %+6.2f  %6.2f  %6.2f" % (r["trkSub"], r["obsTime"][:16], r["stn"], east, north, np.hypot(east, north), float(r["rmsRA"])))
    print("  %d positions, %s to %s: median distance %.2f, largest %.2f arcsec" % (
        len(rows), rows[0]["obsTime"][:4], rows[-1]["obsTime"][:4], np.median(np.hypot(*off.T)), np.hypot(*off.T).max()))
    off = -compare(state[None], epoch, Positions(others, planets))[0]
    print("\nThe only earlier report, by others; not used for the orbit")
    for r, (east, north) in zip(others, off):
        print("  %-7s  %s  %-3s  east %+.2f  north %+.2f  distance %.2f arcsec" % (r["trkSub"], r["obsTime"][:16], r["stn"], east, north, np.hypot(east, north)))
else:
    out, rest = [r for r in rows if r["obsTime"][:4] == year], [r for r in rows if r["obsTime"][:4] != year]
    if not out or len(rest) < 6:
        raise SystemExit("%s has no positions in %s, or too few in other years" % (name, year))
    fit, left = Fit(Positions(rest, planets), state, epoch), Positions(out, planets)
    off, covariance = fit.at(left)
    print("\n%s without %s: the orbit fitted to the other %d positions, %s to %s" % (name, year, len(rest), rest[0]["obsTime"][:4], rest[-1]["obsTime"][:4]))
    print("  label   time (UTC)               telescope  calculated place        measured place          distance  calculated place known to")
    for i, r in enumerate(out):
        line = left.sight[i] + off[i, 0] / ARCSEC * left.east[i] + off[i, 1] / ARCSEC * left.north[i]
        ra, dec = np.degrees(np.arctan2(line[1], line[0])) % 360, np.degrees(np.arcsin(line[2] / np.linalg.norm(line)))
        known = np.sqrt(np.linalg.eigvalsh(covariance[2 * i:2 * i + 2, 2 * i:2 * i + 2])[1])
        print("  %-6s  %s  %-8s  %.5f  %+.5f    %.5f  %+.5f    %5.2f     %.2f" % (r["trkSub"], r["obsTime"][:23], r["stn"], ra, dec, float(r["ra"]), float(r["dec"]), np.hypot(*off[i]), known))
    d = np.hypot(*off.T)
    print("  %d positions left out: median distance %.2f, largest %.2f arcsec" % (len(out), np.median(d), d.max()))
