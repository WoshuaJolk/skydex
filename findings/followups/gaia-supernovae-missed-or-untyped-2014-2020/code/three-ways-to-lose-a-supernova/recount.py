"""Works out the sums of the follow-up again and checks them against the numbers in the text.
Python 3 alone, nothing to install: python3 recount.py. Ends with an error if a number doesn't fit.

What it does not do: it doesn't measure anything. The numbers of other teams are copied from their papers,
our own shares and their ranges from the studies behind this text. The three shares of Gaia's lights are counted
by numbers.py of the entry above."""
import csv
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ENTRY = HERE.parents[3] / "code" / "gaia-supernovae-missed-or-untyped-2014-2020" / "lights.csv"
wrong = []


def table(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def check(what, value, text, digits=0):
    ok = f"{value:.{digits}f}" == f"{text:.{digits}f}"
    if not ok:
        wrong.append(what)
    print(f"   {'ok   ' if ok else 'WRONG'} {what}: {value:.{digits + 1}f}  [text: {text}]")


gaps, searches = table(HERE / "gaps.csv"), table(HERE / "searches.csv")


def best(words, column="best"):
    row, = [g for g in gaps if words in g["which"]]
    return float(row[column])


print("1. Spirals seen edge-on: at most how many exploded giants are missing there?")
# Types II, Ib and Ic found 2016 to 2025, by tilt: from above, middle, edge-on
found = {"II": (105, 316, 116), "Ib and Ic": (39, 84, 35)}
edge, total = sum(v[2] for v in found.values()), sum(map(sum, found.values()))
print(f"   {edge} of {total} found ones lie in edge-on spirals")
# Upper end of the range (97.5 percent) of how many times rarer they are edge-on, for four ways of counting
for name, times, text, inside in (("planned, star formation corrected by radio light", 2.51, 25, 60), ("afterwards, light of an atlas", 2.24, 21, None),
                                  ("afterwards, corrected by 60 micrometers", 2.12, 20, None), ("afterwards, without the length formula", 1.96, 17, 49)):
    missing = edge * (times - 1)
    check(f"{name}: {times} times, {missing:.0f} missing, of 100 in all spirals", 100 * missing / (total + missing), text)
    if inside:
        check("   the same, of 100 in the edge-on spirals alone", 100 * (1 - 1 / times), inside)
    if "planned" in name:
        check("   as in gaps.csv", 100 * missing / (total + missing), best("planned count", "highest"), 1)
    if "formula" in name:
        check("   as in gaps.csv", 100 * missing / (total + missing), best("length formula", "highest"), 1)

print("2. Exploded giants a year hidden by dust within 130 million light-years")
year = 142 / 8  # 142 found in the eight years 2016 to 2023 (Ma and others 2025)
check("found a year", year, 18)
for who, words, text in (("Mattila's average", "on average", (2, 4, 11)), ("Jencson's share", "within 35 megaparsecs", (4, 11, 32))):
    for column, t in zip(("lowest", "best", "highest"), text):
        h = best(words, column)
        check(f"{who}, {h} in 100", year * h / (100 - h), t)
mean = (best("on average") + best("within 35 megaparsecs")) / 2
check(f"mean of both shares, {mean:.1f} in 100, in eight years (Ma and others add 57)", 142 * mean / (100 - mean), 57)

print("3. Jencson's share: 5 hidden of 13, with a range that holds the truth in 90 of 100 cases")


def at_most(k, n, p):
    """Chance of k or fewer out of n"""
    s, term = 0.0, (1 - p) ** n
    for i in range(k + 1):
        s += term
        term *= (n - i) / (i + 1) * p / (1 - p)
    return s


def solve(f):
    a, b = 1e-9, 1 - 1e-9
    for _ in range(100):
        m = (a + b) / 2
        a, b = (m, b) if f(m) else (a, m)
    return a


check("share", 100 * 5 / 13, 38.5, 1)
check("low end", 100 * solve(lambda p: 1 - at_most(4, 13, p) < 0.05), 17)
check("high end", 100 * solve(lambda p: at_most(5, 13, p) > 0.05), 65)

print("4. Reported, but without a kind")
for n, text in ((2, 2), (8, 8), (13, 12)):
    check(f"near us: {n} beside 96 with a kind", 100 * n / (96 + n), text)
typed, untyped = 877, 793
if ENTRY.exists():
    groups = [r["group_of_2214"] for r in table(ENTRY)]
    check("with a kind, counted in the table of the entry", groups.count("typed"), typed)
    check("without a kind, counted in the table of the entry", groups.count("reported, no type"), untyped)
else:
    print("   (the table of the entry isn't here, so 877 and 793 are taken as given)")
learned = 106  # with a kind, but Gaia's program had learned from them; taken as given
n = typed + learned + untyped
check("lights together", n, 1776)
p, z = untyped / n, 1.96
middle, half = (p + z * z / 2 / n) / (1 + z * z / n), z * (p * (1 - p) / n + z * z / 4 / n / n) ** 0.5 / (1 + z * z / n)
check(f"share {100 * p:.1f} in 100, upper end of its range", 100 * (middle + half), 47)

print("5. The tests of our searches")
for s in searches:
    share = lambda v: float(v.split()[0]) / 100 * float(s["tested"]) if v.endswith("in 100") else float(v)
    if s["mark"]:
        passed, mark = share(s["passed"]), share(s["mark"])
        met = passed >= mark if s["mark_is"] == "at least" else passed <= mark
        if met != (s["met"] == "yes"):
            wrong.append(s["search"])
        print(f"   {'met   ' if met else 'missed'} {s['search']}: {s['passed']}{' of ' + s['tested'] if s['tested'] else ''}, {s['mark_is']} {s['mark']} asked")
    else:
        print(f"   no mark {s['search']}: {s['passed']} of {s['tested']}")

if wrong:
    sys.exit("These don't fit the text: " + "; ".join(wrong))
print("All numbers fit the text.")
