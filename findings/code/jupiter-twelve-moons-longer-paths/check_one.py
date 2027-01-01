# Copyright (c) 2026 Mars Projects LLC. MIT License.
"""A quick look at one object: how far do the positions lie from its orbit, mine and those of other observers?

    python check_one.py EMv61 [de440s.bsp]

Takes the orbit from orbits.csv as it stands there; nothing is fitted. Reads the position files (.psv, mine) and
tracklet_positions.csv (other observers, from the Minor Planet Center's public file). None of theirs is used for the orbit;
for 5 of the 12 objects they helped to find the first orbit (see used_for in tracklets.csv).
Takes a few seconds. All distances are position minus orbit, in arcseconds.
"""
import csv
import os
import sys

import numpy as np

from jupiter_orbit import HERE, SITES, Planets, Positions, compare, read_positions

# Places of the other observatories, from the Minor Planet Center's list of observatory codes.
SITES.update({"269": (289.30914, 0.875510, -0.482349),       # Las Campanas, Magellan-Baade Telescope
              "304": (289.30858, 0.875513, -0.482346),       # Las Campanas
              "568": (204.5278, 0.94171, 0.33725),           # Maunakea
              "807": (289.1941, 0.86560, -0.49980),          # Cerro Tololo
              "T15": (204.53093, 0.941728, 0.337214)})       # Maunakea, Gemini North Telescope


def table(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return list(csv.DictReader(line for line in f if line[0] != "#"))


name = sys.argv[1] if len(sys.argv) > 1 else "EMv61"
planets = Planets(sys.argv[2] if len(sys.argv) > 2 else "de440s.bsp")
orbit = next((r for r in table("orbits.csv") if r["object"] == name), None)
if orbit is None:
    raise SystemExit("No orbit for %s in orbits.csv" % name)
state = np.array([[float(orbit[k]) for k in ("x", "y", "z", "vx", "vy", "vz")]])

mine = read_positions()[name]
others = sorted((dict(r, stn=r["station"], obsTime=r["time_utc"], ra=r["ra_deg"], dec=r["dec_deg"], rmsRA="1", rmsDec="1")
                 for r in table("tracklet_positions.csv") if r["object"] == name), key=lambda r: r["obsTime"])
for title, rows in (("My positions; the orbit was fitted to them", mine), ("Other observers; not in the orbit", others)):
    off = -compare(state, float(orbit["epoch_jd_tdb"]), Positions(rows, planets))[0]
    print("\n%s: %s\n  label     time (UTC)        telescope   east   north  distance%s" % (name, title, "  error" if rows is mine else ""))
    for r, (east, north) in zip(rows, off):
        print("  %-8s  %s  %-9s %+6.2f  %+6.2f  %6.2f%s" % (r["trkSub"] if rows is mine else r["tracklet"], r["obsTime"][:16], r["stn"], east,
                                                          north, np.hypot(east, north), "  %6.2f" % float(r["rmsRA"]) if rows is mine else ""))
    print("  %d positions, %s to %s: median distance %.2f, largest %.2f arcsec" % (
        len(rows), rows[0]["obsTime"][:4], rows[-1]["obsTime"][:4], np.median(np.hypot(*off.T)), np.hypot(*off.T).max()))
