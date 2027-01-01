# Copyright (c) 2027 Mars Projects LLC. MIT License.
"""Mean orbits from 1950 to 2090 of the candidate moon and of the 107 known outer moons of Jupiter, all calculated the same way.

    python mean_orbits.py [de440s.bsp]

The Sun changes the orbits of these moons from year to year, so they are compared, and the groups are found, by their means.
Reads orbits.csv and known_moons.csv (JPL Horizons). Writes mean_orbits.csv and group_chart.csv (the Himalia group). Takes less than a minute.
Forces as in jupiter_orbit.py; all moons move together in steps of 1.5 days (Yoshida's method of fourth order).

Groups, by the mean orbit: Himalia: forward, 10.5 to 13 million km. Carme: 163.5 to 166.5 degrees, 22.4 to 24.0 million km,
e 0.20 to 0.31. Ananke: 145.5 to 152 degrees, 20.2 to 21.9 million km. Pasiphae: every other backward moon.
"""
import csv
import os
import sys

import numpy as np
from scipy.interpolate import CubicSpline

from jupiter_orbit import AU, BULGE, GM, GM_JUPITER, GM_UNIT, HERE, OBLIQUITY, POLE, Planets

FIRST, LAST, STEP = 2433282.5, 2484411.5, 1.5                         # 1950 to 2090
W = 1 / (2 - 2 ** (1 / 3))
DRIFT, KICK = (W / 2, (1 - W) / 2, (1 - W) / 2, W / 2), (W, 1 - 2 * W, W)
MASS = np.array(list(GM.values()))[:, None, None] * GM_UNIT


def pull(r, p):
    """Acceleration of all moons at r (3, moons); p: the Sun and seven planets as seen from Jupiter (8, 3, 1)."""
    r2 = (r * r).sum(0)
    distance = np.sqrt(r2)
    height = POLE @ r / distance
    a = -GM_JUPITER / (r2 * distance) * r
    a -= 1.5 * GM_JUPITER * BULGE / (r2 * r2 * distance) * ((1 - 5 * height ** 2) * r + 2 * height * distance * POLE[:, None])
    d = p - r
    d2, p2 = (d * d).sum(1, keepdims=True), (p * p).sum(1, keepdims=True)
    return a + (MASS * (d / (d2 * np.sqrt(d2)) - p / (p2 * np.sqrt(p2)))).sum(0)


def size_e_tilt(r, v):
    """Half the long axis (million km), eccentricity and tilt to the ecliptic (degrees) at one moment."""
    distance = np.sqrt((r * r).sum(0))
    a = 1 / (2 / distance - (v * v).sum(0) / GM_JUPITER)
    turn = np.cross(r, v, axis=0)
    e = np.linalg.norm(np.cross(v, turn, axis=0) / GM_JUPITER - r / distance, axis=0)
    pole = np.array([0, -np.sin(OBLIQUITY), np.cos(OBLIQUITY)])
    return np.array([a * AU / 1e6, e, np.degrees(np.arccos(pole @ turn / np.linalg.norm(turn, axis=0)))])


def means(states, epoch, planets, step=STEP):
    """Means of size, e and tilt over 1950 to 2090; states: (moons, 6) at the epoch."""
    total, count = 0, 0
    for end in (LAST, FIRST):
        h = step if end > epoch else -step
        n = int(abs(end - epoch) / step)
        # the times of the three pushes within every step, and the Sun and planets at those times, in one go
        part = np.cumsum(DRIFT)[:3]
        sky = planets((epoch + h * (np.arange(n)[:, None] + part)).ravel())[..., None]
        r, v = np.array(states).T.reshape(2, 3, -1).copy()
        for k in range(n):
            for j in range(3):
                r += DRIFT[j] * h * v
                v += KICK[j] * h * pull(r, sky[3 * k + j])
            r += DRIFT[3] * h * v
            if k % 6 == 5:                                                     # every nine days
                total, count = total + size_e_tilt(r, v), count + 1
    return (total / count).T


def group(a, e, i):
    if i < 90:
        return "Himalia" if 10.5 < a < 13 and i < 50 else "none"
    if 163.5 <= i <= 166.5 and 22.4 <= a <= 24.0 and 0.20 <= e <= 0.31:
        return "Carme"
    return "Ananke" if 145.5 <= i <= 152 and 20.2 <= a <= 21.9 else "Pasiphae"


def rows(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return list(csv.DictReader(line for line in f if line[0] != "#"))


if __name__ == "__main__":
    jpl = Planets(sys.argv[1] if len(sys.argv) > 1 else "de440s.bsp")
    days = np.arange(FIRST - 20, LAST + 20, 4.0)
    jupiter = jpl.place(5, days)
    planets = CubicSpline(days, np.stack([jpl.place(b, days) - jupiter for b in GM], axis=1))
    out = []
    for kind, file, key in (("Known moons (JPL)", "known_moons.csv", "name"), ("Candidate (this entry)", "orbits.csv", "object")):
        moons = rows(file)
        if len({m["epoch_jd_tdb"] for m in moons}) > 1:
            raise SystemExit("All moons of one file must have the same epoch: " + file)
        mean = means([[float(m[c]) for c in ("x", "y", "z", "vx", "vy", "vz")] for m in moons], float(moons[0]["epoch_jd_tdb"]), planets)
        out += [(kind, m[key], *x) for m, x in zip(moons, mean)]
    with open("mean_orbits.csv", "w", encoding="utf-8", newline="\n") as f:
        f.write("# Copyright (c) 2027 Mars Projects LLC. CC BY 4.0. Made by mean_orbits.py: means over 1950 to 2090, relative to the "
                "center of mass of the Jupiter system; i to the ecliptic J2000.\n")
        f.write("kind,name,mean_a_million_km,mean_e,mean_i_deg,group\n")
        for kind, name, a, e, i in out:
            f.write("%s,%s,%.2f,%.3f,%.1f,%s\n" % (kind, name, a, e, i, group(a, e, i)))
    with open("group_chart.csv", "w", encoding="utf-8", newline="\n") as f:
        f.write("# Copyright (c) 2027 Mars Projects LLC. CC BY 4.0. Made by mean_orbits.py: the Himalia group in mean_orbits.csv, for the chart of the page.\n")
        f.write("kind,name,mean_a_million_km,mean_i_deg,mean_e\n")
        for kind, name, a, e, i in out:
            if group(a, e, i) == "Himalia":
                f.write("%s,%s,%.2f,%.1f,%.3f\n" % (kind, name, a, i, e))
    print(len(out), "moons -> mean_orbits.csv")
