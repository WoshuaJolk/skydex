"""Compare Juno's Horizons track with extracted sources on Tartu plate 1995."""

import csv
import math
from collections import defaultdict
from datetime import datetime

from audit_plate_dates import DATA, julian_date, read_rows, sun_altitude


def ephemeris():
    text = (DATA / "juno_horizons.txt").read_text(encoding="utf-8")
    block = text.split("$$SOE", 1)[1].split("$$EOE", 1)[0].strip()
    for line in csv.reader(block.splitlines(), skipinitialspace=True):
        when = datetime.strptime(line[0].strip(), "%Y-%b-%d %H:%M")
        # At transit Horizons replaces the two visibility columns with one flag.
        ra, dec, dra, ddec, _, elevation, _, _ = map(float, line[-9:-1])
        sun = sun_altitude(julian_date(when), 58.3797, 26.7216)
        yield when, ra, dec, dra, ddec, elevation, sun


def best_by_night(positions, sources, shift):
    best = {}
    for when, ra, dec, dra, ddec, elevation, sun in positions:
        if elevation <= 10 or sun >= -6:
            continue
        scale = 3600 * math.cos(math.radians(dec))
        speed = math.hypot(dra, ddec)
        target_x = -shift * ddec / speed
        target_y = shift * dra / speed
        for source in sources:
            x = (float(source["ra_icrs"]) - ra) * scale
            y = (float(source["dec_icrs"]) - dec) * 3600
            distance = math.hypot(x - target_x, y - target_y)
            sigma = max(5, float(source["ra_error"] or 0), float(source["dec_error"] or 0))
            score = -0.5 * (distance / sigma)**2
            day = when.date()
            if day not in best or score > best[day][0]:
                best[day] = (score, when, distance, source["source_id"])
    return best


def main():
    positions = list(ephemeris())
    sources = defaultdict(list)
    for source in read_rows("juno_sources"):
        if not source["gaiaedr3_id"]:
            sources[source["solution_num"]].append(source)
    shifts = [sign * value for sign in (-1, 1) for value in range(30, 101, 10)]
    for solution, entries in sorted(sources.items()):
        print(f"Solution {solution}: {len(entries)} sources without a Gaia match")
        best = best_by_night(positions, entries, 0)
        scores = sorted(best.values(), reverse=True)
        for day, (score, when, distance, source_id) in sorted(best.items()):
            print(f"  {day}: {when:%H:%M} UT, {distance:.2f} arcsec, "
                  f"log likelihood {score:.2f}, source {source_id}")
        if len(scores) >= 2:
            print(f"  best night lead: {scores[0][0] - scores[1][0]:.2f} log likelihood")
            nulls = [max(value[0] for value in best_by_night(positions, entries, shift).values())
                     for shift in shifts]
            print(f"  {sum(score >= scores[0][0] for score in nulls)}/{len(nulls)} "
                  "offset tracks at least as close by likelihood")
    if not sources:
        print("No extracted source without a Gaia match in the query window")


if __name__ == "__main__":
    main()
