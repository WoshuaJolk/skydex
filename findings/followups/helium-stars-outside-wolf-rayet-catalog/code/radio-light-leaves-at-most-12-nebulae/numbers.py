"""Recounts the numbers of this follow-up from radio.csv. Plain Python 3, no packages.

It applies the marks to the printed values. It doesn't measure in the radio pictures and doesn't compute the least light of a nebula again."""
import collections
import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
STARS = list(csv.DictReader(open(os.path.join(HERE, "radio.csv"))))


def num(v):
    return float(v) if v else float("nan")


# 1. from the lists: "no nebula" if the limit is at most a third of the least light of a thin nebula
good = 0
for r in STARS:
    if r["word_from_lists"] != "radio source, open":
        good += (num(r["limit_from_lists_mJy"]) <= num(r["least_light_of_a_nebula_mJy"]) / 3) == (r["word_from_lists"] == "no nebula")
print("lists:", dict(collections.Counter(r["word_from_lists"] for r in STARS)), "| words that follow from the values:", good, "of 121 (the other two lie inside gas clouds and get no word from the lists for that)")

# 2. from the pictures: at most half of a disk 12 arcseconds wide is lost in the fit, so (seen + error) / 0.5 has to stay below that third
seen = [r for r in STARS if r["word_from_picture"]]
good = 0
for r in seen:
    s, e = num(r["seen_in_picture_mJy_per_beam"]), num(r["error_of_picture"])
    if r["word_from_picture"] != "radio source, open":
        good += ((s + e) / 0.5 < num(r["least_light_of_a_nebula_mJy"]) / 3 and s >= -e) == (r["word_from_picture"] == "no nebula")
print("pictures:", dict(collections.Counter(r["word_from_picture"] for r in seen)), "| words that follow from the values:", good, "of", len(seen) - 1)

words = collections.Counter(r["word"] for r in STARS)
print("together:", dict(words))

# 3. at most how many nebulae? 37 of 37 known nebulae shine brightly enough, so up to 9.5 in 100 might not
FAIL = 1 - 0.025 ** (1 / 37)


def at_most(k, x):
    "chance that at most k of x nebulae show"
    return sum(math.comb(x, i) * (1 - FAIL) ** i * FAIL ** (x - i) for i in range(k + 1))


open_ones = 1  # G336.4479-00.1634. The other radio source, G031.4833-00.2181, is a Wolf-Rayet star by its spectrum
hidden = open_ones
while at_most(open_ones, hidden + 1) >= 0.025:
    hidden += 1
print("share of nebulae that may fail: %.1f in 100 | nebulae among the judged stars: at most %d | without a word: %d | together at most %d of %d" % (100 * FAIL, hidden, words["can't tell"], hidden + words["can't tell"], len(STARS)))
print("with the two stars inside gas clouds counted as 'can't tell': at most", hidden + words["can't tell"] + 2)

times = sorted(num(r["least_light_of_a_nebula_mJy"]) / num(r["limit_from_lists_mJy"]) for r in STARS if r["word_from_lists"] == "no nebula")
print("cleared by the lists: a thin nebula would shine %.0f times as brightly as the limit in the middle, at least %.0f times" % (times[len(times) // 2], times[0]))
