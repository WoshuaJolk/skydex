"""Recounts the numbers of this follow-up from spectra.csv and stars-2017.csv. Plain Python 3, no packages.

It adds up the light of hot helium in the finished spectra and counts the words. It doesn't turn the raw frames into spectra again."""
import collections
import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def read(name):
    return list(csv.DictReader(open(os.path.join(HERE, name))))


spectra = collections.defaultdict(list)
for r in read("spectra.csv"):
    if r["band"] == "K":
        spectra[r["star"]].append((float(r["micrometers"]), float(r["light"]) - 1))
stars = read("stars-2017.csv")
printed = {r["star"]: r["strength_2189_nm"] for r in stars}
print("Hot helium at 2.189 micrometers: all light above the star's own within 12.5 nm, a rough sum (in brackets the fit with a fixed width)")
for star, points in spectra.items():
    points.sort()
    area = sum((b[0] - a[0]) * (a[1] + b[1]) / 2 for a, b in zip(points, points[1:]) if a[0] >= 2.1767 and b[0] <= 2.2017)
    print("   %-18s %.1f nm (%s)" % (star, 1000 * area, printed[star]))

words = collections.defaultdict(collections.Counter)
for r in stars:
    w = r["word"]
    w = "no word" if w.startswith("no word") or w.startswith("no spectrum") or w == "can't tell" else "no bright line" if w.startswith("no line") or w == "ordinary star" else w
    words[r["group"]][w] += 1
print(len(stars), "stars observed in June 2017")
for g, c in words.items():
    print("   %s: %d stars, %s" % (g, sum(c.values()), ", ".join("%d x %s" % (n, w) for w, n in c.most_common())))

unknown = [r for r in stars if not r["group"].startswith(("known", "listed"))]
readable = [r for r in unknown if not (r["word"].startswith("no word") or r["word"].startswith("no spectrum") or r["word"] == "can't tell")]
print("kind not known before:", len(unknown), "| could be read:", len(readable), "| called Wolf-Rayet:", sum(r["word"] == "Wolf-Rayet" for r in readable), "(one of them only probable)")
for name, found, n in (("four Wolf-Rayet stars", 4, len(readable)), ("five, with the probable one", 5, len(readable)), ("six, with the doubtful one", 6, len(readable) + 1)):
    print("   chance that all three of ours are among %s if our rule had no power: 1 in %.0f" % (name, math.comb(n, 3) / math.comb(found, 3)))
