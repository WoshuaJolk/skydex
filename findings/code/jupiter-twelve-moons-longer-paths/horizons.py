# Copyright (c) 2026 Mars Projects LLC. MIT License.
"""Asks JPL's Horizons instead of my programs: writes the orbits of orbits.csv as orbits around the Sun, the form that
Horizons takes for a small body, and builds the links. Connects to nothing itself.

    python horizons.py [de440s.bsp]              all objects: elements and a link to the positions of 2027 -> horizons.csv
    python horizons.py EMv61 [de440s.bsp]        one object: a link for each telescope, with the times of my positions,
                                                 and my positions to compare with

Horizons takes Jupiter as a point, without its flattening and its moons. That costs up to 0.3 arcsec after
2009, up to 0.7 before, and more for objects close to Jupiter.
"""
import csv
import os
import sys
import urllib.parse

import numpy as np
from astropy.time import Time

from jupiter_orbit import GM, GM_UNIT, HERE, Planets, read_positions


def table(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return list(csv.DictReader(line for line in f if line[0] != "#"))


def around_the_sun(state, epoch, planets):
    """Elements around the Sun, ecliptic J2000: eccentricity, nearest distance (au), its day (TDB), node, argument, inclination."""
    speed = lambda body: (planets.place(body, epoch + 0.01) - planets.place(body, epoch - 0.01)) / 0.02
    tilt = np.radians(84381.448 / 3600)
    turn = np.array([[1, 0, 0], [0, np.cos(tilt), np.sin(tilt)], [0, -np.sin(tilt), np.cos(tilt)]])
    r = turn @ (state[:3] + planets.place(5, epoch) - planets.place(10, epoch))
    v = turn @ (state[3:] + speed(5) - speed(10))
    gm, distance = GM[10] * GM_UNIT, np.linalg.norm(r)
    h = np.cross(r, v)
    near = np.cross(v, h) / gm - r / distance
    e, a = np.linalg.norm(near), 1 / (2 / distance - v @ v / gm)
    node = np.array([-h[1], h[0], 0]) / np.hypot(h[0], h[1])
    x = np.arctan2(r @ v / np.sqrt(gm * a), 1 - distance / a)
    return {"EC": "%.12f" % e, "QR": "%.12f" % (h @ h / gm / (1 + e)), "TP": "%.9f" % (epoch - (x - e * np.sin(x)) / np.sqrt(gm / a ** 3)),
            "OM": "%.10f" % (np.degrees(np.arctan2(node[1], node[0])) % 360),
            "W": "%.10f" % (np.degrees(np.arctan2(near @ np.cross(h, node) / np.linalg.norm(h), near @ node)) % 360),
            "IN": "%.10f" % np.degrees(np.arccos(h[2] / np.linalg.norm(h)))}


def link(name, epoch, elements, **more):
    words = dict(format="text", COMMAND="';'", OBJECT="'%s'" % name, EPOCH=epoch, ECLIP="J2000", **elements, MAKE_EPHEM="YES",
                 OBJ_DATA="NO", EPHEM_TYPE="OBSERVER", **more)
    return "https://ssd.jpl.nasa.gov/api/horizons.api?" + urllib.parse.urlencode(words, safe="", quote_via=urllib.parse.quote)


if __name__ == "__main__":
    one = next((a for a in sys.argv[1:] if a.startswith("EMv")), None)
    planets = Planets(next((a for a in sys.argv[1:] if a.endswith(".bsp")), "de440s.bsp"))
    rows = []
    for r in table("orbits.csv"):
        name, epoch = r["object"], r["epoch_jd_tdb"]
        sun = around_the_sun(np.array([float(r[k]) for k in ("x", "y", "z", "vx", "vy", "vz")]), float(epoch), planets)
        rows.append([name, epoch, *sun.values(), link(name, epoch, sun, CENTER="'500@399'", START_TIME="'2027-01-05'", STOP_TIME="'2027-05-30'",
                                                      STEP_SIZE="'5 d'", QUANTITIES="'1,3'", ANG_FORMAT="HMS")])
        if name == one:
            mine = read_positions()[name]
            for code in sorted({q["stn"] for q in mine}):
                part = [q for q in mine if q["stn"] == code]
                days = Time([q["obsTime"].rstrip("Z") for q in part], scale="utc").jd
                print("\n%s, telescope %s\n%s" % (name, code, link(name, epoch, sun, CENTER="'%s@399'" % code, TLIST="'%s'" % " ".join("%.7f" % d for d in days),
                                                                  TLIST_TYPE="JD", TIME_TYPE="UT", QUANTITIES="'1'", ANG_FORMAT="DEG", CSV_FORMAT="YES", EXTRA_PREC="YES")))
                print("my positions: time (UTC), right ascension, declination (degrees), error (arcsec)")
                for q in part:
                    print("  %s  %s  %s  %s" % (q["obsTime"], q["ra"], q["dec"], q["rmsRA"]))
    if not one:
        with open("horizons.csv", "w", encoding="utf-8", newline="") as f:
            f.write("# Copyright (c) 2026 Mars Projects LLC. CC BY 4.0. Made by horizons.py: the orbits of orbits.csv as orbits around the Sun, the form "
                    "that JPL Horizons takes for a small body (ecliptic J2000; EC no unit, QR au, TP day TDB, OM W IN degrees). ephemeris_2027 opens "
                    "Horizons with the positions from January 5 to May 30, 2027; for another telescope change 500%40399 in the link.\n")
            out = csv.writer(f, lineterminator="\n")
            out.writerow(["object", "EPOCH", "EC", "QR", "TP", "OM", "W", "IN", "ephemeris_2027"])
            out.writerows(rows)
