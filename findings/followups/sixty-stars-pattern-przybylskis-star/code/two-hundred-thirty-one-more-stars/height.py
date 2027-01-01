#!/usr/bin/env python3
"""How close to the plane of the Milky Way do the 231 new stars lie, compared with ordinary stars?

ordinary-3000.csv: 3,000 random Gaia DR3 stars in the same range of brightness, color and luminosity. For each of our
stars we take the ten that come closest to it in these three measures.
"""
import csv, math, os, statistics

HERE = os.path.dirname(os.path.abspath(__file__))


def read(name):
    return list(csv.DictReader(open(os.path.join(HERE, name))))


def row(r):
    g, c, p, b = (float(r[k]) for k in ("g_mag", "bp_rp", "parallax_mas", "gal_b"))
    return g, c, g + 5 * math.log10(p / 100), b, abs(1000 / p * math.sin(math.radians(b)))


new = [row(r) for r in read("stars-264.csv") if not r["on_skydex_before"] and not r["remark"] and float(r["parallax_mas"] or 0) > 0]
ordinary = [row(r) for r in read("ordinary-3000.csv")]
similar = []
for s in new:
    far = lambda o: ((o[0] - s[0]) / 0.5) ** 2 + ((o[1] - s[1]) / 0.08) ** 2 + ((o[2] - s[2]) / 0.35) ** 2
    similar += sorted(ordinary, key=far)[:10]
for name, group in (("231 new stars", new), ("ten most similar ordinary stars for each", similar), ("all 3,000 ordinary stars", ordinary)):
    near = sum(abs(g[3]) < 10 for g in group) / len(group)
    print(f"{name:42s} {len(group):5d}   within 10 degrees of the plane {100 * near:4.1f}%   middle height {statistics.median(g[4] for g in group):4.0f} parsecs")
