"""Counts the numbers of this entry again from the attached tables. Plain Python, no packages, a second.

    python3 check.py

It says whether the text has the same numbers. It doesn't repeat the work on the raw lists, photons and pictures."""
import csv
import sys
from collections import Counter
from math import exp
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAGE = HERE.parent.parent / (HERE.name + ".md")
texts = [p.read_text(encoding="utf-8") for p in (PAGE, HERE / "README.md") if p.exists()]
page = " ".join(" ".join(texts).split()) if PAGE.exists() else None
wrong = []


def table(name):
    with open(HERE / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def say(what, got, expected, words=None):
    """compare a count with the number we gave, and look for the words in the page or the README"""
    same = got == expected
    there = words is None or page is None or words in page
    print("%s %s: %s%s%s" % ("  " if same and there else "!!", what, got, "" if same else "   WE GAVE %s" % (expected,), "" if there else "   NOT IN THE TEXT: " + words))
    if not (same and there):
        wrong.append(what)


# ---------------------------------------------------------------- 1. the 260, step by step
all260 = table("all_260.csv")
WORDS = ["shone for days", "short flash", "can't tell", "not a real source"]
PLACES = ["bright galaxy", "fainter galaxy", "known white dwarf, star pair or similar", "star that could do it", "nothing bright"]
galaxy = lambda r: r["stands_there"] in PLACES[:2]
plan = [r for r in all260 if r["passes_strict_bar"] == "yes" or galaxy(r)]
clean = [r for r in plan if r["hot_white_dwarf"] == "no" and r["star_moved_away"] == "no"]
count = lambda rows, column, names: tuple(Counter(r[column] for r in rows)[n] for n in names)
days = lambda rows: [r for r in rows if r["light_in_1990"] == WORDS[0]]
say("look gone, count by the plan, without lookalikes", (len(all260), len(plan), len(clean)), (260, 206, 187), "| All together | 260 | 206 | 187 |")
among = lambda column: sum(r[column] == "yes" for r in plan)
say("don't count by the plan; among the rest hot white dwarfs, fast stars", (len(all260) - len(plan), among("hot_white_dwarf"), among("star_moved_away")), (54, 16, 3), "54 of the 260")
for i, (name, row) in enumerate(zip(WORDS, [(198, 151, 133), (19, 17, 17), (22, 17, 16), (21, 21, 21)])):
    label = ["Shone for days", "Short flash", "Can't tell", "Not a real source by our test"][i]
    cells = "| %s | %d | %d | %s |" % (label, row[0], row[1], "**%d**" % row[2] if i == 0 else row[2])
    say(name, tuple(count(rows, "light_in_1990", WORDS)[i] for rows in (all260, plan, clean)), row, cells)
say("what stands at the 133", count(days(clean), "stands_there", PLACES), (44, 46, 4, 7, 32), "| Nothing bright | 32 |")
say("what stood at the first 198", count(days(all260), "stands_there", PLACES), (44, 47, 48, 13, 46))
say("places of the 198 where a white dwarf or star goes first", sum(count(days(all260), "stands_there", PLACES[2:4])), 61, "At 61 of them")
say("only by the looser bar for galaxies, bright ones", sum(r["passes_strict_bar"] == "no" for r in days(clean) if r["stands_there"] == PLACES[0]), 2, "Two of the 44")
say("the same, fainter ones", sum(r["passes_strict_bar"] == "no" for r in days(clean) if r["stands_there"] == PLACES[1]), 3, "Three of the 46")
beside = lambda column: sum(int(r[column]) for r in days(all260)) / 4
say("by chance: bright, fainter", (beside("bright_galaxies_at_four_places_beside"), beside("fainter_galaxies_at_four_places_beside")), (3.5, 8.5), "| Bright galaxy (up to magnitude 17.5) | **44** | 3.5 |")
say("lost 95% or more, of the 260", sum(r["left_today"] == "under 5%" for r in all260), 126)

# ---------------------------------------------------------------- 2. hot white dwarfs
hot = table("hot_white_dwarfs.csv")
first = [r for r in hot if float(r["left_today_percent_first_bar"]) < 10]
strict = [r for r in hot if float(r["left_today_percent_strict_bar"]) < 10]
say("hot white dwarfs among the 9,015, look gone, also by the strict bar", (len(hot), len(first), len(strict)), (44, 41, 15), "41 of the 44")
say("what the other three have left, percent", sorted(round(float(r["left_today_percent_first_bar"])) for r in hot if r not in first), [11, 14, 17])
say("temperature and brightness limits", (min(int(r["temperature_kelvin"]) for r in hot) > 22000, max(float(r["magnitude_g"]) for r in hot) < 17.5), (True, True))

# ---------------------------------------------------------------- 3. the galaxies
g = table("candidates.csv")
bright = [r for r in g if r["group"] == "bright"]
say("galaxies in the table, bright ones", (len(g), len(bright)), (71, 44))
say("bright ones: active, quiet, lines, unknown", count(bright, "kind", ["active", "quiet", "lines", "unknown"]), (27, 3, 3, 11), "27 have an active center")

say("bright ones with a color below minus 0.7, below minus 0.9", tuple(sum(float(r["color_hr1"]) < x for r in bright) for x in (-0.7, -0.9)), (5, 1), "Five of the 44")

# ---------------------------------------------------------------- 4. the later pictures
later = table("looked_again.csv")
eight = {r["galaxy"] for r in later if r["group"] == "bright"}
shone = {r["galaxy"] for r in later if r["group"] == "bright" and not r["share_of_1990_percent"].startswith(("at most", "can't")) and "weakly" not in r["note"]}
say("bright galaxies seen again by ROSAT, of them clearly shining", (len(eight), len(shone)), (8, 6), "at least 6 of 8")
say("no later look", len(bright) - len(eight), 36, "For the other 36")

# ---------------------------------------------------------------- 5. the whole sky
w = table("weights.csv")
size = lambda r: float(r["stands_for_so_many_on_the_whole_sky"])


def limit(n, tail):
    """mean number at which n or fewer (upper) or n or more (lower) come out with a chance of 2.5 in 100"""
    def below(m, k):
        t = s = exp(-m)
        for i in range(1, k + 1):
            t *= m / i
            s += t
        return s
    lo, hi = 0.0, 200.0
    for _ in range(100):
        mid = (lo + hi) / 2
        too_low = below(mid, n) > 0.025 if tail == "upper" else 1 - below(mid, n - 1) < 0.025
        lo, hi = (mid, hi) if too_low else (lo, mid)
    return lo


def sky(rows, kinds, centers=None):
    """number of galaxies, and number on the whole sky with its 95% range, chance taken off"""
    found = [size(r) for r in rows if r["stands_there"] in kinds and (centers is None or r["center"] in centers)]
    chance = sum(size(r) * int(r["bright_galaxies_at_four_places_beside"]) for r in rows) / 4
    if PLACES[1] in kinds:
        chance += sum(size(r) * int(r["fainter_galaxies_at_four_places_beside"]) for r in rows) / 4
    n, mean = len(found), sum(found) / len(found)
    return n, round(sum(found) - chance), round(limit(n, "lower") * mean - chance), round(limit(n, "upper") * mean - chance)


say("sources that lost 95% or more, above the brightness limit", len(w), 63)
say("whole sky, bright galaxies: found, number, from, to", sky(w, PLACES[:1]), (14, 58, 30, 100), "58 (30 to 100)")
say("with the fainter ones", sky(w, PLACES[:2])[1:], (101, 60, 155), "| 101 | 60 to 155 |")
say("without a known active center", sky(w, PLACES[:1], ["quiet", "lines", "unknown"]), (5, 21, 4, 54), "| 21 | 4 to 54 |")
say("only those with a color below 0 in 1990", sky([r for r in w if r["color_in_1990"] == "soft"], PLACES[:1]), (6, 23, 6, 53), "| 23 | 6 to 53 |")

print("\nAll numbers agree." if not wrong else "\nDON'T AGREE: " + "; ".join(wrong))
if page is None:
    print("The page itself isn't here, so only the numbers were compared.")
sys.exit(bool(wrong))
