# Copyright (c) 2026 Mars Projects LLC. MIT License.
"""The paths that were searched in left_out_seasons.csv, calculated again from the position files alone.

    python season_paths.py [de440s.bsp]

For every season left out: how well the other seasons give the place, how far the farthest of the searched paths lies
from my positions, and the share of the paths that lie within 1 arcsec of them on every night. That share is the chance
that a path picked at random passes the test. Only a test whose farthest path is 1 arcsec away or more could fail.
Prints one line per season and the sums. Writes nothing. Takes 2 to 12 minutes. Seasons that left_out_seasons.csv calls
"not tested" are left out, and so is a night that the search left out (night_not_searched_utc).

The paths: all places within twice the error, along the two longest directions of the error, in steps of at most 0.3
arcsec; the second direction only where its error is above 0.15 arcsec. Errors are made larger where the misfit of the
other positions is larger than expected. Places that are known no better than 15 arcsec were not searched.
"""
import csv
import os
import sys
from datetime import date

import numpy as np

from jupiter_orbit import HERE, Fit, Planets, Positions, read_positions, read_start

GAP, LOOSE, STEP, SECOND, LIMIT = 120, 15, 0.3, 0.15, 1.0             # days; then arcsec


def apart(a, b):
    """Days between two dates (a night that runs over midnight has two)."""
    return abs((date.fromisoformat(a) - date.fromisoformat(b)).days)


def groups(items, days, gap):
    """Splits a list wherever two neighbors are more than gap days apart."""
    out = []
    for i in items:
        if out and days[i] - days[out[-1][-1]] <= gap:
            out[-1].append(i)
        else:
            out.append([i])
    return out


def searched(rows, season, days, start, planets, not_searched):
    """(error of the place, distance of the farthest path, share of the paths within the limit); blank: not searched"""
    fit = Fit(Positions([r for i, r in enumerate(rows) if i not in season], planets), *start)
    off, covariance = fit.at(Positions([rows[i] for i in season], planets))
    covariance = covariance * max(1, fit.misfit / max(fit.free, 1))
    nights = [n for n in groups(season, days, 0.5) if rows[n[0]]["obsTime"][:10] != not_searched]
    average = np.zeros((2 * len(nights), 2 * len(season)))            # the two positions of a night count together
    for n, night in enumerate(nights):
        for i in night:
            k = season.index(i)
            average[2 * n, 2 * k] = average[2 * n + 1, 2 * k + 1] = 1 / len(night)
    off, covariance = (average @ off.ravel()).reshape(-1, 2), average @ covariance @ average.T
    size, direction = np.linalg.eigh(covariance)
    first, second = [(np.sqrt(max(size[k], 0)) * direction[:, k]).reshape(-1, 2) for k in (-1, -2)]
    known, width = np.hypot(*first.T).max(), np.hypot(*second.T).max()
    if known > LOOSE:
        return known, None, None
    a = np.linspace(-2, 2, 2 * max(1, int(np.ceil(2 * known / STEP))) + 1)
    b = np.linspace(-2, 2, 2 * int(np.ceil(2 * width / STEP)) + 1) if width > SECOND else np.zeros(1)
    a, b = (x.ravel()[:, None, None] for x in np.meshgrid(a, b))
    distance = np.hypot(*np.moveaxis(off + a * first + b * second, 2, 0)).max(1)
    return known, distance.max(), (distance < LIMIT).mean()


if __name__ == "__main__":
    planets, start = Planets(sys.argv[1] if len(sys.argv) > 1 else "de440s.bsp"), read_start()
    could_fail = []
    with open(os.path.join(HERE, "left_out_seasons.csv"), encoding="utf-8") as f:
        table = list(csv.DictReader(line for line in f if line[0] != "#"))
    print("object  season      place known to  farthest path  share within 1 arcsec")
    for name, rows in read_positions().items():
        days = Positions(rows, planets).jd
        best = Fit(Positions(rows, planets), *start[name]).state, start[name][1]
        for season in groups(range(len(rows)), days, GAP):
            night = rows[season[0]]["obsTime"][:10]
            line = min((r for r in table if r["object"] == name), key=lambda r: apart(r["first_night_utc"], night))
            if line["result"].startswith("not tested"):
                print("%-6s  %s  %s" % (name, night, line["result"]), flush=True)
                continue
            known, far, share = searched(rows, list(season), days, best, planets, line["night_not_searched_utc"])
            head = "%-6s  %s  %9.2f arcsec" % (name, night, known)
            print(head + ("  not searched" if far is None else "  %6.2f arcsec  %16.2f" % (far, share)), flush=True)
            if far is not None and far >= LIMIT:
                could_fail.append(share)
    print("\n%d tests could fail. If the paths were picked at random, %.1f of them would pass." % (len(could_fail), sum(could_fail)))
