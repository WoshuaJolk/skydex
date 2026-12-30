"""Checks the numbers quoted in this entry from the tables beside it, and counts the tests.

Standard Python only, no network.
"""
import csv
import math
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))


def read(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


rows = read("eruptions.csv")
print("eruptions:", len(rows))
print("first seen, earliest and latest:", min(r["first_seen_bright"] for r in rows), max(r["first_seen_bright"] for r in rows))
words = {}
for r in rows:
    words.setdefault(r["our_word"], []).append(r["constellation"] + " " + r["first_seen_bright"][:4])
for word, which in words.items():
    print(f"  {len(which)} x {word}: {', '.join(which)}")

worst = 0
for r in rows:
    h, m, s, d, dm, ds = r["place_in_words"].split()
    ra = 15 * (int(h) + int(m) / 60 + float(s) / 3600)
    dec = (-1 if d.startswith("-") else 1) * (abs(int(d)) + int(dm) / 60 + float(ds) / 3600)
    worst = max(worst, abs(ra - float(r["ra_deg"])) * 3600, abs(dec - float(r["dec_deg"])) * 3600)
print(f"places in degrees and in words agree within {worst:.1f} arcseconds")

wise = read("norma_2020_wise.csv")
peak = min(wise, key=lambda r: float(r["mag_4.6um"]))
last = wise[-1]
print("Norma 2020, brightest at 4.6 microns:", peak["mag_4.6um"], "on", peak["date"], "| last:", last["mag_4.6um"], "on", last["date"])
print(f"  faded by a factor of {10 ** (0.4 * (float(last['mag_4.6um']) - float(peak['mag_4.6um']))):.0f}")

pavo = next(r for r in rows if r["constellation"] == "Pavo")
v = float(re.match(r"[\d.]+", pavo["brightness_when_first_seen"]).group())
print(f"Pavo 2007: V {v} then, G 19.0 today: {19.0 - v:.1f} magnitudes")

tests = read("tests.csv")
print(f"tests of the ten eruptions without Pavo: {len(tests)}")
for outcome in ("passed", "in part", "missed", "can't tell", "withdrawn", "no mark"):
    which = [t for t in tests if t["outcome"] == outcome]
    print(f"  {outcome}: {len(which)}")
    if outcome in ("in part", "missed", "can't tell", "withdrawn"):
        for t in which:
            print(f"    {t['eruption']}: {t['test']}")
print(f"lines in what_was_seen.csv: {len(read('what_was_seen.csv'))}")


def word(r):
    """The fixed rule for VISTA's pictures of 2021 and 2022, see README.md."""
    if float(r["scale_scatter"]) > 0.12 or float(r["planted_mag15_found"]) < 0.8:
        return "can't be used"
    if not r["magnitude"] or float(r["strength"]) <= 3 or float(r["magnitude"]) >= float(r["limit_empty_places"]):
        return "nothing new"
    if r["star_before"] and float(r["star_before"]) - float(r["magnitude"]) < 1.0:
        return "nothing new"
    return "still there"


def chance(a, n, b, m):
    """One-sided exact test: a of n against b of m, or a larger difference."""
    both = a + b
    ways = sum(math.comb(n, i) * math.comb(m, both - i) for i in range(a, min(n, both) + 1))
    return ways / math.comb(n + m, both)


later = read("vista_later.csv")
print(f"VISTA's later pictures: {len(later)}, of these with another word than the rule gives: {sum(word(r) != r['word'] for r in later)}")
count = {}
for group in ("known nova", "dwarf nova"):
    which = [word(r) for r in later if r["group"] == group]
    count[group] = [which.count(w) for w in ("still there", "nothing new", "can't be used")]
    print(f"  {group}: {len(which)}, still there {count[group][0]}, nothing new {count[group][1]}, can't be used {count[group][2]}")
known = [r for r in later if r["group"] != "ours"]
usable = [r for r in known if word(r) != "can't be used"]
print(f"  pictures that can be used: {len(usable)} of {len(known)}")
print(f"  random places that pass, average: {100 * sum(float(r['random_places_passing']) for r in known) / len(known):.1f} of 100")
(a, x, _), (b, y, _) = count["known nova"], count["dwarf nova"]
print(f"  {a} of {a + x} novae against {b} of {b + y} dwarf novae: by chance 1 in {1 / chance(a, a + x, b, b + y):.0f}")
print(f"  against the 10 or 11 dwarf novae with bright outbursts: 1 in {1 / chance(a, a + x, 1, 10):.0f} or {1 / chance(a, a + x, 1, 11):.0f}")
for r in later:
    if r["group"] == "ours":
        gain = ""
        if r["star_before"] and word(r) != "can't be used":
            gain = f", {10 ** (0.4 * (float(r['star_before']) - float(r['magnitude']))):.1f} times the light of the old star"
        print(f"  {r['name']}, {r['day']}, {r['light_um']} microns: {r['magnitude']}, {word(r)}{gain}")
