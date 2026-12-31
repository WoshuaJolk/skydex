# Copyright (c) 2026 Mars Projects LLC. MIT License.
"""One orbit around Jupiter through all positions of each object.

    python fit_orbits.py [de440s.bsp]

Reads the three position files and start.csv beside this program and JPL's planet file (from the current folder,
unless its path is given). Prints the orbits, the distance of every position from its orbit, and the places on
January 15, 2027. Writes orbits.csv to the current folder. Takes less than a minute.
"""
import csv
import sys

import numpy as np

from jupiter_orbit import ARCSEC, Fit, Planets, Positions, read_positions, read_start

DATE = "2027-01-15T00:00:00Z"


def width(positions, reflects=0.04):
    """Rough width (km) from the brightness, for a dark surface that reflects 4% of the light."""
    from_sun = positions.jupiter - positions.planets.place(10, positions.left)
    from_us = positions.jupiter - positions.observer
    r, d = np.linalg.norm(from_sun, axis=1), np.linalg.norm(from_us, axis=1)
    phase = np.degrees(np.arccos((from_sun * from_us).sum(1) / (r * d)))
    red = np.array([float(row["mag"]) for row in positions.rows])
    absolute = np.mean(red - 5 * np.log10(r * d) - 0.1 * phase) + 0.25          # 0.1 mag per degree; V - r = 0.25
    return 1329 / np.sqrt(reflects) * 10 ** (-absolute / 5)


def place_on(date, fit, planets):
    """Right ascension, declination (deg, J2000) from the center of the Earth; longest axis of the error (arcsec)."""
    row = {"stn": "500", "obsTime": date, "ra": 0, "dec": 0, "rmsRA": 1, "rmsDec": 1}
    spot = Positions([row], planets)
    line = (spot.jupiter - spot.observer)[0]                                    # Jupiter first, then the object
    for _ in range(3):
        row["ra"] = np.degrees(np.arctan2(line[1], line[0])) % 360
        row["dec"] = np.degrees(np.arcsin(line[2] / np.linalg.norm(line)))
        spot = Positions([row], planets)
        off, covariance = fit.at(spot)
        line = (spot.sight + off[:, :1] / ARCSEC * spot.east + off[:, 1:] / ARCSEC * spot.north)[0]
    return row["ra"], row["dec"], np.sqrt(np.linalg.eigvalsh(covariance)[-1])


planets = Planets(sys.argv[1] if len(sys.argv) > 1 else "de440s.bsp")
objects, start = read_positions(), read_start()
fits, table = {}, []
print("One orbit for each object, through all its positions (%d in all)\n" % sum(map(len, objects.values())))
print("object  positions  nights  years      size        e      tilt    period  rms     misfit       r     width  S/N")
print("                              million km               deg     days    arcsec                    km")
for name, rows in objects.items():
    fit = fits[name] = Fit(Positions(rows, planets), *start[name])
    (size, e, tilt, node, peri, anomaly, period), error = fit.elements()
    nights, years = len({r["trkSub"] for r in rows}), [r["obsTime"][:4] for r in rows]
    red, sn = np.mean([float(r["mag"]) for r in rows]), [10 ** float(r["logSNR"]) for r in rows]
    print("%s    %6d   %5d  %s-%s  %6.2f  %7.3f  %6.1f  %7.1f  %5.2f  %5.1f for %d  %5.1f  %4.1f  %.1f-%.1f" % (
        name, len(rows), nights, years[0], years[-1], size, e, tilt, period, fit.rms, fit.misfit, fit.free, red,
        width(fit.positions), min(sn), max(sn)))
    table.append([name, start[name][1], *("%.6g" % x for x in (size, error[0], e, error[1], tilt, error[2], node, peri,
                  anomaly, period)), *("%.12g" % x for x in fit.state), len(rows), nights,
                  "%.3f" % fit.rms, "%.3f" % fit.misfit, fit.free, "%.2f" % red])
print("""
size: half the long axis of the orbit. tilt: to the ecliptic; more than 90 degrees means backwards.
rms: distance from the orbit in each coordinate, root mean square.
misfit: sum of (distance / error)^2, and how large it should be about.
r: mean brightness. width: if the surface reflects 4% of the light. S/N: signal-to-noise of single positions.

Every position minus its orbit, arcsec""")
for name, fit in fits.items():
    for row, off, error in zip(objects[name], -fit.off, fit.positions.error[:, 0]):
        print("  %s  %s  %s  east %+.2f  north %+.2f  error %.2f  S/N %.1f" % (
            row["trkSub"], row["obsTime"][:16], row["stn"], *off, error, 10 ** float(row["logSNR"])))

print("\nPlaces on %s UTC from the center of the Earth, J2000" % DATE[:16].replace("T", " "))
for name, fit in fits.items():
    print("  %s  right ascension %.5f  declination %+.5f  uncertain by %.1f arcsec (1 sigma, longest axis)" % (
        name, *place_on(DATE, fit, planets)))

with open("orbits.csv", "w", encoding="utf-8", newline="") as f:
    f.write("# Copyright (c) 2026 Mars Projects LLC. CC BY 4.0. Made by fit_orbits.py. Orbits relative to the center of mass "
            "of the Jupiter system. Angles: ecliptic J2000. x to vz: ICRF axes, au and au per day.\n")
    out = csv.writer(f, lineterminator="\n")
    out.writerow(["object", "epoch_jd_tdb", "a_million_km", "a_error", "e", "e_error", "i_deg", "i_error", "node_deg", "peri_deg",
                  "mean_anomaly_deg", "period_days", "x", "y", "z", "vx", "vy", "vz", "positions", "nights", "rms_arcsec",
                  "misfit", "free", "mag_r"])
    out.writerows(table)
