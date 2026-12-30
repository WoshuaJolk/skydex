"""Counts the numbers of the entry again from the tables beside it. Plain Python 3, nothing to install:   python3 check.py"""
import csv, math
from pathlib import Path

H = Path(__file__).resolve().parent
R = lambda f: list(csv.DictReader(open(H / f, encoding="utf-8")))
lost, exam, today, second, known, added = [R(f + ".csv") for f in ("comets", "exam", "today", "second_comparison", "second_comparison_known", "addition")]
bad = []


def say(text, got, want):
    print(("ok     " if got == want else "WRONG  ") + text + ":", got if got == want else f"{got}, the text says {want}")
    if got != want:
        bad.append(text)


say("old comets compared", len(lost), 35)
say("of these lost comets, and comets seen once on long or uncertain orbits", [sum(r["kind"] == k for r in lost) for k in ("lost", "seen once")], [16, 19])
more = {r["comet"]: r for r in added}                                # the asteroids asked later, for three comets only
of = lambda r, what: int(more[r["comet"]][what]) if r["comet"] in more else 0
say("bodies asked for all, in the first comparison", max(int(r["bodies_asked"]) - of(r, "asteroids_added") for r in lost), 22119 + 907)
say("bodies that could be followed back there, comet by comet", [f([int(r["bodies_compared"]) - of(r, "bodies_compared") for r in lost]) for f in (min, max)], [21936, 23021])
say("pairs under the limit of 100", sum(int(r["pairs_under_limit"]) for r in lost), 0)
near = sorted((int(r["nearest_body_difference"]), r["comet"]) for r in lost)
say("nearest body", near[0], (309, "D/1977 C1 (Skiff-Kosai)"))
say("nearest body of the other 34", near[1][0], 3806)
say("comets with an entry of their own among the known ones", sum(r["own_entry_taken_out"] == "yes" for r in lost), 6)
for g, want in (("short", [13, 13]), ("long", [6, 8])):
    s = [r for r in exam if r["group"] == g]
    say(f"known answers under the limit, {g} periods", [sum(float(r["own_difference"]) <= 100 for r in s), len(s)], want)
say("missed", [r["comet"] for r in exam if float(r["own_difference"]) > 100], ["109P", "23P"])
once = [r for r in exam if r["expected_back"] == "no"]
say("of those once lost", [sum(float(r["own_difference"]) <= 100 for r in once), len(once)], [16, 17])
say("known answers with little room", sorted(round(float(r["own_difference"])) for r in exam if 50 < float(r["own_difference"]) <= 100), [72, 73])

# what the "no" is worth
say("comets that came back at least twice from 2000 to 2025 (at least 99 of 100 copies)", sum(float(r["share_with_two_or_more"]) >= 0.99 for r in today), 14)
first = {r["comet"]: float(r["share_the_first_choice_of_asteroids_lets_in"]) for r in today}
now = {r["comet"]: float(r["share_let_in_with_the_addition"]) for r in today}
say("of these with nearly all copies inside our first choice of asteroids", sum(v >= 0.98 for v in first.values()), 11)
say("those partly outside, in tenths", {k: round(10 * v) for k, v in first.items() if v < 0.98}, {"D/1952 B1 (Harrington-Wilson)": 8, "D/1977 C1 (Skiff-Kosai)": 1, "D/1918 W1 (Schorr)": 6})
say("with nearly all copies inside, now that the asteroids left out have been asked, too", sum(v >= 0.98 for v in now.values()), 14)
say("the column 'the_no_counts' says the same: yes, no", [sorted(r["comet"] for r in lost if r["the_no_counts"] == "yes") == sorted(k for k, v in now.items() if v >= 0.98), sum(r["the_no_counts"] == "no" for r in lost)], [True, 21])

# the addition: the asteroids that the first choice had left out, for three comets
say("asteroids added, followed back, under the limit, for each of the three", [(int(r["asteroids_added"]), int(r["bodies_compared"]), int(r["pairs_under_limit"])) for r in added], [(10547, 10547, 0)] * 3)
say("nearest body in the first comparison, among the added ones", {r["comet"][2:9]: (int(r["nearest_difference_in_the_first_comparison"]), int(r["nearest_difference"])) for r in added}, {"1977 C1": (660, 309), "1918 W1": (6372, 77934), "1952 B1": (4326, 52603)})
say("the table of the 35 holds the lower of the two", all(int(r["nearest_body_difference"]) == min(int(more[r["comet"]][k]) for k in ("nearest_difference", "nearest_difference_in_the_first_comparison")) for r in lost if r["comet"] in more), True)
say("likely paths covered now, in 100: copies that set the boxes, fresh copies", [sorted(float(r[k]) for r in added) for k in ("paths_in_100_covered_now", "the_same_with_fresh_copies")], [[99.6, 99.6, 99.8], [99.0, 99.6, 99.7]])
say("accidental pairs expected in the addition, all three together", round(sum(float(r["accidental_pairs_expected_at_most"]) for r in added), 4), 0.0024)
say("turned skies for each: free, in step with Jupiter (thousands)", sorted({(int(r["turned_skies"]) // 1000, int(r["turned_skies_in_step_with_jupiter"]) // 1000) for r in added}), [(200, 182), (200, 183)])
say("made-up comets that came back", [sum(int(r[k]) for r in added) for k in ("made_up_comets_passed", "made_up_comets")], [600, 600])
say("size where the lists begin to thin out, for these three (km)", sorted(float(r["lists_thin_out_km_middle"]) for r in added), [2.0, 3.0, 3.0])

c = next(r for r in lost if "1977" in r["comet"])
q, e, i = (float(c[k]) for k in ("perihelion_au", "eccentricity", "tilt_degrees"))
a = q / (1 - e)
say("Jupiter number of the comet of 1977 (the first choice ends at 3.0 there)", round(5.2044 / a + 2 * math.cos(math.radians(i)) * math.sqrt(a / 5.2044 * (1 - e * e)), 2), 3.01)
rest = [r for r in lost if r["kind"] == "seen once"]
say("of the 19 seen once, at most this many should have been back since 2000", round(sum(float(r["chance_of_a_return_2000_to_2025"]) for r in rest)), 2)
eleven = [float(r["lists_thin_out_below_km"]) for r in lost if r["the_no_counts"] == "yes" and r["comet"] not in more]
say("size where the lists begin to thin out, for the other eleven (km)", [min(eleven), max(eleven)], [0.5, 2.0])

share = [round(100 * float(r["share_of_fitting_orbits_beyond_the_limit"])) for r in second]
say("four comets seen too briefly: fitting orbits beyond the limit, in 100", [len(second), min(share), max(share)], [4, 23, 62])
say("second comparison: bodies under the limit", sum(int(r["bodies_under_the_limit"]) for r in second), 0)
say("second comparison: known answers that found themselves", [sum(float(r["own_difference"]) <= 100 for r in known), len(known)], [3, 3])
print("all right" if not bad else "PROBLEMS: " + "; ".join(bad))
