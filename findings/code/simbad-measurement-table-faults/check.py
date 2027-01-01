#!/usr/bin/env python3
"""Recompute every count in the entry from affected_rows.csv and control_rows.csv (standard library)."""
import csv, math, random
from pathlib import Path
here = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(here / "affected_rows.csv", encoding="utf-8")))
n = lambda x: float(x) if x not in ("", None) else float("nan")

def near(a, b, t):
    return abs(a - b) <= t

RULE = {
    "2007MNRAS.374..372L": lambda s, p: near(s, abs(p) * 1e4, 1),
    "2012A&A...542A.105L": lambda s, p: near(s, p, 6e-4),
    "2016A&A...592A.156D": lambda s, p: near(s / 1000, abs(p), 6e-4),
    "2011ApJ...743..140B": lambda s, p: near(s, p, 6e-3),
    "2019MNRAS.483.1125J": lambda s, p: near(s, p, 0.06),
    "2019AJ....157...63K": lambda s, p: near(s, p, 6e-4),
    "2014A&A...566A..66G": lambda s, p: near(s, p, 6e-5),
    "2017AJ....154..102U": lambda s, p: near(s, p, 6e-3),
    "2012MNRAS.425.2840D": lambda s, p: near(s, p, 0.6),
    "2019MNRAS.489.1533L": lambda s, p: near(s, p, 0.051),
}
random.seed(1)
for bib, rule in RULE.items():
    for field in sorted({r["field"] for r in rows if r["bibcode"] == bib}):
        g = [r for r in rows if r["bibcode"] == bib and r["field"] == field]
        s = [n(r["simbad_value"]) for r in g]
        p = [n(r["paper_value"]) for r in g]
        hit = sum(rule(a, b) for a, b in zip(s, p))
        shuffled = p[:]
        random.shuffle(shuffled)
        chance = sum(rule(a, b) for a, b in zip(s, shuffled))
        print(f"{bib} {field}: {hit} of {len(g)} follow the rule, {chance} after shuffling")
        if bib == "2007MNRAS.374..372L":
            rest = [(a, b) for a, b in zip(s, p) if not rule(a, b)]
            print(f"   others: {len(rest)}, of which equal to the paper's value: {sum(near(a, b, 0.05) for a, b in rest)}")

dos = [r for r in rows if r["bibcode"] == "2016A&A...592A.156D"]
stars = {r["simbad_object"]: n(r["paper_value"]) for r in dos}
print(f"dos Santos table: {len(stars)} stars, {sum(v < 0 for v in stars.values())} negative in the paper")
print("objects in the second proper-motion reference:", len({r["simbad_object"] for r in rows if r["bibcode"] == "2012A&A...542A.105L"}))
same = [r for r in rows if r["right_value"] and abs(n(r["simbad_value"]) - n(r["right_value"])) < 1e-6]
print("values in file:", len(rows), "; already right:", len(same), "; wrong:", len(rows) - len(same))

# 2012A&A...542A.105L against the object's main proper motion in SIMBAD (from Gaia or later work)
pm = {}
for r in rows:
    if r["bibcode"] == "2012A&A...542A.105L":
        pm.setdefault(r["simbad_object"], {})[r["field"]] = (1000 * n(r["simbad_value"]), n(r["right_value"]))
pairs = [(v["pmra"][0], v["pmde"][0], v["pmra"][1], v["pmde"][1]) for v in pm.values() if v["pmra"][1] == v["pmra"][1]]
med = lambda x: sorted(x)[len(x) // 2] if len(x) % 2 else sum(sorted(x)[len(x) // 2 - 1:len(x) // 2 + 1]) / 2
direct = [math.hypot(a - c, b - d) for a, b, c, d in pairs]
size = [math.hypot(a, b) / math.hypot(c, d) for a, b, c, d in pairs]
print(f"after x1000: {len(pairs)} objects with another main proper motion, {len(pm) - len(pairs)} without")
print(f"   size ratio median {med(size):.2f}, range {min(size):.2f} to {max(size):.2f}")
print(f"   median difference {med(direct):.0f} mas/yr after x1000")
for r in csv.DictReader(open(here / "control_rows.csv", encoding="utf-8")):
    print("control", r["table"], r["rows_in_20_random_references"], r["pattern"], r["rows_following"])
