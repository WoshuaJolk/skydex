"""Recounts the numbers of this follow-up from stars.csv and counts.csv. Plain Python 3, no packages.

It counts the words in the tables. It doesn't measure in the SPHEREx pictures. It stops with an error if a number of the text doesn't come out."""
import csv
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
STARS = list(csv.DictReader(open(os.path.join(HERE, "stars.csv"))))
COUNTS = list(csv.DictReader(open(os.path.join(HERE, "counts.csv"))))


def expect(name, got, want):
    if got != want:
        raise SystemExit("%s: %s, but the text says %s" % (name, got, want))


def judged(rows):
    return [r for r in rows if r["word"] != "not judged"]


def helium(rows):
    return [r for r in rows if r["word"] == "clear"]


def again(rows):
    return [r for r in helium(rows) if r["clear_again"] == "yes"]


def three(rows):
    return len(rows), len(judged(rows)), len(helium(rows))


def total(word, part):
    rows = [r for r in COUNTS if r["group"].startswith(word) and r["part"] == part]
    return tuple(sum(int(r[k]) for r in rows) for k in ("stars", "judged", "helium"))


# 0. the rule, applied to the printed values: enough extra light at both lines (at one line for the bright stars)
for r in helium(STARS):
    a, ea = float(r["extra_4.763"]), float(r["error_4.763"])
    fits = a >= 0.0995 and a >= 2.99 * ea
    if r["part"] == "faint":
        b, eb = float(r["extra_3.09"]), float(r["error_3.09"])
        fits = fits and b >= 0.0495 and b >= 1.99 * eb
    if not fits:
        raise SystemExit("rule doesn't fit " + r["star"])
print("the rule fits all", len(helium(STARS)), "stars of the table called clear")

# 1. known Wolf-Rayet stars around the strip
known = [r for r in STARS if r["group"] == "known"]
for part in ("faint", "bright"):
    rows = [r for r in known if r["part"] == part]
    expect("known, " + part, three(rows), total("known", part))
    print("known Wolf-Rayet stars, %s part: %d stars, %d judged, %d with helium" % ((part,) + three(rows)))
usual = [r for r in known if r["usual_colors"] == "1"]
print("known in all:", len(known), "| with the usual colors:", len(usual))
expect("known", (len(known), len(usual)), (157, 69))

# 2. chance: 3 of 247 beside the stars that should show nothing
n, k = total("no published kind", "faint")[1:]
n0, k0 = [sum(x) for x in zip(total("published as", "faint")[1:], total("other colors", "faint")[1:])]
everything = math.comb(n + n0, k + k0)
chance = sum(math.comb(n, i) * math.comb(n0, k + k0 - i) for i in range(k, k + k0 + 1)) / everything
print("chance alone gives %d of %d beside %d of %d in %.1f of 100 cases (asked: less than 1)" % (k, n, k0, n0, 100 * chance))
expect("chance", (k, n, k0, n0, round(100 * chance, 1)), (3, 247, 0, 578, 2.7))
expect("bright part", total("no published kind", "bright"), (68, 66, 0))
print("bright part: %d of %d, beside %d of %d" % (total("no published kind", "bright")[2], total("no published kind", "bright")[1], total("published as", "bright")[2] + total("other colors", "bright")[2], total("published as", "bright")[1] + total("other colors", "bright")[1]))


# 3. how many are missing? helium stars seen, divided by the share of known ones that pass
def missing(seen, passed, of):
    draw = random.Random(1)
    many = sorted(draw.gammavariate(seen + 0.5, 1) / draw.betavariate(passed + 0.5, of - passed + 0.5) for _ in range(400000))
    return round(seen * of / passed), round(many[10000], 1), round(many[389999], 1)


for seen, want in ((3, ((4, 10), (8, 24))), (2, ((2, 8), (6, 19)))):
    for name, w, passed in zip(("usual colors", "all kinds"), want, (65, 28)):
        got = missing(seen, passed, 78)
        print("with %d stars, %s: about %d (%.1f to %.1f) missing" % ((seen, name) + got))
        expect("missing", (got[0], round(got[2])), w)
bright = [r for r in known if r["part"] == "bright"]
limits = [-math.log(0.05) * len(bright) / len(helium(rows)) for rows in (bright, [r for r in bright if r["usual_colors"] == "1"])]
print("bright part, none seen: fewer than %.1f with the usual colors, fewer than %.1f of all kinds" % tuple(limits))
expect("bright limits", [round(x) for x in limits], [6, 12])


# 4. the stars that ESA's program calls Wolf-Rayet stars, without the five in Crowther and Smith's paper
def exact(k, n):
    "exact range that holds in 95 of 100 cases"
    tail = lambda p, a, b: sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(a, b + 1))

    def solve(f):
        a, b = 0.0, 1.0
        for _ in range(60):
            m = (a + b) / 2
            a, b = (m, b) if f(m) else (a, m)
        return a
    low = 0.0 if k == 0 else solve(lambda p: tail(p, k, n) < 0.025)
    high = 1.0 if k == n else solve(lambda p: tail(p, 0, k) > 0.025)
    return round(100 * low), round(100 * high)


esa = [r for r in STARS if r["group"] == "ESA" and not r["Crowther_Smith"]]
expect("ESA's stars", three(esa), (48, 35, 20))
for flags, want, want_new in (("012", (15, 10, 10), (6, 6)), ("34", (33, 25, 10), (20, 5))):
    rows = [r for r in esa if r["ESA_flag"] in flags]
    fresh = [r for r in rows if r["among_the_122"] != "yes"]
    print("ESA's flags %s: %d stars, %d judged, %d with helium (%d to %d in 100), again %d | without the nine of the 122: %d of %d" % (
        (" ".join(flags),) + three(rows) + exact(len(helium(rows)), len(judged(rows))) + (len(again(rows)), len(helium(fresh)), len(judged(fresh)))))
    expect("flags " + flags, three(rows), want)
    expect("flags, new ones " + flags, (len(judged(fresh)), len(helium(fresh))), want_new)
print("the five in Crowther and Smith's paper:", ", ".join("%s (flag %s): %s" % (r["Crowther_Smith"], r["ESA_flag"], r["word"]) for r in STARS if r["Crowther_Smith"]))

# 5. the stars with helium twice that the parent entry doesn't have
SS433 = "G039.6941-02.2446"
new = [r for r in STARS if r["group"] != "known" and not r["Crowther_Smith"] and r["among_the_122"] != "yes" and r["star"] != SS433 and r["clear_again"] == "yes"]
around = [r for r in new if r["in_the_strip"] == "no"]
print("helium twice and not among the 122: %d stars, %d around the strip, %d in it" % (len(new), len(around), len(new) - len(around)))
for r in new:
    print("  %s %s %s, flag %s, %s | Badul: %s" % (r["star"], "around" if r in around else "inside", {"wN": "nitrogen", "wC": "carbon"}[r["ESA_class"]], r["ESA_flag"], "usual colors" if r["group"] == "question" else "other colors", r["Badul_list"] or "not listed"))
expect("new stars", (len(new), len(around)), (11, 7))
expect("named by ESA and listed by Badul", (sum(bool(r["ESA_class"]) for r in around), sum(bool(r["Badul_list"]) for r in around), sum(r["Badul_list"].startswith("candidate") for r in around)), (7, 7, 4))
print("everything fits")
