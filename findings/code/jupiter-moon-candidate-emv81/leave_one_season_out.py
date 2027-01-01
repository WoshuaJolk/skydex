# Copyright (c) 2027 Mars Projects LLC. MIT License.
"""Leaves out one season at a time, fits the orbit to the other positions, and looks how far the positions of that
season lie from it.

    python leave_one_season_out.py [de440s.bsp]

A season is a set of nights without a gap of more than 120 days. Prints one line per season and writes
seasons_left_out.csv to the current folder: for every position the distance to expect from the errors and the distance found.
Takes a few seconds.
"""
import csv
import sys

import numpy as np

from jupiter_orbit import Fit, Planets, Positions, chance, read_positions, read_start

GAP = 120                                                             # days
TOO_LOOSE = 60                                                        # arcsec: a place known no better than this is no test
JANUARY = {"stn": "500", "obsTime": "2027-01-15T00:00:00Z", "ra": 147.83, "dec": 13.68, "rmsRA": 1, "rmsDec": 1}      # roughly there


def seasons(rows, planets):
    days, out = Positions(rows, planets).jd, [[0]]
    for i in range(1, len(rows)):
        if days[i] - days[i - 1] > GAP:
            out.append([])
        out[-1].append(i)
    return out


planets = Planets(sys.argv[1] if len(sys.argv) > 1 else "de440s.bsp")
start, chart, chances, later, count = read_start(), [], [], [], 0
january = Positions([JANUARY], planets)
print("One season left out, the orbit fitted to the other positions of the same object\n")
print("object  season  positions  distance from that orbit  place known to (1 sigma, longest axis)  chance")
for name, rows in read_positions().items():
    state, epoch = Fit(Positions(rows, planets), *start[name]).state, start[name][1]
    for season in seasons(rows, planets):
        count += 1
        left_out = Positions([rows[i] for i in season], planets)
        fit = Fit(Positions([r for i, r in enumerate(rows) if i not in season], planets), state, epoch)
        off, covariance = fit.at(left_out)
        blocks = [covariance[2 * i:2 * i + 2, 2 * i:2 * i + 2] for i in range(left_out.n)]
        known = max(np.sqrt(np.linalg.eigvalsh(b)[1]) for b in blocks)
        head = "%s    %s   %5d      " % (name, rows[season[0]]["obsTime"][:4], left_out.n)
        if known > TOO_LOOSE:
            print(head + "no test: without this season the place is only known to about %.0f arcmin" % (known / 60))
            continue
        distance = np.hypot(*off.T)
        later.append((rows[season[0]]["obsTime"][:4], np.sqrt(np.linalg.eigvalsh(fit.at(january)[1])[1])))
        chances.append((chance(off.ravel(), covariance + np.diag(left_out.error.ravel() ** 2)), name, head.split()[1]))
        print(head + "%5.2f to %.2f arcsec      %7.2f arcsec   %26.2f" % (distance.min(), distance.max(), known, chances[-1][0]))
        for i, b in enumerate(blocks):
            expected = np.sqrt(np.trace(b) + (left_out.error[i] ** 2).sum())
            chart.append([left_out.rows[i]["trkSub"], left_out.rows[i]["obsTime"], "%.2f" % distance[i], "%.2f" % expected])
print("\nchance: how often a true orbit would miss the season by this much or more, with the errors of the positions included")
for year, error in later:
    print("Without %s, the place on January 15, 2027 would be known to %.1f arcsec" % (year, error))
print("%d of %d seasons tested. The smallest chance is %.2f (%s in %s)." % (len(chances), count, *min(chances)))
ratio = [float(c[2]) / float(c[3]) for c in chart]
print("Of %d positions, %d lie closer than expected (root mean square), %d farther, %d more than twice as far." % (
    len(chart), sum(r <= 1 for r in ratio), sum(r > 1 for r in ratio), sum(r > 2 for r in ratio)))

with open("seasons_left_out.csv", "w", encoding="utf-8", newline="") as f:
    f.write("# Copyright (c) 2027 Mars Projects LLC. CC BY 4.0. Made by leave_one_season_out.py: the orbit fitted without one season, against the positions of "
            "that season. expected: root of the squares of both errors, that of the calculated place and that of the position.\n")
    out = csv.writer(f, lineterminator="\n")
    out.writerow(["label", "time_utc", "distance_arcsec", "expected_arcsec"])
    out.writerows(chart)
