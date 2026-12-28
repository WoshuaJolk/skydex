"""Recounts the numbers of this follow-up from spectra.csv and stars-2013.csv. Plain Python 3, no packages.

It applies the fixed rule to the printed strengths, adds up the light in the finished spectra and counts the words.
It doesn't turn the raw frames into spectra again, and it doesn't repeat the tests on other nights."""
import collections
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
LINES = ("2078", "2115", "2189")


def read(name):
    return list(csv.DictReader(open(os.path.join(HERE, name))))


def rule(r):
    "the words as fixed before the 13 stars were opened"
    if not r["strength_2189_nm"]:
        return "no word: fewer than two comparison visits"
    s = {k: (float(r["strength_%s_nm" % k]), float(r["error_%s" % k])) for k in LINES}
    if abs(float(r["color_off_H-K"])) > 0.25 or abs(float(r["color_off_J-K"])) > 0.4:
        return "which star it is stays open"
    there = lambda k, least: s[k][0] >= least and s[k][0] >= 5 * s[k][1]
    helium = there("2189", 0.8) and (there("2078", 0.8) or there("2115", 0.8))
    carbon = there("2078", 1.5) and there("2115", 1.5)
    if helium or carbon:
        return "Wolf-Rayet" if float(r["width_km_s"]) >= 600 else "strong lines, but narrow"
    if all(a + 2 * e < 1.2 for a, e in s.values()):
        return "no strong lines"
    return "can't tell"


stars = read("stars-2013.csv")
print("the rule gives the printed word for", sum(rule(r) == r["word"] for r in stars), "of", len(stars), "stars")
for word, n in collections.Counter(r["word"] for r in stars).most_common():
    print("   %d x %s" % (n, word))
print("dates:", ", ".join(sorted({r["start_UTC"][:10] for r in stars})))

spectra = collections.defaultdict(list)
for r in read("spectra.csv"):
    spectra[r["star"]].append((float(r["micrometers"]), float(r["light"]) - 1))
table = {r["star"]: r for r in stars}
print("light within 12.5 nm of each line, a rough sum in nm (in brackets the fit with a fixed width; lines beside it can add to the sum)")
for star, points in spectra.items():
    out = []
    for k in LINES:
        c = float(k) / 1000
        area = sum((b[0] - a[0]) * (a[1] + b[1]) / 2 for a, b in zip(points, points[1:]) if a[0] >= c - 0.0125 and b[0] <= c + 0.0125)
        out.append("%s: %.1f (%s)" % (k, 1000 * area, table[star]["strength_%s_nm" % k]))
    print("   %-18s %s" % (star, ", ".join(out)))

print("ratio of the two measurements, where both are at least 3 times their error:")
for r in stars:
    if r["word_of_the_second_agent"]:
        q = []
        for k in LINES:
            a, e, b, d = (float(r[x % k]) for x in ("strength_%s_nm", "error_%s", "second_%s_nm", "second_error_%s"))
            if a >= 3 * e and b >= 3 * d:
                q.append("%s: %.1f" % (k, max(a / b, b / a)))
        print("   %-18s %s" % (r["star"], ", ".join(q) or "none"))
