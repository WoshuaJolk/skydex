"""Checks the numbers quoted in this entry from the tables beside it, and counts the tests.

Standard Python only, no network.
"""
import csv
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
