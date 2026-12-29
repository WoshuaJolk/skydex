"""Counts the numbers of the entry again from pairs-131.csv and known-60.csv. Plain Python 3, no packages, a few seconds."""
import csv
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
TRIES = 20000


def read(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(what, found, expected, slack=0):
    good = abs(found - expected) <= slack
    print("%-5s %s: %s" % ("ok" if good else "WRONG", what, found))
    if not good:
        raise SystemExit("expected %s" % expected)


def spread(steps):
    """Sum of the steps, and the range that holds 95 of 100 sums when the pairs are drawn anew."""
    dice = random.Random(29)
    sums = sorted(sum(dice.choices(steps, k=len(steps))) for _ in range(TRIES))
    return sum(steps), sums[TRIES // 40], sums[-TRIES // 40]


def limits(n):
    """Smallest and largest true mean for which n or a more extreme count still comes in 2.5 of 100 cases."""
    def up_to(k, mean):
        return sum(math.exp(-mean) * mean ** i / math.factorial(i) for i in range(k + 1))

    def solve(test):
        a, b = 0.0, 100.0
        for _ in range(60):
            m = (a + b) / 2
            a, b = (m, b) if test(m) else (a, m)
        return a
    return solve(lambda m: 1 - up_to(n - 1, m) < 0.025), solve(lambda m: up_to(n, m) > 0.025)


PAIRS, KNOWN = read("pairs-131.csv"), read("known-60.csv")
yes = lambda row, column: int(row[column] == "yes")
past = lambda r: float(r["first_closest_future_ms"]) > 2 * float(r["first_closest_past_ms"])
future = lambda r: float(r["first_closest_past_ms"]) > 2 * float(r["first_closest_future_ms"])

print("1. THE SECOND PROGRAM'S WORDS (yes / can't tell / no)")
for title, rows, columns in (("our pairs", PAIRS, ("second_past", "second_future")), ("pairs by chance", PAIRS, ("chance_past", "chance_future")), ("published pairs", KNOWN, ("second_past", "second_future"))):
    words = [" / ".join(str(sum(r[c] == w for r in rows)) for w in ("yes", "can't tell", "no")) for c in columns]
    print("   %-16s %3d   past %-13s future %s" % (title, len(rows), words[0], words[1]))
check("our pairs that meet in the past", sum(yes(r, "second_past") for r in PAIRS), 59)
check("pairs by chance that meet in the past", sum(yes(r, "chance_past") for r in PAIRS), 17)
check("published pairs that meet in the past", sum(yes(r, "second_past") for r in KNOWN), 24)

print("\n2. HOW MANY MORE THAN BY CHANCE (range that holds in 95 of 100 redrawn lists)")


def more(title, rows, expected=None):
    s, a, b = spread([yes(r, "second_past") - yes(r, "chance_past") for r in rows])
    named = sum(r["word"].startswith("probably") for r in rows)
    print("   %-48s %3d pairs: %2d against %2d, %2d more (%d to %d); named %d" % (title, len(rows), sum(yes(r, "second_past") for r in rows), sum(yes(r, "chance_past") for r in rows), s, a, b, named))
    if expected:
        check("lower end", a, expected, 1)


astdys = lambda r: r["in_astdys_list"] == "yes"
hixson = lambda r: r["in_hixson_list"] != "no"
more("all", PAIRS, 30)
more("in AstDyS's list of close neighbors", [r for r in PAIRS if astdys(r)])
more("two numbers, not in AstDyS's list", [r for r in PAIRS if r["in_astdys_list"] == "no"])
more("partner has no number", [r for r in PAIRS if r["in_astdys_list"].startswith("partner")])
more("all without the ones in AstDyS's list", [r for r in PAIRS if not astdys(r)], 26)
more("in Erich Hixson's table of close matches", [r for r in PAIRS if hixson(r)])
more("in neither of the two", [r for r in PAIRS if not astdys(r) and not hixson(r)], 13)
s, a, b = spread([yes(r, "second_past") - yes(r, "second_future") for r in PAIRS])
print("   our pairs, past less future: %d (%d to %d)" % (s, a, b))

print("\n3. BOTH PROGRAMS TOGETHER")
P = [r for r in PAIRS if past(r) and yes(r, "second_past")]
F = [r for r in PAIRS if future(r) and yes(r, "second_future")]
check("first program at least twice as close in the past", sum(map(past, PAIRS)), 74)
check("first program at least twice as close in the future", sum(map(future, PAIRS)), 9)
check("both programs toward the past", len(P), 48)
check("both programs toward the future", len(F), 4)
check("pairs that pass both ways", sum(r in F for r in P), 0)
check("the 48 are the ones with the word 'probably'", sum((r in P) == r["word"].startswith("probably") for r in PAIRS), 131)
print("   by luck alone toward the past: about %d, range %.0f to %.0f" % ((len(F),) + limits(len(F))))
for a, b in ((0, 3), (3, 6), (6, 99)):
    inside = lambda r: a <= float(r["paths_differ_ms"]) < b
    print("   paths differ by %d to %d m/s: %d pairs, past %d, future %d" % (a, b, sum(map(inside, PAIRS)), sum(map(inside, P)), sum(map(inside, F))))
check("of the 48, also 'yes' toward the future", sum(yes(r, "second_future") for r in P), 7)
times = [sorted((float(r["first_time_past_kyr"]), float(r["second_time_past_kyr"]))) for r in P]
check("of the 48, times that agree within a factor of 1.5", sum(b / a <= 1.5 for a, b in times), 39)
check("largest share of luck among the 48 is below 1 in 100,000", int(max(float(r["share_of_luck"]) for r in P) < 1e-5), 1)

print("\n4. OTHER LISTS")
for word in ("probably", "close pair"):
    rows = [r for r in PAIRS if r["word"].startswith(word)]
    print("   %-10s %3d: in AstDyS's list %d, in Erich Hixson's table %d, in neither %d" % (word, len(rows), sum(map(astdys, rows)), sum(map(hixson, rows)), sum(not astdys(r) and not hixson(r) for r in rows)))
print("   on Erich Hixson's short list: " + "; ".join(r["asteroid"] + " and " + r["partner"] for r in PAIRS if r["in_hixson_list"].startswith("short")))
print("\nAll numbers fit.")
