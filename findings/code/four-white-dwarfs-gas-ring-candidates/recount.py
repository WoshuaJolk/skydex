"""Counts the numbers of the entry again from the tables beside it. Plain Python 3, no packages, a second or two."""
import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def read(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(what, found, expected, slack=0.0):
    good = abs(found - expected) <= slack
    print("%-5s %s: %s" % ("ok" if good else "WRONG", what, round(found, 3) if isinstance(found, float) else found))
    if not good:
        raise SystemExit("expected %s" % expected)


def poisson_limits(n):
    """The true numbers between which n finds are no surprise (95 in 100)."""
    def up_to(k, m):
        return sum(math.exp(-m) * m ** i / math.factorial(i) for i in range(k + 1))

    def solve(test):
        a, b = 0.0, 50.0
        for _ in range(60):
            m = (a + b) / 2
            a, b = (m, b) if test(m) else (a, m)
        return a
    return (solve(lambda m: 1 - up_to(n - 1, m) < 0.025) if n else 0.0), solve(lambda m: up_to(n, m) > 0.025), solve(lambda m: up_to(n, m) > 0.05)


def numbers(text):
    return [float(x) for x in text.split()]


HITS, ALL, STARS = read("hits-63.csv"), read("all-stars.csv"), read("candidates.csv")
NIGHTS, NAMELESS, KNOWN = read("other-nights.csv"), read("nameless-checks.csv"), read("known-answers.csv")
kind = lambda word: [r for r in HITS if r["what_it_is"].startswith(word)]
FOUR = kind("CANDIDATE")

print("1. THE LIST AND THE HITS")
judged = [r for r in ALL if r["in_errors"]]
check("white dwarfs with new spectra", len(ALL), 18872)
check("could be judged", len(judged), 18839)
check("hits", len(HITS), 63)
for r in HITS:
    lines = [float(r["ca%d_angstrom" % k]) for k in (8500, 8544, 8664)]
    if not (float(r["three_lines_in_errors"]) >= 5.5 and float(r["weakest_line_in_errors"]) >= 2 and min(lines) >= 0.33 * sum(lines) / 3 and abs(float(r["shift_km_s"])) <= 140):
        raise SystemExit("WRONG: %s breaks the rule" % r["star"])
    total, error, times = (float(r["three_lines_" + k]) for k in ("angstrom", "error", "in_errors"))
    if abs(sum(lines) - total) > 0.02 or abs(total - times * error) > 0.01 + 0.006 * times:
        raise SystemExit("WRONG: the lines of %s don't add up" % r["star"])
print("ok    all 63 keep the rule: 5.5 errors together, 2 in each line, none below a third of the average, shift up to 140 km/s")
print("      %d stars reach 5.5 errors, the others break another part of the rule" % sum(float(r["in_errors"]) >= 5.5 for r in judged))
for what, word, n in (("candidates", "CANDIDATE", 4), ("tentative before, seen again", "tentative", 1), ("listed rings", "listed ring", 4), ("known to teams with Hubble", "known to", 2),
                      ("pairs, one star feeds the other", "pair: the white dwarf feeds", 16), ("pairs, a red star shows", "pair: light of a red star", 7), ("pairs, steady change of light in lists on Skydex", "pair: steady change of light", 5), ("probably pairs, narrow hydrogen or helium glows", "probably a pair", 19),
                      ("unclear", "unclear", 2), ("not seen again", "not seen again", 3)):
    check(what, len(kind(word)), n)
check("pairs or probably pairs together", len(kind("pair")) + len(kind("probably a pair")), 47)
check("hits on no list we had before the look (15 were allowed)", len(HITS) - len(kind("listed ring")), 59)

print("\n2. FALSE HITS")
share = 1 / (7984 + 11984.0)
check("false hits to be expected, 1 in 19,968 tries", share * len(judged), 0.94, 0.01)
check("they can't be more than (95 in 100 sure)", poisson_limits(1)[2] * share * len(judged), 4.5, 0.05)
m = share * len(judged)
check("chance of three false hits or more", 1 - math.exp(-m) * (1 + m + m * m / 2), 0.07, 0.005)
for what, n, found in (("published ring", 5, 4), ("pair once taken for a ring", 1, 0), ("ordinary star", 49, 0)):
    rows = [r for r in KNOWN if r["what"] == what and r["found"] != "could not be judged"]
    check("known answers, %s, of %d" % (what, len(rows)), sum(r["found"] == "yes" for r in rows), found)
    check("   so many could be judged", len(rows), n)

print("\n3. THE FIVE STARS")
for r in STARS:
    h = next(x for x in HITS if x["gaia_dr3"] == r["gaia_dr3"])
    print("   %-26s %s  %4.1f +- %.1f angstroms = %5.2f errors, %s km/s wide" % (r["star"], r["night"], float(r["three_lines_angstrom"]), float(r["three_lines_error"]), float(r["three_lines_in_errors"]), r["width_km_s"]))
    check("   light years", round(3261.56 / float(r["parallax_mas"])), int(r["light_years"]), 3)
    most = max(0.0, (float(h["narrow_hydrogen_angstrom"]) + 3 * float(h["narrow_hydrogen_error"])) / float(h["three_lines_angstrom"]))
    check("   narrow hydrogen at most, times the three lines", round(most, 2), float(r["hydrogen_at_most_over_lines"]), 0.011)
glow = [float(r["narrow_hydrogen_angstrom"]) / float(r["three_lines_angstrom"]) for r in kind("probably a pair")]
check("the same in the 19 pairs with a narrow glow, least", min(glow), 0.28, 0.005)
check("the same, most", max(glow), 1.38, 0.01)

print("\n4. OTHER NIGHTS")
for star, seen, asked in (("WD J195913.04+220852.31", 1, 1), ("WD J230752.92-000207.45", 2, 3), ("WD J152045.95-035452.03", 0, 1), ("WD J213352.72+242747.79", 0, 1)):
    rows = [r for r in NIGHTS if r["star"] == star]
    check("%s, shown again on so many of %d" % (star, len(rows)), sum(r["shown"] == "yes" for r in rows), seen)
    check("   so many were asked", len(rows), asked)

weak = {r["star"]: r for r in HITS if float(r["three_lines_in_errors"]) < 9}
again = {}
for r in NIGHTS:
    if r["star"] in weak and r["spectrum"].startswith("Sloan release 20"):
        again[r["star"]] = again.get(r["star"], False) or r["shown"] == "yes"
known = [s for s in again if weak[s]["what_it_is"].startswith(("listed ring", "known to"))]
check("hits below 9 errors with another night in release 20", len(again), 6)
check("   known rings among them", len(known), 3)
check("   known rings that showed the lines again", sum(again[s] for s in known), 3)
check("   others that showed the lines again", sum(again[s] for s in again if s not in known), 0)

print("\n5. MEASURED AGAIN WITHOUT NAMES")
for n, what, yes, asked in (("1", "hit", 13, 15), ("1", "listed ring", 4, 4), ("1", "ordinary star", 0, 19), ("1", "planted ring", 16, 19), ("2", "ordinary star", 0, 18), ("2", "planted ring", 18, 18)):
    rows = [r for r in NAMELESS if r["check"] == n and r["what"] == what]
    check("check %s, %s, yes in so many of %d" % (n, what, len(rows)), sum(r["answer"] == "yes" for r in rows), yes)
    check("   so many were asked", len(rows), asked)
check("candidates with a yes", sum(r["nameless_check"] == "yes" for r in FOUR), 4)

print("\n6. PAIRS: DOES THE LIGHT BEAT, DO THE LINES MOVE?")
practice = {"WD J100622.08-701404.58", "WD J075117.01+100016.25"}
clear = [r for r in kind("pair") if r["star"] not in practice]
light = [r for r in clear if r["tess_beat"] != "not measured"]
beat = [r for r in light if r["tess_beat"] == "yes"]
check("clear pairs with light from TESS, besides two for practice", len(light), 20)
check("   with a beat", len(beat), 10)
check("   fastest beat, hours", min(float(r["beat_hours"]) for r in beat), 0.65, 0.005)
check("   slowest beat, hours", max(float(r["beat_hours"]) for r in beat), 7.1, 0.005)
check("   weakest, percent", min(min(numbers(r["beat_percent"])) for r in beat), 0.9, 0.01)
check("   strongest, percent", max(max(numbers(r["beat_percent"])) for r in beat), 21.09, 0.01)
well = [r for r in light if min(numbers(r["tess_noise_percent"])) <= 0.75]
check("clear pairs measured well (noise up to 0.75 percent)", len(well), 11)
check("   with a beat", sum(r["tess_beat"] == "yes" for r in well), 7)
by_light = lambda r: r["what_it_is"].startswith("pair: steady change")
check("clear pairs, without those called pairs because of their steady light", sum(not by_light(r) for r in light), 15)
check("   with a beat", sum(r["tess_beat"] == "yes" and not by_light(r) for r in light), 6)
check("the same, measured well", sum(not by_light(r) for r in well), 9)
check("   with a beat", sum(r["tess_beat"] == "yes" and not by_light(r) for r in well), 5)
NAMED = "J2245+2016 J2353-3851 J0811+0539 J2026+4116 J1502+3334 J0644-0045 J1339+4847 J1811+4455".split()
short = lambda r: r["star"][3:8] + r["star"][13:18]
named = [r for r in light if short(r) in NAMED]
check("pairs named beforehand", len(named), 8)
check("   with a beat (at least 4 were asked for)", sum(r["tess_beat"] == "yes" for r in named), 5)
check("   without the two called pairs because of their steady light", sum(not by_light(r) for r in named), 6)
check("   with a beat", sum(r["tess_beat"] == "yes" and not by_light(r) for r in named), 3)
slow = [short(r) for r in well if r["tess_beat"] == "no" and "Swan" in r["others_say"] and float(r["others_say"].split(" hours")[0].split()[-1]) > 8]
check("   quiet, but slower than 8 hours by Swan and others (%s)" % ", ".join(slow), len(slow), 2)
probable = [r for r in kind("probably a pair") if r["tess_beat"] != "not measured"]
quiet = [r for r in probable if r["tess_beat"] == "no"]


def earlier(r):
    """All periods in hours that others give for a star."""
    return [float(r[k]) for k in ("joce_hours", "vsx_hours") if r[k]] + [float(w.split()[-1]) for w in r["others_say"].split(" hours")[:-1]]


check("probably pairs with light from TESS", len(probable), 15)
check("   quiet", len(quiet), 6)
check("   of these slower than 8 hours by others (%s)" % ", ".join("%s %.1f" % (short(r), min(earlier(r))) for r in quiet if earlier(r)), sum(bool(earlier(r)) and min(earlier(r)) > 8 for r in quiet), 6)
rings = kind("listed ring") + kind("known to")
check("known rings with light from TESS", sum(r["tess_beat"] != "not measured" for r in rings), 6)
check("   with a beat", sum(r["tess_beat"] == "yes" for r in rings), 0)
check("known rings asked whether their lines move", sum(r["lines_move"] in ("yes", "no") for r in rings), 2)
check("   noticed", sum(r["lines_move"] == "yes" for r in rings), 0)
lines = [r for r in kind("pair") if r["lines_move"] in ("yes", "no")]
check("clear pairs with two exposures or more", len(lines), 24)
check("   noticed by their lines", sum(r["lines_move"] == "yes" for r in lines), 5)
second = [r for r in lines if r["second_night"] == "yes"]
check("   of these with a second night", len(second), 10)
check("   noticed", sum(r["lines_move"] == "yes" for r in second), 3)

print("\n7. WHAT OTHERS HAD BEFORE")
check("stars in the Variable Star Index", sum(bool(r["vsx_name"]) for r in HITS), 39)
check("   with a period", sum(bool(r["vsx_hours"]) for r in HITS), 30)
check("   feeding pairs", sum(bool(r["vsx_name"]) for r in kind("pair: the white dwarf feeds")), 16)
check("   probably pairs", sum(bool(r["vsx_name"]) for r in kind("probably a pair")), 15)
check("   candidates and known rings, also in joce's tables", sum(bool(r["vsx_name"] or r["joce_hours"]) for r in FOUR + kind("tentative") + rings), 0)
check("stars in joce's tables", sum(bool(r["joce_hours"]) for r in HITS), 19)
check("   of the five called pairs because of them", sum(bool(r["joce_hours"]) for r in HITS if by_light(r)), 5)
check("stars that SIMBAD calls a pair", sum(r["simbad_kind"] in ("CV*", "CV?", "**", "EB*") for r in HITS), 23)
check("pairs and probably pairs of which others had written, or known their change of light", sum(bool(r["others_say"]) for r in kind("pair") + kind("probably a pair")), 44)
beats = [r for r in light + probable if r["tess_beat"] == "yes"]
ratio = {r["star"]: [h / float(r["beat_hours"]) for h in earlier(r)] for r in beats}
same = [s for s in ratio if any(abs(q - 1) < 0.002 for q in ratio[s])]
twice = [s for s in ratio if s not in same and any(abs(q - 2) < 0.006 for q in ratio[s])]
check("pairs or probably pairs with a beat", len(beats), 19)
check("   same time by others", len(same), 14)
check("   twice our time by others", len(twice), 4)
check("   no earlier time (%s)" % ", ".join(s for s in ratio if s not in same + twice), len(beats) - len(same) - len(twice), 1)
near = [r for r in beats if r["joce_hours"] and abs(float(r["joce_hours"]) / float(r["beat_hours"]) - 1) < 0.0011]
check("   in joce's tables with the same time to within 0.1 percent", len(near), 12)

print("\n8. HOW COMMON?")
rings = [r for r in FOUR + kind("tentative") + kind("listed ring") if float(r["three_lines_angstrom"]) >= 15]
rate = sum(1000 / float(r["would_be_found_in"]) for r in rings)
low, high, _ = poisson_limits(len(rings))
check("rings of 15 angstroms or more, if the four and J2307-0002 are rings", len(rings), 6)
check("so many of 1,000 white dwarfs", rate, 0.50, 0.005)
check("   at least", rate * low / len(rings), 0.18, 0.005)
check("   at most", rate * high / len(rings), 1.08, 0.01)
print("\nAll numbers fit.")
