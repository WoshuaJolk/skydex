"""Counts the numbers of the entry again from the three tables beside it. Python 3, nothing to install, a few seconds.

What it does not do: the ranges (they need 1,000 rounds with drawn lights) and the reading of the spectra.
Made by us; the text's numbers stand in brackets."""
import csv
import pathlib
from collections import Counter

HERE = pathlib.Path(__file__).parent


def table(name):
    return list(csv.DictReader(open(HERE / name, encoding="utf-8")))


lights, known = table("lights.csv"), table("known_lights.csv")
WORDS = ("Ia", "core collapse", "glow", "unclear")
KINDS = ("type Ia", "core collapse", "no supernova")
# Of the reported lights without a kind in the lists, this share are supernovae (from the galaxies beside them)
SHARE_REAL = {"others": 0.89, "Gaia alone": 0.93}


def bright(g):
    return float(g) < 18


# How often a known light of each kind gets each word, for lights brighter and fainter than magnitude 18
chance = {}
for b in (True, False):
    rows = []
    for kind in KINDS:
        n = [0.1 + sum(k["kind"] == kind and k["word"] == w and bright(k["brightness_as_read_G"]) == b for k in known) for w in WORDS]
        rows.append([v / sum(n) for v in n])
    chance[b] = rows


def share_of_supernovae(unreported, b):
    """Turns the words around: which mixture of kinds gives these words?"""
    n = [sum(r["word_if_in_no_list"] == w for r in unreported) for w in WORDS]
    mix = [1 / 3] * 3
    for _ in range(600):
        q = [sum(mix[k] * chance[b][k][w] for k in range(3)) for w in range(4)]
        mix = [mix[k] * sum(chance[b][k][w] * n[w] / q[w] for w in range(4)) / sum(n) for k in range(3)]
    return (mix[0] + mix[1]) / sum(mix)


def weight(r):
    return 0.5 if r["used_to_train_Gaias_program"] == "yes" else 1.0


asked = [r for r in lights if r["word_if_in_no_list"]]
reported = [r for r in lights if float(r["brightest_G"]) <= 19 and r["who_reported_it"] in SHARE_REAL]


def row(name, chosen, page, weight=weight):
    none = 0
    for b in (True, False):
        u = [r for r in asked if chosen(r) and bright(r["brightest_G"]) == b]
        if u:
            none += share_of_supernovae(u, b) * sum(map(weight, u))
    n = {}
    for who, real in SHARE_REAL.items():
        n[who] = sum(weight(r) * (1 if r["kind_in_the_lists"] == "supernova" else 0 if r["kind_in_the_lists"] else real) for r in reported if chosen(r) and r["who_reported_it"] == who)
    s = none + n["Gaia alone"] + n["others"]
    print(f"   {name:24s} lights in no list {sum(map(chosen, asked)):4d} | supernovae {s:5.0f} | in no list {100 * none / s:5.1f} | only Gaia's alerts {100 * n['Gaia alone'] / s:5.1f} | other telescopes {100 * n['others'] / s:5.1f}   [{page}]")


def year(r):
    return float(r["year"] or 0)


print(f"1. {len(lights)} lights that Gaia's program calls supernovae; {len(asked)} in no list, {len(reported)} reported, down to magnitude 19")
print("   Of 100 supernovae among them, by where they stood at the end of 2020:")
row("all", lambda r: True, "20, 21, 59")
row("all, nobody at half", lambda r: True, "about 2,170; 20 in no list", lambda r: 1.0)
row("July 2014 to 2015", lambda r: 2014 <= year(r) < 2016, "53, 3, 44")
row("2016", lambda r: 2016 <= year(r) < 2017, "19, 29, 52")
row("2017", lambda r: 2017 <= year(r) < 2018, "3, 44, 53")
row("2018 to January 2020", lambda r: 2018 <= year(r) < 2021, "3, 19, 78")
row("brighter than 17", lambda r: float(r["brightest_G"]) < 17, "6, 7, 87")
row("magnitude 17 to 18", lambda r: 17 <= float(r["brightest_G"]) < 18, "15, 22, 62")
row("magnitude 18 to 19", lambda r: float(r["brightest_G"]) >= 18, "29, 26, 45")
row("north of dec -30", lambda r: r["side_of_dec_-30"] == "north", "17, 18, 65")
row("south of dec -30", lambda r: r["side_of_dec_-30"] == "south", "26, 31, 43")

late = [r for r in asked if year(r) >= 2017]
print("   from 2017 on:", len(late), "lights in no list, words", dict(Counter(r["word_if_in_no_list"] for r in late)))

print("2. The three groups of the second table")
groups = Counter(r["group_of_2214"] for r in lights if r["group_of_2214"])
print("   ", dict(groups), "together", sum(groups.values()), "  [877, 793, 544; 2,214]")
typed = [r["kind_of_2214"] for r in lights if r["group_of_2214"] == "typed"]
print("    type Ia among those with a type:", f"{sum(k == 'type Ia' for k in typed)} of {len(typed)}", "  [58 in 100]")

print("3. The types we read from Gaia's small spectra")
w = Counter(r["word_if_reported_without_a_type"] for r in lights if r["word_if_reported_without_a_type"])
print("    reported without a type:", dict(w), "together", sum(w.values()), "  [263, 120, 19, 400; 802]")

print("4. Known since 22 December 2026, and Brandon Lang's list and types")
since = table("known-since.csv")
new = [r for r in since if r["named_after_22_dec_2026"] == "yes"]
print("    of the 553 named since:", len(new), dict(Counter(r["reported_by"] for r in new)), "  [118: 82, 23, 9, 3, 1]")
print("    of the 553 in Lang's list of 211:", sum(r["in_langs_list"] == "yes" for r in since), "  [98]")
typed = [r for r in since if r["group"] == "reported without a type"]
print("    of the 802 with a type by Lang:", len(typed), "| official now:", sum(r["official_type_since_28_dec_2026"] == "yes" for r in typed), "  [173; 90]")
both = [r for r in typed if r["our_word"] in ("type Ia", "core collapse")]
print("    both name a type:", len(both), dict(Counter(r["our_word"] for r in both)), "| agree:", sum((r["our_word"] == "type Ia") == (r["langs_kind"] == "Ia") for r in both), "  [140: 97, 43; 140]")
