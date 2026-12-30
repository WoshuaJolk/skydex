#!/usr/bin/env python3
"""Counts the numbers of the page and of the README again, from the tables in this folder.  python3 check.py  (plain Python 3, a few seconds, no network)"""
import csv
import math
import os
import random
from collections import defaultdict

import correct

HERE = os.path.dirname(os.path.abspath(__file__))
ATLAS = correct.CODES
wrong = [0, 0]


def table(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def say(what, value, digits, page):
    """prints a number and whether it rounds to the one on the page"""
    value += math.copysign(1e-9, value)
    same = abs(round(value, digits) - page) < 1e-7
    wrong[0] += 1
    wrong[1] += not same
    print("  %-78s %10.*f  %s" % (what, digits, value, "as on the page" if same else "PAGE SAYS %s" % page))


def drawn(what, value, digits, page):
    """the same for an error that comes from random draws: it changes a little with the random numbers"""
    same = abs(value - page) < .15 * page
    wrong[0] += 1
    wrong[1] += not same
    print("  %-78s %10.*f  %s" % (what, digits + 1, value, "page: %s, within the luck of the draw" % page if same else "PAGE SAYS %s" % page))


def head(text):
    print("\n" + text)


def middle(pairs):
    """median of (value, weight)"""
    pairs, s = sorted(pairs), 0
    half = sum(w for _, w in pairs) / 2
    for v, w in pairs:
        s += w
        if s >= half:
            return v


SKY = correct.load()
CELL = {c[0]: c for c in SKY}
ROWS = [(r["station"], int(r["year"]), int(r["cell"]), int(r["positions"]), float(r["mean_time"]), float(r["east_mas"]), float(r["north_mas"]))
        for n in ("cells_atlas_hawaii.csv", "cells_atlas_south_and_tenerife.csv", "cells_other_telescopes.csv") for r in table(n)]


def slopes(points):
    """points: (group, weight, y, x1) or (group, weight, y, x1, x2). Least squares with one constant for each group; returns the slopes"""
    s = defaultdict(lambda: [0.0] * 9)
    two = len(points[0]) == 5
    for p in points:
        a, w, y, x = s[p[0]], p[1], p[2], p[3]
        z = p[4] if two else 0.0
        for i, v in enumerate((1, y, x, z, x * x, x * y, x * z, z * z, z * y)):
            a[i] += w * v
    xx = xy = xz = zz = zy = 0.0
    for n, y, x, z, a, b, c, d, e in s.values():
        if n > 0:
            xx += a - x * x / n
            xy += b - x * y / n
            xz += c - x * z / n
            zz += d - z * z / n
            zy += e - z * y / n
    if not two:
        return (xy / xx,)
    q = xx * zz - xz * xz
    return (xy * zz - zy * xz) / q, (zy * xx - xy * xz) / q


def points(rows, kind="part", motion=lambda r: CELL[r[2]][3:5], since=2015.5):
    """the model: distance from Gaia's path = constant of the telescope - PART x star motion x (time - since)"""
    out = []
    for r in rows:
        m, t = motion(r), r[4] - since
        for j in (0, 1):
            g = (r[0], j)
            if kind == "part":
                out.append((g, r[3], r[5 + j], -m[j] * t))
            elif kind == "year":
                out.append((g, r[3], r[5 + j] + m[j] * t, m[j]))
            else:
                out.append((g, r[3], r[5 + j], -m[j] * t, m[j]))
    return out


at = [r for r in ROWS if r[0] in ATLAS]

head("1. Part of the star motion that is missing (1 = all, 0 = none)")
T = {r["station"]: r for r in table("telescopes.csv")}
for s, p1, p2 in (("T05", .93, .93), ("T08", .96, .94), ("M22", .98, .96), ("W68", .99, .98), ("R17", .93, .92), ("G96", .03, .03), ("F51", .03, .02), ("F52", .12, .12), ("V00", .00, .17)):
    say(T[s]["name"] + ", from all positions (copied from telescopes.csv)", float(T[s]["part_missing"]), 2, p1)
    say(T[s]["name"] + ", counted here from the small tables", slopes(points([r for r in ROWS if r[0] == s]))[0], 2, p2)
say("positions of the five ATLAS telescopes", sum(int(T[s]["positions"]) for s in ATLAS), 0, 921927)
say("positions of all nine telescopes", sum(int(r["positions"]) for r in T.values()), 0, 1202426)
say("largest difference of the second program", max(abs(float(r["part_missing"]) - float(r["part_missing_second_program"])) for r in T.values()), 2, .01)

head("2. The year in which ATLAS's stars stand")
say("if the motion is missing in full (all positions: 2015.62 +- 0.07)", 2015.5 + slopes(points(at, "year"))[0], 2, 2015.69)
late = [r for r in at if r[1] >= 2019]
a, b = slopes(points(late, "both"))
say("amount and year both free, from 2019 on: amount", a, 2, .88)
say("amount and year both free, from 2019 on: year", 2015.5 + b / a, 1, 2014.7)

head("3. The map of the star motions turned around the sky (T05 and T08)")
hawaii, best = [r for r in at if r[0] in ("T05", "T08")], []
for turn in (0, 60, 120, 180, 240, 300):
    away = {c[0]: correct.nearest(SKY, c[1] + turn, c[2])[3:5] for c in SKY}
    k = slopes(points(hawaii, motion=lambda r: away[r[2]]))[0]
    print("  turned by %3d degrees: %5.2f" % (turn, k))
    best += [k] if turn else []
say("largest of the five turned ones (all positions: 0.47)", max(best), 2, .53)

head("4. Years of star motion that are missing, year by year (years.csv, from all positions)")
Y = table("years.csv")


def years(column, first, last):
    return [float(r[column]) for r in Y if r[column] and first <= int(r["year"]) <= last]


say("ATLAS Hawaii 2019", years("atlas_hawaii", 2019, 2019)[0], 1, 4.2)
say("ATLAS Hawaii 2026", years("atlas_hawaii", 2026, 2026)[0], 1, 10.7)
say("ATLAS South Africa, Chile and Tenerife 2026", years("atlas_south_africa_chile_tenerife", 2026, 2026)[0], 1, 10.3)
say("stars that stand still since mid-2015, at the end of 2026", 2027 - 2015.5, 1, 11.5)
say("Mt. Lemmon since 2019, least", min(years("mt_lemmon", 2019, 2026)), 1, -.2)
say("Mt. Lemmon since 2019, most", max(years("mt_lemmon", 2019, 2026)), 1, 1.5)
say("Mt. Lemmon since 2019 without 2025, most", max(years("mt_lemmon", 2019, 2024) + years("mt_lemmon", 2026, 2026)), 1, .9)
say("Pan-STARRS 2018 to 2023, least", min(years("pan_starrs", 2018, 2023)), 1, 1.1)
say("Pan-STARRS 2018 to 2023, most", max(years("pan_starrs", 2018, 2023)), 1, 3.7)
say("Pan-STARRS since 2024, farthest from zero", max(map(abs, years("pan_starrs", 2024, 2026))), 1, .3)

head("5. Size of the shift")
now = [(math.hypot(*CELL[r[2]][3:5]) * (r[4] - 2015.5), r[3]) for r in at if r[1] == 2026]
say("typical ATLAS position of 2026, arcseconds", middle(now) / 1000, 2, .08)
size = sorted((math.hypot(c[3], c[4]), c[0]) for c in SKY)
say("largest of the 768 parts of the sky in mid-2026, arcseconds", size[-1][0] * 11 / 1000, 2, .16)
print("  that part lies at right ascension %.1f, declination %.1f degrees" % CELL[size[-1][1]][1:3])
say("smallest of the 768 parts of the sky in mid-2026, arcseconds", size[0][0] * 11 / 1000, 3, .004)
say("middle star motion of the 768 parts, arcseconds a year", size[384][0] / 1000, 3, .007)
say("0.08 arcseconds at a tenth of the distance to the Sun, kilometers", .08 / 206264.8 * 149597870.7 * .1, 0, 6)
say("width of one of the 768 parts, degrees", math.sqrt(4 * math.pi / 768) * 180 / math.pi, 0, 7)
w = [abs(math.hypot(CELL[c[0]][3] - n[3], CELL[c[0]][4] - n[4])) * 11 / 1000 for c in SKY for n in [sorted(SKY, key=lambda q: -sum(u * v for u, v in zip(q[5], c[5])))[1]]]
w.sort()
say("neighboring parts differ in 2026 by, middle, arcseconds", w[384], 2, .01)
say("one in ten neighbors differs in 2026 by more than, arcseconds", w[int(.9 * 768)], 2, .03)

head("6. Mean shift of ATLAS from 2024 to 2026, arcseconds")
new = [r for r in at if r[1] >= 2024]
n = sum(r[3] for r in new)
for j, name, before, after in ((0, "east", .01, 0.), (1, "north", .05, 0.)):
    say("to the " + name + ", as published", sum(r[3] * r[5 + j] for r in new) / n / 1000, 2, before)
    left = sum(r[3] * (r[5 + j] + CELL[r[2]][3 + j] * (r[4] - 2015.5)) for r in new) / n / 1000
    say("to the " + name + ", star motions put back", left, 2, after)
    print("     that is %.4f, within the 0.002 of the page: %s" % (left, "yes" if abs(left) <= .002 else "NO"))

head("7. Near the ecliptic (within 10 degrees), mid-2026: what to ADD, in thousandths of an arcsecond")
tilt, bins = math.radians(23.4393), defaultdict(list)
for c in SKY:
    ra, dec = math.radians(c[1]), math.radians(c[2])
    if abs(math.degrees(math.asin(math.sin(dec) * math.cos(tilt) - math.cos(dec) * math.sin(tilt) * math.sin(ra)))) < 10:
        bins[int(c[1] / 30)].append(c)
page = ((55, -84, 101, 87, 121), (50, -71, 87, 68, 110), (22, -46, 51, 38, 74), (-4, -40, 40, 27, 65), (-50, -58, 77, 55, 99), (-82, -75, 111, 93, 142),
        (-110, -60, 125, 99, 143), (-73, -55, 91, 71, 115), (-33, -53, 62, 51, 80), (-10, -51, 52, 45, 69), (11, -78, 79, 66, 95), (46, -89, 100, 82, 123))
for i in range(12):
    e, no = (sum(c[j] for c in bins[i]) / len(bins[i]) * 11 for j in (3, 4))
    one = [math.hypot(c[3], c[4]) * 11 for c in bins[i]]
    for name, v, p in zip(("east", "north", "size", "smallest single part", "largest single part"), (e, no, math.hypot(e, no), min(one), max(one)), page[i]):
        say("right ascension %d to %d hours, %s" % (2 * i, 2 * i + 2, name), v, 0, p)

head("8. The worked example")
ra, dec = correct.degrees("01:06:49.0", True), correct.degrees("-32:39:36", False)
year = correct.year_of("2026-01-01")
e, no = correct.correction(SKY, ra, dec, year)
c = correct.nearest(SKY, ra, dec)
say("years since mid-2015", year - 2015.5, 1, 10.5)
say("star motion there to the east, thousandths of an arcsecond a year", c[3], 1, 11.)
say("star motion there to the north", c[4], 1, -7.3)
say("add to the east, arcseconds", e, 3, .116)
say("add to the right ascension, seconds", e / 15 / math.cos(math.radians(dec)), 4, .0092)
say("add to the north, arcseconds", no, 3, -.076)
print("  published %s %s" % correct.written(ra, dec))
print("  corrected %s %s" % correct.written(*correct.move(ra, dec, e, no)))
E8 = table("eight_pictures.csv")
say("ATLAS's own picture of that place and day: stars stand off to the east by", float(E8[0]["stands_east_mas"]) / 1000, 3, -.105)
say("ATLAS's own picture of that place and day: stars stand off to the north by", float(E8[0]["stands_north_mas"]) / 1000, 3, .068)

head("9. The stars in the pictures of ATLAS and Mt. Lemmon")
PICS = [(r["telescope"], float(r["year"]) - 2015.5, (float(r["east_mas"]), float(r["north_mas"])), (float(r["motion_east_mas_per_year"]), float(r["motion_north_mas_per_year"]))) for r in table("pictures.csv")]


def fit(pics, often, kind):
    """one constant for each telescope and direction, one slope; pictures far off count less"""
    weight = list(map(float, often))
    for _ in range(15):
        pts = [((p[0], j), w, p[2][j] + (p[3][j] * p[1] if kind == "year" else 0), p[3][j] if kind == "year" else -p[3][j] * p[1]) for p, w in zip(pics, weight) for j in (0, 1)]
        k = slopes(pts)[0]
        s = defaultdict(lambda: [0.0, 0.0])
        for g, w, y, x in pts:
            s[g][0] += w
            s[g][1] += w * (y - k * x)
        off = [math.hypot(*(y - k * x - s[g][1] / s[g][0] if s[g][0] else 0.0 for g, w, y, x in pts[2 * i:2 * i + 2])) for i in range(len(pics))]
        q = sorted(h * h for h, o in zip(off, often) if o)
        q = math.sqrt((q[(len(q) - 1) // 2] + q[len(q) // 2]) / 2 / 1.386)
        weight = [o * min(1.0, 2.5 * q / max(h, 1e-9)) for h, o in zip(off, often)]
    return k


def with_error(pics, kind="part", draws=1000):
    random.seed(7)
    groups = defaultdict(list)
    for i, p in enumerate(pics):
        groups[p[0]].append(i)
    ks = []
    for _ in range(draws):
        often = [0] * len(pics)
        for g in groups.values():
            for i in random.choices(g, k=len(g)):
                often[i] += 1
        ks.append(fit(pics, often, kind))
    m = sum(ks) / draws
    return fit(pics, [1] * len(pics), kind), math.sqrt(sum((k - m) ** 2 for k in ks) / draws)


atlas = [p for p in PICS if p[0].startswith("ATLAS")]
lemmon = [p for p in PICS if not p[0].startswith("ATLAS")]
new = [p for p in atlas if p[1] >= 8.5]
say("pictures of ATLAS", len(atlas), 0, 48)
say("of these since 2024", len(new), 0, 32)
say("pictures of Mt. Lemmon", len(lemmon), 0, 14)
k, e = with_error(new)
say("ATLAS since 2024, part missing", k, 2, .94)
drawn("   its error", e, 2, .06)
k, e = with_error(atlas, "year")
say("all of ATLAS, year of the stars", 2015.5 + k, 2, 2015.68)
drawn("   its error", e, 2, .45)
k, e = with_error(lemmon)
say("Mt. Lemmon, part missing", k, 2, .12)
drawn("   its error", e, 2, .05)
single = {t: fit([p for p in atlas if p[0] == t], [1] * sum(p[0] == t for p in atlas), "part") for t in sorted({p[0] for p in atlas})}
print("  one telescope at a time: " + ", ".join("%s %.2f" % (t, v) for t, v in single.items()))
say("   smallest", min(single.values()), 2, .80)
say("   largest", max(single.values()), 2, 1.19)


def eight(rows):
    return slopes([((r["source"], j), 1, float(r["stands_%s_mas" % j]), -float(r["star_motion_%s_mas_per_year" % j]) * float(r["years_since_2015.5"])) for r in rows for j in ("east", "north")])[0]


out = [eight(E8[:i] + E8[i + 1:]) for i in range(8)]
say("eight more pictures of ATLAS, part missing", eight(E8), 2, .90)
say("   its error (one picture left out at a time)", math.sqrt(7 / 8 * sum((k - sum(out) / 8) ** 2 for k in out)), 2, .05)

head("10. Which star list ATLAS names, by month (letter U: Gaia's first, V: Gaia's second)")
letters = table("star_list_letters.csv")
for s in ("T05", "T08"):
    for month in ("2018-10", "2018-11", "2018-12", "2019-01"):
        print("  %s %s: %s" % (s, month, ", ".join("%s %s" % (r["letter"], r["positions"]) for r in letters if r["station"] == s and r["month"] == month)))
for s in ("M22", "W68", "R17"):
    print("  %s starts in %s" % (s, min(r["month"] for r in letters if r["station"] == s)))
say("positions with another letter than V since January 2019, all five telescopes", sum(int(r["positions"]) for r in letters if r["letter"] != "V" and r["month"] >= "2019-01"), 0, 0)

head("11. The Minor Planet Center's chart of 6 October 2025 (slide 22), read off its colors, arcseconds")
chart = {"T05": (.010, .042), "T08": (.012, .038), "M22": (.006, .047), "W68": (.012, .046)}
for s, v in chart.items():
    print("  %s: %+.3f to the east, %+.3f to the north" % (s, *v))
old = [r for r in at if 2019 <= r[1] <= 2025]
n = sum(r[3] for r in old)
for j, name, p in ((0, "east", .01), (1, "north", .04)):
    say("missing star motion alone, ATLAS positions of 2019 to 2025, to the " + name, sum(-r[3] * CELL[r[2]][3 + j] * (r[4] - 2015.5) for r in old) / n / 1000, 2, p)

head("12. Orbits at NEODyS: files of 102 asteroids, loaded on 23 December 2026")
neo = table("neodys_errors.csv")
n = sum(int(r["positions"]) for r in neo)
say("ATLAS positions with the letter V in them", n, 0, 8360)
say("smallest error given to one of them, arcseconds", min(float(r["error_east_arcsec"]) for r in neo), 1, .6)
say("of 100 positions have an error of 0.6 or 0.8", 100 * sum(int(r["positions"]) for r in neo if float(r["error_east_arcsec"]) in (.6, .8)) / n, 0, 85)
say("positions from which a shift for the star list was taken off", sum(int(r["positions"]) for r in neo if float(r["shift_taken_off_arcsec"])), 0, 0)

head("13. By the star list that the positions name: from all positions (copied from more_fits.csv), and counted here from years with one list only")
MORE, AGAIN = ({(r["test"], r["telescopes"], r["star_list"]): r for r in table(n)} for n in ("more_fits.csv", "more_fits_again.csv"))
A5 = " ".join(ATLAS)
# first list: counted from 2015.0. ATLAS on Hawaii in 2017 and 2018: 96 of 100 positions name it. Mt. Lemmon changed within 2018, so its groups mix both lists
for name, s, gaia, part, error, first, last, here in (("Mt. Lemmon", "G96", 1, .99, .08, 0, 0, 0), ("Pan-STARRS", "F51 F52", 1, .46, .01, 2018, 2022, .47), ("ATLAS", "T05 T08", 1, 1.11, .06, 2017, 2018, 1.12),
                                                      ("Mt. Lemmon", "G96", 2, .06, .01, 2019, 2026, .06), ("Pan-STARRS", "F51 F52", 3, .01, .01, 2024, 2026, 0.), ("ATLAS", A5, 2, .96, .01, 2019, 2026, .96)):
    r = MORE["by star list, counted from 2015.0" if gaia == 1 else "by star list", s, "Gaia %d" % gaia]
    say("%s, Gaia's list number %d, part missing" % (name, gaia), float(r["part_missing"]), 2, part)
    say("   its error", float(r["error"]), 2, error)
    if first:
        say("   counted here, %d to %d" % (first, last), slopes(points([q for q in ROWS if q[0] in s.split() and first <= q[1] <= last], since=2015. if gaia == 1 else 2015.5))[0], 2, here)
say("fits counted by both programs", len(MORE.keys() & AGAIN.keys()), 0, 31)
say("largest difference of the two programs, in errors", max(abs(float(r["part_missing"]) - float(AGAIN[k]["part_missing"])) / float(r["error"]) for k, r in MORE.items()), 1, 1.)
say("ATLAS positions that name Gaia's second list", int(MORE["by star list", A5, "Gaia 2"]["positions"]), 0, 864329)

head("14. Other causes allowed for (ATLAS with Gaia's second list, copied from more_fits.csv; counted here from 2019 on)")


def own_shift(group):
    return slopes([(group(r) + (j,), r[3], r[5 + j], -CELL[r[2]][3 + j] * (r[4] - 2015.5)) for r in late for j in (0, 1)])[0]


for test, part, error, group, here in (("own shift for each telescope and year", .97, .01, lambda r: (r[0], r[1]), .96), ("own shift for each telescope and part of the sky", .9, .02, lambda r: (r[0], r[2]), .9)):
    r = MORE[test, A5, "Gaia 2"]
    say(test, float(r["part_missing"]), 2, part)
    say("   its error", float(r["error"]), 2, error)
    say("   counted here", own_shift(group), 2, here)
clocks = [float(r["part_missing"]) for r in MORE.values() if r["test"].startswith("clock")]
say("clock error left free, telescope with the least", min(clocks), 2, .93)
say("clock error left free, telescope with the most", max(clocks), 2, .99)
r = MORE["until January 2020, while Gaia still measured the asteroids", A5, "Gaia 2"]
say("until January 2020", float(r["part_missing"]), 2, 1.05)
say("   its error", float(r["error"]), 2, .04)

print("\n%d numbers, %d not as on the page." % tuple(wrong))
raise SystemExit(1 if wrong[1] else 0)
