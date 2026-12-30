#!/usr/bin/env python3
"""Potsdam plates in APPLAUSE DR4 (archive 1): checks the page's new times of batch C against a second clock reading, and works out times for 424 more rows.

    python3 check.py            counts the numbers of the follow-up again (not those of the first attempt at the order test) and compares the three tables with this calculation
    python3 check.py --write    writes the three tables

Plain Python 3, no network, a second or two. Needs potsdam_exposures.csv and written_starts.csv beside it and the page's own corrections_timing.csv.
"""
import csv
import math
import os
import random
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
PARENT = "applause-dr4-timing-transpose-midpoint-color-audit"
PAGE = os.path.join(HERE, "..", "..", "..", "..", "code", PARENT, "corrections_timing.csv")
STAR_CLOCK = 1.00273791                   # a star clock runs faster than an ordinary one by this factor
LAT, LON = 52.38056, 13.06417             # Potsdam, degrees north and east
wrong = [0, 0]


def say(what, value, page):
    """prints a number and whether it is the one in the text"""
    same = value == page
    wrong[0] += 1
    wrong[1] += not same
    print("  %-86s %s  %s" % (what, value, "as in the text" if same else "TEXT SAYS %s" % (page,)))


def rows(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def reading(text):
    """a star time such as 'ST 18:30' in seconds. None if it is blank or has no minutes, as 'ST' and 'ST 18'"""
    p = re.findall(r"\d+", text)
    return None if len(p) < 2 else sum(int(x) * 60 ** (2 - i) for i, x in enumerate(p[:3]))


def between(a, b):
    """ordinary seconds from star-clock reading a to the next time the star clock shows b"""
    return (b - a) % 86400 / STAR_CLOCK


def when(text):
    return datetime.fromisoformat(text)


def written(t):
    return (t + timedelta(milliseconds=500)).replace(microsecond=0).isoformat(" ")


def sun(t):
    """height of the Sun at Potsdam in degrees, good to about 0.1"""
    n = (t - datetime(2000, 1, 1, 12)).total_seconds() / 86400
    g = math.radians(357.528 + .9856003 * n)
    lon = math.radians(280.460 + .9856474 * n + 1.915 * math.sin(g) + .020 * math.sin(2 * g))
    tilt, lat = math.radians(23.439), math.radians(LAT)
    ra, dec = math.atan2(math.cos(tilt) * math.sin(lon), math.cos(lon)), math.asin(math.sin(tilt) * math.sin(lon))
    hour = math.radians(280.46062 + 360.98564737 * n + LON) - ra
    return math.degrees(math.asin(math.sin(lat) * math.sin(dec) + math.cos(lat) * math.cos(dec) * math.cos(hour)))


R = rows(os.path.join(HERE, "potsdam_exposures.csv"))
AUDIT = {r["exposure_id"]: r for r in rows(PAGE) if r["archive_id"] == "1"}
BLANK = [r for r in R if r["time_orig_start"].strip() == "ST" and r["ut_start"].endswith("00:00:00")]
IS_BLANK = {r["exposure_id"] for r in BLANK}

# A series: from an exposure with a written start up to the last written end before the next written start on the same plate.
plates = defaultdict(list)
for r in R:
    plates[r["plate_id"]].append(r)
series = []
for plate in plates.values():
    plate.sort(key=lambda r: int(r["exposure_num"]))
    first = [i for i, r in enumerate(plate) if reading(r["time_orig_start"]) is not None]
    for i, j in zip(first, first[1:] + [len(plate)]):
        ends = [k for k in range(i, j) if reading(plate[k]["time_orig_end"]) is not None]
        if ends:
            series.append(plate[i:ends[-1] + 1])

full = []                                 # with all lengths, and with a blank start
for s in series:
    if len(s) > 1 and all(r["exptime"] for r in s) and any(r["exposure_id"] in IS_BLANK for r in s):
        full.append(s)
nov21 = [s for s in full if s[0]["date_orig_start"] == "1937-11-21"]
full = [s for s in full if s not in nov21]


def spare(s, end=None):
    """seconds between the two readings that aren't filled with light"""
    return between(reading(s[0]["time_orig_start"]), reading(s[-1]["time_orig_end"]) if end is None else end) - sum(float(r["exptime"]) for r in s)


def fits(s, end=None):
    """0 to 10 minutes to spare for each gap. One minute is forgiven, because both readings are rounded to the minute"""
    return -60 <= spare(s, end) <= 600 * (len(s) - 1)


times = {}                                # exposure -> new middle, earliest, latest, series
for s in full:
    free, light, start = spare(s), 0., when(s[0]["ut_start"])
    for k, r in enumerate(s):
        half = float(r["exptime"]) / 2
        at = start + timedelta(seconds=light + half)            # middle if all exposures before it followed without a gap
        light += 2 * half
        if r["exposure_id"] in IS_BLANK:
            low, high = (0, free) if k < len(s) - 1 else (free, free)      # the last one is tied to the written end
            low, high = min(low, high) - 30, max(low, high) + 30           # the readings are rounded to the minute
            guess = free * k / (len(s) - 1)                                # equal gaps
            times[r["exposure_id"]] = (at + timedelta(seconds=guess), at + timedelta(seconds=low), at + timedelta(seconds=high), s, max(guess - low, high - guess) / 60)

BY_ID = {r["exposure_id"]: r for r in R}


def verdict(i):
    """result for one provisional row of the page, what to do, and our own middle"""
    r = BY_ID[i]
    if i in times:
        s = times[i][3]
        if fits(s):
            return "fits", "use", written(times[i][0]), ""
        return "misses by a minute", "use", written(times[i][0]), "%.1f minutes of light between readings %.1f minutes apart" % (sum(float(x["exptime"]) for x in s) / 60, between(reading(s[0]["time_orig_start"]), reading(s[-1]["time_orig_end"])) / 60)
    if r["plate_num"] == "5452":
        return "fits by hand", "use", written(HAND), "the length of exposure 4 is missing"
    if r["plate_num"] == "5480":
        return "contradicts", "hold back", "", "written end 'ST 18' without minutes; not before %s" % written(AFTER)
    return "can't be decided", "hold back", "", "star time or ordinary clock time?"


# plate 5452: one length is missing, so by hand
hand = next(s for s in series if s[0]["plate_num"] == "5452")
window = between(reading(hand[0]["time_orig_start"]), reading(hand[-1]["time_orig_end"]))
known = sum(float(r["exptime"] or 0) for r in hand)
HAND = when(hand[0]["ut_start"]) + timedelta(seconds=window - float(hand[-1]["exptime"]) / 2)
# plate 5480: the end has no minutes. The fourth exposure can't begin before the first three are over
p5480 = sorted((r for r in R if r["plate_num"] == "5480"), key=lambda r: int(r["exposure_num"]))
AFTER = when(p5480[0]["ut_start"]) + timedelta(seconds=sum(float(r["exptime"]) for r in p5480[:3]) + float(p5480[3]["exptime"]) / 2)

provisional = [i for i in AUDIT if AUDIT[i]["status"] == "provisional"]
confirmed = [i for i in AUDIT if AUDIT[i]["status"] == "confirmed"]
ONE = [dict(zip(("exposure_id", "plate_num", "exposure_num", "written_date", "page_ut_mid", "ut_mid_from_series", "result", "use", "note"),
                (i, BY_ID[i]["plate_num"], BY_ID[i]["exposure_num"], BY_ID[i]["date_orig_start"], AUDIT[i]["corrected_ut_mid"], v[2], v[0], v[1], v[3])))
       for i in provisional for v in [verdict(i)]]
new = [i for i in times if i not in AUDIT]
TWO = []
for i in new:
    r, (mid, low, high, s, off) = BY_ID[i], times[i]
    note = "" if fits(s) else "lengths add up to a minute more than the readings allow"
    TWO.append(dict(exposure_id=i, plate_id=r["plate_id"], plate_num=r["plate_num"], exposure_num=r["exposure_num"], object=r["object_name"], written_date=r["date_orig_start"],
                    series_start=s[0]["time_orig_start"], series_end=s[-1]["time_orig_end"], exptime_s=r["exptime"], listed_ut_mid=r["ut_mid"], new_ut_mid=written(mid),
                    earliest_ut_mid=written(low), latest_ut_mid=written(high), off_by_at_most_min="%.1f" % off, moved_h="%.2f" % ((mid - when(r["ut_mid"])).total_seconds() / 3600), note=note))

THREE = []
for s in full:
    a, b, light = s[0]["time_orig_start"], s[-1]["time_orig_end"], sum(float(r["exptime"]) for r in s) / 60
    span = between(reading(a), reading(b)) / 60
    THREE.append(dict(plate_num=s[0]["plate_num"], written_date=s[0]["date_orig_start"], series_start=a, series_end=b, exposures=len(s), min_between_readings="%.1f" % span, min_of_light="%.1f" % light,
                      light_if_no_gaps="%.1f" % span, s_to_spare_per_gap="%.0f" % (spare(s) / (len(s) - 1)), fits="yes" if fits(s) else "no"))

for name, table in (("provisional_191.csv", ONE), ("new_times_424.csv", TWO), ("series_188.csv", THREE)):
    path = os.path.join(HERE, name)
    if "--write" in sys.argv:
        with open(path, "w", newline="") as f:
            w = csv.DictWriter(f, table[0], lineterminator="\n")
            w.writeheader()
            w.writerows(table)
    say(name + " is the same as this calculation", rows(path) == [{k: str(v) for k, v in r.items()} for r in table], True)

print("\n1. The rows")
say("blank starts on archive 1, stored as 00:00:00 UT", len(BLANK), 773)
say("of these in the page's batch C: provisional, confirmed", (sum(i in IS_BLANK for i in provisional), sum(i in IS_BLANK for i in confirmed)), (191, 2))

print("\n2. The second clock reading")
say("series with a blank start, both readings and all lengths", len(full), 188)
say("in which the lengths fit", sum(map(fits, full)), 187)
gaps = sorted(spare(s) / (len(s) - 1) for s in full)
say("seconds to spare for each gap, middle", round((gaps[93] + gaps[94]) / 2), 59)
say("minutes to spare for each gap, most", round(gaps[-1] / 60, 1), 8.9)
say("series with less than nothing to spare", sum(g < 0 for g in gaps), 1)
dice, ends = random.Random(1), [reading(s[-1]["time_orig_end"]) for s in full]
lot = [sum(fits(s, e) for s, e in zip(full, dice.sample(ends, len(ends)))) for _ in range(1000)]
say("ends dealt out by lot, 1,000 times: fit on average", round(sum(lot) / 1000), 6)
say("     most in one of these draws", max(lot), 14)

print("\n3. The 191 provisional rows, one by one")
kinds = Counter(r["result"] for r in ONE)
for kind, n in (("fits", 185), ("fits by hand", 1), ("misses by a minute", 1), ("contradicts", 1), ("can't be decided", 3)):
    say(kind + (": plate " + ", ".join(sorted({r["plate_num"] for r in ONE if r["result"] == kind})) if n < 9 else ""), kinds[kind], n)
say("together", sum(kinds.values()), 191)
say("to use, to hold back", (sum(r["use"] == "use" for r in ONE), sum(r["use"] == "hold back" for r in ONE)), (187, 4))
apart = [abs((times[i][0] - when(AUDIT[i]["corrected_ut_mid"])).total_seconds()) for i in AUDIT if i in times and fits(times[i][3])]
say("rows compared with the page's middle times (185 provisional, 2 confirmed)", len(apart), 187)
say("largest difference, seconds", round(max(apart), 1), 1.3)

print("\n4. The rows that needed a look by hand")
short = next(s for s in full if not fits(s))
say("plate %s: minutes of light" % short[0]["plate_num"], round(sum(float(r["exptime"]) for r in short) / 60, 1), 8.0)
say("     minutes between the readings", round(between(reading(short[0]["time_orig_start"]), reading(short[-1]["time_orig_end"])) / 60, 1), 7.0)
say("plate 5452: known light in minutes, minutes between the readings", (round(known / 60, 1), round(window / 60, 1)), (3.5, 33.9))
say("     it fits if the missing length is at most, minutes", int((window - known) / 60), 30)
say("     middle from the series against the page, seconds", abs(round((HAND - when(AUDIT["78665"]["corrected_ut_mid"])).total_seconds())), 0)
say("plate 5480: written end, stored start of the first exposure", (p5480[3]["time_orig_end"], p5480[0]["ut_start"]), ("ST 18", "1936-07-17 21:45:39"))
eighteen = when(p5480[0]["ut_start"]) - timedelta(seconds=between(18 * 3600, reading(p5480[0]["time_orig_start"])) + float(p5480[3]["exptime"]) / 2)
say("     middle if 'ST 18' is taken as 18:00, and the page's", (written(eighteen), AUDIT["78719"]["corrected_ut_mid"]), ("1936-07-17 21:24:57",) * 2)
say("     the page's middle is too early by at least, minutes", int((AFTER - when(AUDIT["78719"]["corrected_ut_mid"])).total_seconds() / 60), 23)
a, b = (sorted((r for r in R if r["plate_num"] == p), key=lambda r: int(r["exposure_num"])) for p in ("5563", "5565"))
say("plate 5563 as star time: first start, Sun in degrees", (a[0]["ut_start"][11:16], round(sun(when(a[0]["ut_start"])))), ("12:39", 14))
clock = [datetime(1937, 11, 21) + timedelta(seconds=reading(t) - 3600) for t in (a[0]["time_orig_start"], b[-1]["time_orig_end"])]
say("both plates as Central European Time, one hour ahead of UT: first and last moment in UT", tuple(t.strftime("%H:%M") for t in clock), ("16:32", "19:56"))
say("     Sun at the first and last moment, degrees", tuple(round(sun(t)) for t in clock), (-12, -43))
say("page's Sun at the new times above -10 degrees: rows, all of them on these plates", sorted(AUDIT[i]["plate_num"] for i in AUDIT if float(AUDIT[i]["sun_alt_new_deg"]) > -10), ["5563", "5565", "5565"])

print("\n5. The 424 more rows")
say("rows, plates", (len(new), len({BY_ID[i]["plate_id"] for i in new})), (424, 145))
say("first and last written date", (min(r["written_date"] for r in TWO), max(r["written_date"] for r in TWO)), ("1934-08-17", "1938-10-24"))
objects = Counter(r["object"] for r in TWO)
say("RY Ursae Majoris, Eros", (objects["RY UMa"], objects["(433) Eros"]), (172, 160))
moved = sorted((times[i][0] - when(BY_ID[i]["ut_mid"])).total_seconds() / 3600 for i in new)
say("moved by hours: least, middle, most", tuple(round(v, 1) for v in (moved[0], (moved[211] + moved[212]) / 2, moved[-1])), (16.6, 21.6, 27.3))
say("Sun at the listed times, highest, degrees", round(max(sun(when(BY_ID[i]["ut_mid"])) for i in new)), -13)
say("Sun at the new times, highest, degrees", round(max(sun(times[i][0]) for i in new)), -10)
off = sorted(times[i][4] for i in new)
say("off by at most 10 minutes", sum(v <= 10 for v in off), 274)
say("off by at most, minutes: middle row, worst row", (round((off[211] + off[212]) / 2), round(off[-1])), (7, 87))
rest = [r for r in BLANK if r["exposure_id"] not in times]
say("blank starts without a time from the series", len(rest), 161)
say("     no written length, 21 November 1937, series without a whole set of readings",
    (sum(not r["exptime"] for r in rest), sum(bool(r["exptime"]) and r["date_orig_start"] == "1937-11-21" for r in rest), sum(bool(r["exptime"]) and r["date_orig_start"] != "1937-11-21" for r in rest)), (108, 28, 25))
say("     of these in batch C (the ones looked at by hand)", sum(r["exposure_id"] in AUDIT for r in rest), 5)
say("773 = 188 in batch C + 424 new + 161", 188 + len(new) + len(rest), 773)
say("blank starts in neither batch C nor the table of 424", len(IS_BLANK - set(AUDIT) - set(new)), 156)

example = [(r["ut_mid"], written(times[r["exposure_id"]][0]) if r["exposure_id"] in times else "") for r in sorted((r for r in R if r["plate_num"] == "4970"), key=lambda r: int(r["exposure_num"]))[:4]]
say("plate 4970, first four exposures: listed middle, new middle", example,
    [("1934-08-18 00:28:16", ""), ("1934-08-17 00:00:03", "1934-08-18 00:29:12"), ("1934-08-17 00:00:05", "1934-08-18 00:29:57"), ("1934-08-17 12:15:30", "1934-08-18 00:30:51")])

print("\n6. The order of the plate numbers")
KNOWN = rows(os.path.join(HERE, "written_starts.csv"))      # untouched exposures with a written start, from the nights of the new times
number = {p: int(re.match(r"\d+", p)[0]) for p in {r["plate_num"] for r in KNOWN + R} if p[0].isdigit()}
starts, night_of = defaultdict(set), defaultdict(list)
for r in KNOWN:
    starts[r["plate_num"]].add((r["date_orig_start"], r["time_orig_start"]))
    night_of[r["date_orig_start"]].append((r["plate_num"], when(r["ut_mid"])))


def in_order(plate, night, t, twins=False):
    """True if t lies after the next lower plate number of the night and before the next higher one. None if there is no such plate. Twin plates, exposed at the same moment, are left out unless twins is True"""
    other = [(number[p], u) for p, u in night_of[night] if p != plate and (twins or not starts[p] & starts[plate])]
    low, high = [n for n, u in other if n < number[plate]], [n for n, u in other if n > number[plate]]
    if not low and not high:
        return None
    return (not low or t > max(u for n, u in other if n == max(low))) and (not high or t < min(u for n, u in other if n == min(high)))


def passed(list_of, shift=0, twins=False):
    a = [in_order(p, d, t + timedelta(hours=shift), twins) for p, d, t in list_of]
    return sum(x is True for x in a), sum(x is not None for x in a)


def places(ids, old=False):
    return [(BY_ID[i]["plate_num"], BY_ID[i]["date_orig_start"], when(BY_ID[i]["ut_mid"] if old else AUDIT[i]["corrected_ut_mid"] if i in AUDIT else TWO_BY_ID[i]["new_ut_mid"])) for i in ids]


TWO_BY_ID = {r["exposure_id"]: r for r in TWO}
both = provisional + new
say("untouched exposures with a written start, nights", (len(KNOWN), len(night_of)), (344, 121))
shared = Counter(len(v) for v in [{r["plate_num"] for r in KNOWN if (r["date_orig_start"], r["time_orig_start"]) == k} for k in {(r["date_orig_start"], r["time_orig_start"]) for r in KNOWN}])
say("their written starts: all, on two plates or more at once", (sum(shared.values()), sum(shared.values()) - shared[1]), (288, 55))
say("in the right order: untouched exposures", passed([(r["plate_num"], r["date_orig_start"], when(r["ut_mid"])) for r in KNOWN]), (222, 228))
say("     all new times", passed(places(both)), (351, 377))
say("     the page's, ours", (passed(places(provisional)), passed(places(new))), ((95, 100), (256, 277)))
share = [100 * a / b / (222 / 228) for a, b in (passed(places(provisional)), passed(places(new)))]
say("     share of what untouched exposures reach, percent: the page's, ours", tuple(round(v, 1) for v in share), (97.6, 94.9))
say("     at the listed times", passed(places(both, True)), (189, 377))
say("new times, the page's and ours", len(both), 615)
lower = [min([number[p] for p, u in night_of[d] if p != q and not starts[p] & starts[q]] or [10 ** 6]) < number[q] for q, d, t in places(both)]
for name, old, page in (("listed", True, ((0, 188), (189, 189))), ("new", False, ((166, 188), (185, 189)))):
    say("     at the %s times: with a lower number in their night, without" % name, tuple(passed([x for x, y in zip(places(both, old), lower) if y == z]) for z in (True, False)), page)
by_plate = defaultdict(list)
for p, d, t in places(both):
    by_plate[p].append(in_order(p, d, t))
by_plate = [v for v in by_plate.values() if any(x is not None for x in v)]
say("     plates tested, plates with every tested row in order", (len(by_plate), sum(False not in v for v in by_plate)), (75, 71))
untouched = [(r["plate_num"], r["date_orig_start"], when(r["ut_mid"])) for r in KNOWN]
say("     with the twins left in: new times, untouched exposures", (passed(places(both), twins=True), passed(untouched, twins=True)), ((418, 440), (158, 273)))
say("     untouched exposures that fail on 13 December 1937", sum(in_order(*x) is False for x in untouched if x[1] == "1937-12-13"), 4)
for h, n in ((-2, 243), (-1, 300), (-.5, 350), (.5, 268), (1, 194), (2, 131)):
    say("     new times moved by %+.1f hours" % h, passed(places(both), h)[0], n)
bad = Counter((d, p) for p, d, t in places(both) if in_order(p, d, t) is False)
say("     nights, plates and rows of those that fail", sorted(k + (n,) for k, n in bad.items()), [("1937-12-13", "5580", 2), ("1937-12-13", "5582", 5), ("1937-12-13", "5586", 15), ("1938-02-17", "5597", 4)])

print("\n%d numbers, %d not as in the text." % tuple(wrong))
raise SystemExit(1 if wrong[1] else 0)
