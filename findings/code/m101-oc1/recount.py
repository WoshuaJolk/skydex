"""Counts the numbers of the entry m101-oc1 again, from the tables beside this file. Plain Python 3, no packages.

python3 findings/code/m101-oc1/recount.py            prints the numbers
python3 findings/code/m101-oc1/recount.py --tables   also writes nights.csv and chart.csv
"""
import csv
import datetime
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
COLORS = ("ultraviolet", "blue", "green", "red")
BEFORE = ("2008-05-04", "2009-03-22", "2010-12-06", "2011-06-09", "2012-03-23", "2012-06-12")
FAINT = ("2018-02-09", "2018-05-19", "2018-06-18", "2019-04-01", "2019-12-21")
KNOWN = ("2013-06-06", "2013-06-10", "2013-12-11", "2014-06-04", "2014-06-29", "2014-07-01", "2016-06-08",
         "2017-02-04", "2017-05-24")
FOUR = ("2023-06-18", "2024-03-13", "2024-12-26", "2025-06-23")
JUNE = "2023-06-18"
REFERENCE = "2017-02-04"  # all pictures were compared with this night, so its own scatter is too small


def read(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def median(values):
    v = sorted(x for x in values if x is not None)
    n = len(v)
    return (v[(n - 1) // 2] + v[n // 2]) / 2


def scatter(values):
    """Robust scatter: 1.4826 times the middle distance from the middle value."""
    m = median(values)
    return 1.4826 * median([abs(x - m) for x in values if x is not None])


def blend(weights, columns):
    """Weighted sum, star by star. A star that is missing in one column is missing in the sum."""
    return [None if any(x is None for x in row) else sum(w * x for w, x in zip(weights, row)) for row in zip(*columns)]


def pictures(color):
    out = []
    for row in csv.reader(open(os.path.join(HERE, "light-%s.csv" % color), newline="", encoding="utf-8")):
        if row[0] == "picture":
            continue
        stars = [float(x) if x else None for x in row[5:]]
        m = median(stars)
        stars = [None if x is None else x - m for x in stars]
        out.append({"name": row[0], "night": row[1], "ours": float(row[4]) - m, "stars": stars, "error": scatter(stars)})
    return out


def by_night(pics, skip=None):
    """Mean of the pictures of each night. Poor pictures weigh less."""
    nights = {}
    for night in sorted({p["night"] for p in pics}):
        p = [q for q in pics if q["night"] == night and q["name"] != skip]
        if p:
            w = [1 / q["error"] ** 2 for q in p]
            w = [x / sum(w) for x in w]
            stars = blend(w, [q["stars"] for q in p])
            nights[night] = {"ours": sum(a * q["ours"] for a, q in zip(w, p)), "stars": stars, "error": scatter(stars)}
    return nights


def mean(table, nights):
    nights = [n for n in nights if n in table]
    least = min(table[n]["error"] for n in table if n != REFERENCE)
    w = [1 / max(table[n]["error"], least) ** 2 for n in nights]
    w = [x / sum(w) for x in w]
    return sum(a * table[n]["ours"] for a, n in zip(w, nights)), blend(w, [table[n]["stars"] for n in nights])


def share(table, nights):
    """Part of the lost light that is there: 0 = as faint as in 2018 and 2019, 1 = as before 2013."""
    zero, zero_stars = mean(table, FAINT)
    one, _ = mean(table, BEFORE)
    now, now_stars = mean(table, nights)
    lost = one - zero
    stars = [None if a is None or b is None else (a - b) / lost for a, b in zip(now_stars, zero_stars)]
    return (now - zero) / lost, scatter(stars), stars, lost


def hot(tables, nights):
    """Ultraviolet and blue together, the more exact color weighs more."""
    u, eu, su, _ = share(tables["ultraviolet"], nights)
    b, eb, sb, _ = share(tables["blue"], nights)
    w = eb ** 2 / (eu ** 2 + eb ** 2)
    stars = blend((w, 1 - w), (su, sb))
    return {"share": w * u + (1 - w) * b, "error": scatter(stars), "stars": stars, "u": (u, eu), "b": (b, eb),
            "u_stars": su, "b_stars": sb}


def word(s, error, stars, u, b):
    """The rule that was fixed before the look."""
    good = [x for x in stars if x is not None]
    m = median(good)
    above = sum(x - m < s for x in good)
    if s >= 4 * error and above >= 299 / 300 * len(good) and u[0] >= 2 * u[1] and b[0] >= 2 * b[1]:
        return "back"
    return "not back" if s + 2 * error < 0.15 else "can't tell"


def verdict(r):
    return word(r["share"], r["error"], r["stars"], r["u"], r["b"])


def line(name, r):
    print("  %-34s %5.2f +- %.2f  %4.1f errors  %s" % (name, r["share"], r["error"], r["share"] / r["error"], verdict(r)))


def year(night):
    d = datetime.date.fromisoformat(night)
    first = datetime.date(d.year, 1, 1)
    return d.year + (d - first).days / (datetime.date(d.year + 1, 1, 1) - first).days


pics = {c: pictures(c) for c in COLORS}
tables = {c: by_night(pics[c]) for c in COLORS}
nights = sorted(tables["blue"])
print("pictures: %d on %d nights; ordinary stars: %d" % (sum(len(pics[c]) for c in COLORS), len(nights), len(read("stars.csv"))))

print("\nHot light (ultraviolet and blue), part of what was lost")
rows = []
for n in nights:
    r = hot(tables, [n])
    others = {c: share(tables[c], [n])[:2] if n in tables[c] else None for c in ("green", "red")}
    rows.append((n, r, others))
    if n > "2020":
        line(n, r)
        print("      ultraviolet %.2f +- %.2f, blue %.2f +- %.2f, " % (r["u"] + r["b"]) + ", ".join(
            "%s %.2f +- %.2f" % ((c,) + v) if v else c + " none" for c, v in others.items()))

print("\nGroups of nights")
r = hot(tables, FOUR)
line("the four nights of the plan", r)
print("      ordinary stars: %d, the highest at %.2f" % (sum(x is not None for x in r["stars"]), max(x for x in r["stars"] if x is not None) - median(r["stars"])))
line("without 18 June 2023", hot(tables, FOUR[1:]))
line("without 13 March 2024", hot(tables, (FOUR[0],) + FOUR[2:]))
print("      red without 13 March 2024: %.2f +- %.2f" % share(tables["red"], (FOUR[0],) + FOUR[2:])[:2])
BEFORE_IT = ("2021-04-14", "2021-06-18", "2022-02-10", "2022-05-23")
line("April 2021 to May 2022", hot(tables, BEFORE_IT))
print("      red April 2021 to May 2022: %.2f +- %.2f" % share(tables["red"], BEFORE_IT)[:2])
line("26 December 2024, 23 June 2025", hot(tables, FOUR[2:]))
out = []
for c in ("ultraviolet", "blue"):
    for p in pics[c]:
        if p["night"] in FOUR:
            out.append(hot({**tables, c: by_night(pics[c], p["name"])}, FOUR)["share"])
print("  with any one of the %d ultraviolet and blue pictures left out: %.2f to %.2f" % (len(out), min(out), max(out)))

print("\nThe two blue pictures of 18 June 2023, each alone")
zero, lost = mean(tables["blue"], FAINT)[0], share(tables["blue"], FAINT)[3]
for p in pics["blue"]:
    if p["night"] == JUNE:
        print("  %s  %.2f +- %.2f" % (p["name"], (p["ours"] - zero) / lost, p["error"] / lost))

print("\nLight planted in the numbers of the ordinary stars, mean of the four nights: 'back' in 100 cases")
for planted in (0, 0.1, 0.2, 0.3, 0.5):
    w = [word(s + planted, r["error"], r["stars"], (u + planted, r["u"][1]), (b + planted, r["b"][1]))
         for s, u, b in zip(r["stars"], r["u_stars"], r["b_stars"]) if None not in (s, u, b)]
    print("  %.1f of the lost light: %.0f" % (planted, 100 * w.count("back") / len(w)))

print("\nNine nights that the discoverers had published")
gaps = []
for q in read("published-nights.csv"):
    s = hot(tables, [q["night"]])
    gaps.append(s["share"] - float(q["published_share"]))
    print("  %s  published %.2f, here %.2f +- %.2f" % (q["night"], float(q["published_share"]), s["share"], s["error"]))
print("  mean distance %.2f" % (sum(abs(g) for g in gaps) / len(gaps)))

print("\nStars and empty places as near to the supernova as ours")
check = read("supernova-check.csv")
for n, column in ((JUNE, "share_2023_06_18"), ("2024-03-13", "share_2024_03_13")):
    ours = hot(tables, [n])["share"]
    for kind in ("star", "empty"):
        v = [float(q[column]) for q in check if q["kind"] == kind and q[column]]
        m = median(v)
        print("  %s %-5s: %d places, highest %.2f; half of ours or more: %d, all of ours or more: %d" % (
            n, kind, len(v), max(v) - m, sum(x - m >= ours / 2 for x in v), sum(x - m >= ours for x in v)))
quiet = [scatter([float(q[c]) for q in check if q["kind"] == "star" and q[c]]) for c in ("share_2012_06_12", "share_2014_06_29", "share_2023_06_18")]
print("  scatter of the stars in June 2023: %.2f times that of two similar nights of 2012 and 2014" % (quiet[2] / (quiet[0] + quiet[1]) * 2))

print("\nColor of the light of 18 June 2023, blue over red")
# Lost light in 10,000 suns and frequency, read from figure 3 of Neustadt and others 2021. The supernova: B-V 0.55, V-R 0.3.
b, red = share(tables["blue"], [JUNE]), share(tables["red"], [JUNE])
old = (2.05 / 6.8) / (1.01 / 4.6)
new = old * b[0] / red[0]
print("  the old star %.2f, this light %.2f +- %.2f, the supernova %.2f" % (
    old, new, new * math.hypot(b[1] / b[0], red[1] / red[0]), 10 ** (-0.4 * (0.55 + 0.3)) * 4063 / 3064))
green = share(tables["green"], [JUNE])[0] * 1.33e4 * 3.828e33 / (4 * math.pi * (6.4 * 3.0857e24) ** 2) / 5.5e14 * 1e29
print("  in green light the supernova (magnitude 11.9) was %.0f times as bright" % (3636e6 * 10 ** (-0.4 * 11.9) / green))

print("\nSecond measurement, without names")
second = read("second-measurement.csv")
part = [q for q in second if q["kind"] in ("part", "gone", "back")]
right = sum(abs(float(q["share"]) - float(q["planted_third"]) / float(q["planted_first"])) <= 0.2 for q in part)
ordinary = [q for q in second if q["kind"] == "ordinary"]
print("  planted shares right within 0.2: %d of %d; ordinary stars called changed: %d of %d" % (
    right, len(part), sum(q["word"] == "changed" for q in ordinary), len(ordinary)))
for q in second:
    if q["kind"] == "M101-OC1":
        print("  the star: %.2f +- %.2f, %s" % (float(q["share"]), float(q["share_error"]), q["pattern"]))
for q in read("fit-without-subtraction.csv"):
    if q["night"] == JUNE:
        print("Fit without subtracting pictures, 18 June 2023: %s +- %s, reached by %s of %s ordinary stars" % (q["share"], q["error"], q["stars_as_high"], q["stars"]))

print("\nHubble, red light, November 2002 = 1")
h = {q["day"]: (float(q["light_against_november_2002"]), float(q["error"] or 0)) for q in read("hubble.csv") if q["camera_filter"] == "F814W"}
(a, ea), (c, ec) = h["2017-06-17"], h["2023-02-22"]
back, eback = (c - a) / (1 - a), math.hypot(ec / (1 - a), ea * (1 - c) / (1 - a) ** 2)
print("  June 2017 %.2f, February 2023 %.2f, that is %.1f times as much; part of the lost light: %.2f +- %.2f" % (a, c, c / a, back, eback))

print("\nSwift, ultraviolet light in microjanskys")
for q in read("swift.csv"):
    print("  %-48s %5.2f +- %.2f" % (q["difference"], float(q["microjanskys"]), float(q["error"])))

if "--tables" in sys.argv:
    with open(os.path.join(HERE, "nights.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["night", "group", "hot_light", "error"] + [x for c in COLORS for x in (c, "error_" + c)] + ["rule"])
        for n, r, others in rows:
            group = "before the fading" if n in BEFORE else "faintest" if n in FAINT else "in between" if n in KNOWN else "new"
            values = (r["share"], r["error"]) + r["u"] + r["b"] + (others["green"] or ("", "")) + (others["red"] or ("", ""))
            w.writerow([n, group] + ["%.3f" % v if v != "" else "" for v in values] + [verdict(r) if group == "new" else ""])
    with open(os.path.join(HERE, "chart.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", "part_of_the_lost_light", "error", "light"])
        for n, r, _ in rows:
            kind = "Ultraviolet and blue, the ten new nights" if n > "2020" else "Ultraviolet and blue, 2008 to 2019"
            w.writerow(["%.2f" % year(n), "%.2f" % (round(r["share"], 2) + 0.0), "%.2f" % r["error"], kind])
        w.writerow(["%.2f" % year("2023-02-22"), "%.2f" % back, "%.2f" % eback, "Hubble, red light, 22 February 2023"])
