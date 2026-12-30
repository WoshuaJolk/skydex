"""Counts the numbers of the entry bright-stars-that-fade-and-come-back again, from the tables beside this file.
Plain Python 3, no packages, under a second.

python3 findings/code/bright-stars-that-fade-and-come-back/recount.py
"""
import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
LIGHT = ("light_1_to_2", "light_2_to_5", "light_over_5")


def read(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def median(values):
    v = sorted(values)
    n = len(v)
    return (v[(n - 1) // 2] + v[n // 2]) / 2


def poisson_mean(seen, chance):
    """The mean for which `seen` or fewer events have this chance."""
    lo, hi = 0.0, 100.0
    for _ in range(200):
        m = (lo + hi) / 2
        p = sum(math.exp(-m) * m ** k / math.factorial(k) for k in range(seen + 1))
        lo, hi = (m, hi) if p > chance else (lo, m)
    return (lo + hi) / 2


galaxies = read("galaxies.csv")
counted = [g for g in galaxies if g["outcome"] == "counted"]
first_run = [g for g in galaxies if "first run" in g["galaxy"]][0]
total = lambda key: sum(int(g[key]) for g in counted)
stars = lambda g: [int(g["followed_" + b]) for b in LIGHT]

print("1. The count")
for g in counted:
    print("  %-11s %s nights, %5d stars, counted %s, turned away %s, can't tell %s, swinging %s, 1-year spells found on real stars %.0f in 100"
          % (g["galaxy"], g["nights_used"], sum(stars(g)), g["counted"], g["turned_away_in_green"], g["cant_tell_in_green"],
             g["swinging"], 100 * float(g["found_1_year_real"])))
print("  together: %d of %d planned nights, %d stars, %d counted, %d swinging (%d before the test of place)"
      % (total("nights_used"), sum(int(g["nights_planned"]) for g in galaxies if "first" not in g["galaxy"]),
         sum(sum(stars(g)) for g in counted), total("counted"), total("swinging"), total("swinging_by_light_curve")))
print("  empty places: %d of %d called dark" % (total("empty_places_called_dark"), total("empty_places")))

print("2. The limit")
found = {}
for r in read("shares-found.csv"):
    found[(r["galaxy"], r["put_on"], int(r["falls_to_percent"]), float(r["years"]))] = [float(r[b]) for b in LIGHT]


def star_years(rows, put_on, lengths, bands=(0, 1, 2)):
    """Followed stars x years x mean share of the made-up spells found (falls to 10 and to 20 in 100)."""
    s = 0.0
    for g in rows:
        for b in bands:
            share = [found[(g["galaxy"], put_on, d, y)][b] for d in (10, 20) for y in lengths]
            s += stars(g)[b] * float(g["years"]) * sum(share) / len(share)
    return s


LONG, SHORT = (1.0, 2.0, 4.0), (0.25, 0.5)
none = poisson_mean(0, 0.10)
watched = sum(sum(stars(g)) * float(g["years"]) for g in counted)
real = star_years(counted, "real stars", LONG)
made = star_years(counted, "made-up stars", LONG)
print("  star-years watched %.0f, that count %.0f (made-up spells on real stars) or %.0f (on made-up stars)" % (watched, real, made))
print("  at most %.1f or %.1f in a million years of one star, 90 in 100 sure: once in %.0f or %.0f years"
      % (1e6 * none / real, 1e6 * none / made, real / none, made / none))
print("  if the check in green lost one true spell in three: %.0f and %.0f" % (1e6 * none / real * 1.5, 1e6 * none / made * 1.5))
for name, bands in (("above 20,000 suns", (1, 2)), ("above 50,000 suns", (2,))):
    print("  %s: at most %.0f in a million years" % (name, 1e6 * none / star_years(counted, "real stars", LONG, bands)))
print("  spells of a quarter to half a year: at most %.0f in a million years" % (1e6 * none / star_years(counted, "real stars", SHORT)))
swapped = [first_run if g["galaxy"] == "NGC 4258" else g for g in counted]
print("  with the first run of NGC 4258 (%d stars): at most %.1f" % (sum(stars(first_run)), 1e6 * none / star_years(swapped, "real stars", LONG)))
print("  if the 'can't tell' star of Messier 51 counted: %.1f (%.1f to %.0f)"
      % (1e6 / real, 1e6 * poisson_mean(0, 0.95) / real, 1e6 * poisson_mean(1, 0.05) / real))

print("3. Made-up spells in the pictures")
exam = read("exam-in-pictures.csv")
for depth in ("10", "40"):
    f = [r for r in exam if r["true_depth_percent"] == depth and r["followed"] == "1"]
    e = [r for r in f if r["enough_nights"] == "1"]
    n = sum(int(r["found"]) for r in f)
    print("  falls to %s in 100: %d put in, %d followed, %d found = %.0f in 100; %d with enough nights; read in the middle as %.0f in 100; %d galaxies, %d of 60 pieces"
          % (depth, sum(r["true_depth_percent"] == depth for r in exam), len(f), n, 100 * n / len(f), len(e),
             100 * median([float(r["read_share"]) for r in e if r["read_share"]]), len({r["galaxy"] for r in f}),
             len({(r["galaxy"], r["piece"]) for r in f})))
same = read("same-spells.csv")
weight = {r["galaxy"]: int(r["spells"]) for r in same if r["where_put"] == "pictures"}
for key in dict.fromkeys((r["where_put"], r["stars"], r["pieces"]) for r in same):
    s = sum(weight[r["galaxy"]] * int(r["found"]) / int(r["spells"]) for r in same if (r["where_put"], r["stars"], r["pieces"]) == key)
    print("  the same spells: %s, %s, %s: %.0f in 100" % (key + (100 * s / sum(weight.values()),)))

print("4. Fifty places without names")
places = read("places-without-names.csv")
kind = lambda r: "quiet" if r["what"].startswith("quiet") else "swinging" if r["what"].startswith("swinging") else r["what"]
for k in dict.fromkeys(kind(r) for r in places):
    p = [r for r in places if kind(r) == k]
    say = lambda q: ", ".join("%s %d" % (w, sum(r["answer"] == w for r in q)) for w in ("back", "can't tell", "not"))
    print("  %s: %d places: %s%s" % (k, len(p), say(p), "; lowest %.0f in 100" % (100 * float(p[0]["lowest_share"])) if len(p) == 1 else ""))
    if k == "swinging":
        print("    without the three struck before: %s" % say([r for r in p if "struck" not in r["what"]]))

print("5. Hubble")
words = [r["word"] for r in read("hubble-stars.csv")]
print("  15 stars without names: " + ", ".join("%s %d" % (w, words.count(w)) for w in ("changed", "steady", "can't tell")))
light = {(r["year"], r["filter"]): (float(r["light"]), float(r["error"])) for r in read("hubble-light.csv") if r["star"] == "S01"}
later = (light[("2016.82", "F814W")][0] + light[("2019.23", "F814W")][0]) / 2
for y in ("2001.43", "2004.58", "2010.65", "2012.66", "2016.82", "2019.23"):
    v, e = light[(y, "F814W")]
    print("  %s near infrared: %.0f +- %.0f in 100 of the mean of 2016 and 2019" % (y, 100 * v / later, 100 * e / later))
green = (light[("2016.82", "F606W")][0] + light[("2019.07", "F547M")][0]) / 2
v, e = light[("2011.60", "F555W")]
v0, e0 = light[("2001.43", "F555W")]
print("  2011.60 green: %.0f +- %.0f in 100 of the later green light (two other filters); %.0f +- %.0f of 2001 in the same filter"
      % (100 * v / green, 100 * e / green, 100 * v / v0, 100 * v / v0 * math.hypot(e / v, e0 / v0)))
a = light[("2010.65", "F814W")]
for y in ("2004.58", "2016.82", "2019.23"):
    b = light[(y, "F814W")]
    print("  August 2010 against %s: %.0f in 100, a difference of %.2f errors" % (y, 100 * a[0] / b[0], (b[0] - a[0]) / math.hypot(a[1], b[1])))

print("6. Star and neighbor added up (third fit), against the big telescope")
third = {(r["year"], r["filter"]): (float(r["star"]), float(r["neighbor"])) for r in read("hubble-third-fit.csv")}
usual = (sum(third[("2016.82", "F814W")]) + sum(third[("2019.23", "F814W")])) / 2
curve = [(float(r["year"]), float(r["share_percent"]), float(r["error_percent"])) for r in read("chart.csv") if "Large" in r["what"]]
for y in ("2010.65", "2012.66"):
    near = min(curve, key=lambda c: abs(c[0] - float(y)))
    print("  %s: Hubble %.0f in 100, big telescope %.0f +- %.0f (%.2f)" % (y, 100 * sum(third[(y, "F814W")]) / usual, near[1], near[2], near[0]))
g = (sum(third[("2016.82", "F606W")]) + sum(third[("2019.07", "F547M")])) / 2
print("  2011.60 green: Hubble %.0f in 100" % (100 * sum(third[("2011.60", "F555W")]) / g))
own = (third[("2016.82", "F814W")][0] + third[("2019.23", "F814W")][0]) / 2
print("  star alone, third fit: " + ", ".join("%s %.0f" % (y, 100 * third[(y, "F814W")][0] / own) for y in ("2001.43", "2004.58", "2010.65", "2012.66", "2016.82", "2019.23")))
print("  neighbor alone, share of 2016: " + ", ".join("%s %.0f" % (y, 100 * third[(y, "F814W")][1] / third[("2016.82", "F814W")][1]) for y in ("2004.58", "2010.65", "2012.66", "2019.23"))
      + "; share of the light of both in 2016: near infrared %.0f, orange %.0f" % tuple(100 * third[("2016.82", f)][1] / sum(third[("2016.82", f)]) for f in ("F814W", "F606W"))
      + "; green 2011 against 2016 %.0f" % (100 * third[("2011.60", "F555W")][1] / third[("2016.82", "F606W")][1]))

print("7. The big telescope's light of the star and its neighbor")
low = min(curve, key=lambda c: c[1])
print("  %d nights, lowest %.0f +- %.0f in %.2f, nights at 25 in 100 or less: %d" % (len(curve), low[1], low[2], low[0], sum(c[1] <= 25 for c in curve)))
for a, b in ((2008, 2009.3), (2010.2, 2012.5), (2011, 2012), (2013, 2014), (2014.4, 2024), (2024.5, 2026)):
    v = [c[1] for c in curve if a <= c[0] < b]
    print("  %.1f to %.1f: middle %.0f (%.0f to %.0f), %d nights" % (a, b, median(v), min(v), max(v), len(v)))
check = read("green-check.csv")
for k in ("faint in red", "comparison"):
    v = [100 * float(r["share_of_usual_green_light"]) for r in check if r["kind_of_night"] == k]
    print("  green check, nights %s: middle %.0f in 100 (%.0f to %.0f)" % (k, median(v), min(v), max(v)))

print("8. How bright the star was in 2016")
METERS = 7.72e6 * 3.0857e16  # 7.72 million parsecs, Anand and others 2018
DUST = {"F606W": 0.85, "F814W": 0.52}  # magnitudes taken by the dust of our own Galaxy, Schlafly and Finkbeiner 2011
WAVE = {"F606W": 5921, "F814W": 8045}  # angstroms
for name, source in (("measurement without names", {f: light[("2016.82", f)][0] for f in DUST}), ("our first numbers", {"F606W": 3.46, "F814W": 3.27})):
    lum = {f: source[f] * 1e-18 * WAVE[f] * 4 * math.pi * (100 * METERS) ** 2 * 10 ** (0.4 * DUST[f]) / 3.828e33 for f in DUST}
    print("  %s: %.0f and %.0f suns in the two filters, about %.0f in all light for a star of 5,000 to 6,500 degrees"
          % (name, lum["F606W"], lum["F814W"], (lum["F606W"] + lum["F814W"]) / 2 / 0.70))
