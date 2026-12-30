#!/usr/bin/env python3
"""How far to move one published ATLAS position, so that it stands among the stars of its own day.

    python3 correct.py CODE DATE RA DEC
    python3 correct.py T05 2026-01-01 01:06:49.0 -32:39:36
    python3 correct.py T05 2026-01-01 16.704 -32.660

CODE  the telescope: T05, T08, M22, W68 or R17
DATE  the day of the picture, in UTC. A fraction or a time is fine: 2026-01-01.5 or "2026 01 01.5" or 2026-01-01T12:00:00Z
RA    right ascension, as hours:minutes:seconds or as decimal degrees
DEC   declination, as degrees:minutes:seconds or as decimal degrees

Only for positions that name Gaia's second star list (letter V in the Minor Planet Center's lists).
Plain Python 3, no extra packages. Needs star_motions_measured.csv beside it. Until 30 December 2026 this program used star_motions.csv.
"""
import csv
import datetime
import math
import os
import sys

CODES = ("T05", "T08", "M22", "W68", "R17")
STARS_STAND_AT = 2015.5
HERE = os.path.dirname(os.path.abspath(__file__))


def direction(ra, dec):
    """a place on the sky (degrees) as a unit vector"""
    a, d = math.radians(ra), math.radians(dec)
    return math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d)


def load(path=os.path.join(HERE, "star_motions_measured.csv")):
    """the 768 parts of the sky: number, middle (degrees), mean star motion east and north (thousandths of an arcsecond a year)"""
    with open(path, newline="") as f:
        rows = [[float(x) for x in r] for r in list(csv.reader(f))[1:]]
    return [(int(r[0]), r[1], r[2], r[3], r[4], direction(r[1], r[2])) for r in rows]


def nearest(cells, ra, dec):
    """the part of the sky whose middle lies nearest"""
    x, y, z = direction(ra, dec)
    return max(cells, key=lambda c: c[5][0] * x + c[5][1] * y + c[5][2] * z)


def correction(cells, ra, dec, year):
    """what to ADD to the published position: arcseconds to the east (measured along the sky) and to the north"""
    c = nearest(cells, ra, dec)
    t = year - STARS_STAND_AT
    return c[3] * t / 1000, c[4] * t / 1000


def year_of(text):
    """2026-01-01.5, or as the Minor Planet Center writes it, 2026 01 01.5 or 2026-01-01T12:00:00Z -> 2026.0"""
    day, _, clock = text.strip().upper().rstrip("Z").partition("T")
    day, _, part = "-".join(day.split()).partition(".")
    d = datetime.date.fromisoformat(day)
    part = sum(float(x) / 24 / 60 ** i for i, x in enumerate(clock.split(":"))) if clock else float("0." + (part or "0"))
    return 2000 + ((d - datetime.date(2000, 1, 1)).days - 0.5 + part) / 365.25


def degrees(text, hours):
    """hours:minutes:seconds or degrees:minutes:seconds or a decimal number, as degrees. The sign is read from the text, so -00 stays south"""
    p = text.strip().replace(":", " ").split()
    if len(p) == 1:
        return float(p[0])
    v = sum(abs(float(x)) / 60 ** i for i, x in enumerate(p)) * (15 if hours else 1)
    return -v if text.strip().startswith("-") else v


def written(ra, dec):
    """a place as text"""
    s = round((ra % 360) / 15 * 3600, 4)
    a = "%02d:%02d:%07.4f" % (s // 3600 % 24, s % 3600 // 60, s % 60)
    s = round(abs(dec) * 3600, 3)
    return a, "%s%02d:%02d:%06.3f" % ("-" if dec < 0 else "+", s // 3600, s % 3600 // 60, s % 60)


def move(ra, dec, east, north):
    """a place (degrees) after a small step in arcseconds"""
    return ra + east / 3600 / math.cos(math.radians(dec)), dec + north / 3600


def main(argv):
    if len(argv) != 4:
        raise SystemExit(__doc__)
    code, date = argv[0].upper(), argv[1]
    if code not in CODES:
        raise SystemExit("This table is only for the ATLAS telescopes " + ", ".join(CODES) + ".")
    year, ra, dec = year_of(date), degrees(argv[2], True), degrees(argv[3], False)
    if not -90 <= dec <= 90:
        raise SystemExit("The declination has to lie between -90 and +90 degrees.")
    if year < 2018.84:
        raise SystemExit("ATLAS names Gaia's second star list since November 2018. This table isn't for older positions.")
    if year >= 2027:
        print("Careful: we checked ATLAS up to the end of 2026. Look first whether it still measures the same way.")
    east, north = correction(load(), ra, dec, year)
    new = move(ra, dec, east, north)
    print("%.2f years after mid-2015" % (year - STARS_STAND_AT))
    print("add %+.3f arcseconds to the east (%+.4f seconds of right ascension) and %+.3f arcseconds to the north"
          % (east, east / 15 / math.cos(math.radians(dec)), north))
    print("published  %s  %s" % written(ra, dec))
    print("corrected  %s  %s" % written(*new))


if __name__ == "__main__":
    main(sys.argv[1:])
