# Copyright (c) 2026 Mars Projects LLC. MIT License.
"""Ephemeris: the predicted positions of all objects from January to May 2027, with their errors, for anybody with a large telescope.

    python ephemeris_2027.py [de440s.bsp]

Takes the orbits and their covariances as they stand in orbits.csv and covariances.csv; nothing is fitted. Writes
ephemeris_2027.csv. Takes less than a minute. Places: right ascension and declination, J2000, from the center of the Earth.
"""
import csv
import os
import sys
import warnings

import numpy as np
from astropy.time import Time

from jupiter_orbit import HERE, LIGHT, Planets, fly, neighbors, slope

FIRST, DAYS, EVERY = "2027-01-05T00:00:00", 150, 5                     # every five days at 0h UTC


def table(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return list(csv.DictReader(line for line in f if line[0] != "#"))


def sky(states, epoch, jd, planets):
    """Direction of each orbit from the Earth (degrees), (orbits, days); places of the objects, the Sun and the Earth."""
    earth, delay = planets.earth(jd), np.zeros(len(jd))
    for _ in range(4):
        delay = np.linalg.norm(planets.place(5, jd - delay) - earth, axis=1) / LIGHT
    left = jd - delay                                                          # when the light left Jupiter
    place, speed = fly(states, epoch, left, planets)
    center = planets.place(5, left)
    motion = (planets.place(5, left + 0.05) - planets.place(5, left - 0.05)) / 0.1
    line = center + place - earth
    line = line + (motion + speed) * (delay - np.linalg.norm(line, axis=-1) / LIGHT)[..., None]
    ra = np.degrees(np.arctan2(line[..., 1], line[..., 0])) % 360
    dec = np.degrees(np.arcsin(line[..., 2] / np.linalg.norm(line, axis=-1)))
    return ra, dec, line, line + earth - planets.place(10, left), earth, center - earth


planets = Planets(sys.argv[1] if len(sys.argv) > 1 else "de440s.bsp")
orbits, spread = table("orbits.csv"), {r["object"]: r for r in table("covariances.csv")}
names, pairs = ("x", "y", "z", "vx", "vy", "vz"), [(i, j) for i in range(6) for j in range(i + 1)]
epoch = float(orbits[0]["epoch_jd_tdb"])
warnings.simplefilter("ignore")
days = Time(FIRST, scale="utc") + np.arange(0, DAYS, EVERY) * 1.0              # days
days.format = "isot"
jd = days.tdb.jd
around = np.concatenate([neighbors(np.array([float(r[k]) for k in names])) for r in orbits])      # each orbit and 12 close to it
ra, dec, line, from_sun, earth, jupiter = sky(around, epoch, jd, planets)
later = sky(around[::13], epoch, jd + 1 / 24, planets)                         # one hour later, for the motion
rows = []
for n, r in enumerate(orbits):
    c = np.zeros((6, 6))
    for i, j in pairs:
        c[i, j] = c[j, i] = float(spread[r["object"]]["cov_%s_%s" % (names[i], names[j])])
    east = (ra[13 * n:13 * n + 13] - ra[13 * n]) * np.cos(np.radians(dec[13 * n])) * 3600
    north = (dec[13 * n:13 * n + 13] - dec[13 * n]) * 3600
    for k in range(len(jd)):
        s = slope(np.stack([east[:, k], north[:, k]], 1))
        size, axis = np.linalg.eigh(s @ c @ s.T)
        d, q = np.linalg.norm(line[13 * n, k]), np.linalg.norm(from_sun[13 * n, k])
        phase = np.degrees(np.arccos(line[13 * n, k] @ from_sun[13 * n, k] / (d * q)))
        u, j = line[13 * n, k] / d, jupiter[k] / np.linalg.norm(jupiter[k])
        rows.append([r["object"], days[k].value[:10], "%.5f" % ra[13 * n, k], "%+.5f" % dec[13 * n, k],
                     "%.2f" % np.sqrt(size[1]), "%.2f" % np.sqrt(size[0]), "%.0f" % (np.degrees(np.arctan2(axis[0, 1], axis[1, 1])) % 180),
                     "%+.3f" % ((later[0][n, k] - ra[13 * n, k]) * np.cos(np.radians(dec[13 * n, k])) * 60),
                     "%+.3f" % ((later[1][n, k] - dec[13 * n, k]) * 60), "%.1f" % (float(r["h_r"]) + 5 * np.log10(d * q) + 0.044 * phase),
                     "%.0f" % (np.degrees(np.arccos(min(1, u @ j))) * 60)])
with open("ephemeris_2027.csv", "w", encoding="utf-8", newline="") as f:
    f.write("# Copyright (c) 2026 Mars Projects LLC. CC BY 4.0. Made by ephemeris_2027.py. Places at 0h UTC, J2000, from the center of the "
            "Earth. Error: ellipse of 1 sigma, its long axis counted from north through east. Motion: arcsec per minute on the sky. "
            "Brightness: about, in r; single objects vary by a few tenths.\n")
    out = csv.writer(f, lineterminator="\n")
    out.writerow(["object", "date_utc", "ra_deg", "dec_deg", "error_long_arcsec", "error_short_arcsec", "error_angle_deg",
                  "motion_east", "motion_north", "mag_r", "from_jupiter_arcmin"])
    out.writerows(rows)
print("%d places of %d objects -> ephemeris_2027.csv" % (len(rows), len(orbits)))
