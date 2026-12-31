"""Counts the numbers of the entry again from the tables in this folder. Plain Python 3, nothing to install:
python3 findings/code/asteroids-listed-as-stars-around-1900/numbers.py"""
import csv
import math
import os
from collections import Counter
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
wrong = []


def rows(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def ask(what, got, said):
    good = got == said
    if not good:
        wrong.append(what)
    print("%-84s %-22s %s" % (what, got, "ok" if good else "THE TEXT SAYS %s" % (said,)))


def middle(values):
    v = sorted(values)
    return (v[len(v) // 2] + v[(len(v) - 1) // 2]) / 2


def apart(r):
    """arcseconds between the measured and the computed place"""
    d1, d2 = float(r["measured_dec_deg"]), float(r["computed_dec_deg"])
    da = (float(r["measured_ra_deg"]) - float(r["computed_ra_deg"]) + 180) % 360 - 180
    return 3600 * math.hypot(da * math.cos(math.radians((d1 + d2) / 2)), d1 - d2)


T = rows("asteroids.csv")
ODD = {"2490012", "2599353", "3151846"}  # plates of Hyderabad, 1900 to 1909, dated half a day off
day = lambda r: datetime.strptime(r["time_ut"], "%Y-%m-%d %H:%M")
date = lambda s: datetime.strptime(s, "%Y-%m-%d")
num = lambda column: [float(r[column]) for r in T]

print("THE 102 DOTS")
ask("dots in the table, different rows of the star list", (len(T), len({r["row_in_star_list"] for r in T})), (102, 102))
ask("different asteroids", len({r["asteroid_number"] for r in T}), 76)
ask("number withheld by the rule, because two orbit lists differ", sum(r["withheld_by_the_rule"] == "yes" for r in T), 8)
ask("distance column agrees with the two places (largest difference below 0.02)", max(abs(apart(r) - float(r["distance_arcsec"])) for r in T) < 0.02, True)
ask("distance from the path, middle, arcseconds", round(middle(num("distance_arcsec")), 1), 0.3)
ask("within 1 arcsecond: second program, first program", tuple(sum(d <= 1 for d in num(c)) for c in ("distance_arcsec", "distance_first_program")), (89, 89))
ask("within 2.5 arcseconds with all three orbit lists", sum(max(float(r[c]) for c in ("distance_arcsec", "distance_with_pisa_orbit", "distance_with_mpc_orbit")) <= 2.5 for r in T), 102)
ask("within 5 hours of the listed date: second program, first program", tuple(sum(abs(h) <= 5 for h in num(c)) for c in ("hours_from_listed_date", "hours_first_program")), (102, 102))
fair = [r for r in T if r["row_in_star_list"] not in ODD]
ask("within 1 arcsecond and 5 hours, first program, without 3 odd dates", (sum(float(r["distance_first_program"]) <= 1 and abs(float(r["hours_first_program"])) <= 5 for r in fair), len(fair)), (86, 99))
o = Counter(r["observatory"] for r in T)
ask("observatories", len(o), 12)
ask("most dots from", o.most_common(1)[0], ("Tacubaya (Mexico)", 20))
ask("first and last year", (min(day(r).year for r in T), max(day(r).year for r in T)), (1892, 1948))
b = [float(r["listed_blue_magnitude"]) - float(r["expected_blue_magnitude"]) for r in T]
ask("brighter than expected, middle, magnitudes", round(-middle(b), 1), 0.4)
u = [r for r in T if float(r["listed_blue_magnitude"]) < float(r["expected_blue_magnitude"]) - 1e-9]
ask("dots on the bright side", len(u), 83)
ask("a second plate of the same place by our tables", sum(int(r["other_plates_of_the_place"]) > 0 for r in T), 79)

print("\nBEFORE THE DISCOVERY")
before = [r for r in T if day(r) < date(r["discovered"])]
old = [r for r in before if day(r) < date(r["first_measurement_in_world_list"])]
ask("dots, asteroids before the discovery", (len(before), len({r["asteroid_name"] for r in before})), (10, 7))
ask("the same, and before every measurement in the world list", (len(old), len({r["asteroid_name"] for r in old})), (6, 5))
ask("their names", sorted({r["asteroid_name"] for r in old}), ["Arachne", "Bella", "Massinga", "Peraga", "Venetia"])
for r in old:
    three = [float(r[c]) for c in ("distance_arcsec", "distance_with_pisa_orbit", "distance_with_mpc_orbit")]
    gap = date(r["discovered"]) - day(r)
    print("   %-9s %s UT  %-12s distance %s  years before the discovery %.1f (days %.0f)  listed %s expected %s" % (
        r["asteroid_name"], r["time_ut"], r["observatory"], " ".join("%.2f" % x for x in three), gap.days / 365.25, gap.total_seconds() / 86400, r["listed_blue_magnitude"], r["expected_blue_magnitude"]))

print("\nMORE DOTS, NOT COUNTED")
M = rows("more-dots.csv")
five = [r for r in M if r["why_not_among_the_102"].startswith("first program")]
ask("second program only, and rows that the rule doesn't count", (len(five), len(M) - len(five)), (5, 4))
ask("of the five before the discovery", [r["asteroid_name"] for r in five if day(r) < date(r["discovered"])], ["Gersuind"])
ask("second program within 2.5 arcseconds, brightness within 1.5", sum(apart(r) <= 2.5 and abs(float(r["listed_blue_magnitude"]) - float(r["expected_blue_magnitude"])) <= 1.5 for r in M), 9)
ask("none of the nine is among the 102", not {r["row_in_star_list"] for r in M} & {r["row_in_star_list"] for r in T}, True)

print("\nTESTS")
N = rows("nameless-check.csv")
find = [r for r in N if r["what"] == "find"]
other = [r for r in N if r["what"] != "find"]
right = {r["row_in_star_list"]: r["asteroid_number"] for r in T}
ask("nameless check: rows, dots given the same asteroid, other dots given none", (len(N), sum(right[r["row_in_star_list"]] == r["asteroid_answered"] for r in find), sum(r["asteroid_answered"] == "" for r in other)), (204, 102, 102))
ask("of these called unsure", sum(r["sure"] != "yes" for r in find), 1)
F = rows("false-hits.csv")
WAYS = (("first program, along the zodiac", (24, 1)), ("second program, along the zodiac", (24, 2)), ("second program, under 1 degree", (28, 1)))
for way, said in WAYS:
    h = [r for r in F if r["way"] == way]
    most = max(Counter(r["set"] for r in h).values()) if h else 0
    ask("false hits in 1,000 sets, most in one set: " + way, (len(h), most), said)

print("\nall numbers agree with the text" if not wrong else "\nDIFFERENT: %s" % wrong)
raise SystemExit(bool(wrong))
