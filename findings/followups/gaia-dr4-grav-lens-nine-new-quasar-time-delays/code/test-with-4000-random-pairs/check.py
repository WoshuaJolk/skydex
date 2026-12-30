"""Counts the numbers of the follow-up again from the tables here. Plain Python, no network, a few seconds."""
import csv
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))


def rows(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


lens = {}
for r in rows("curves.csv"):
    lens.setdefault(r["gaia_lens"], r)
pairs, invented, nine, known = rows("pairs.csv"), rows("invented.csv"), rows("nine.csv"), rows("known.csv")
for p in pairs:
    assert p["first_lens"] != p["second_lens"]

print("RANDOM PAIRS")
sure = lambda p: all(lens[p[k]]["class"] != "unclassified pair" for k in ("first_lens", "second_lens"))
classified = [p for p in pairs if sure(p)]
free = sum(r["free_to_choose"] == "1" and r["class"] != "unclassified pair" for r in lens.values())
free_all = sum(r["free_to_choose"] == "1" for r in lens.values())
a = sum(float(r["gain_same_lens_dates"]) >= 5 for r in invented)
b = sum(float(r["gain_two_lens_dates"]) >= 5 for r in invented)
a5 = sum(int(r["rules_passed_same_lens_dates"]) >= 5 for r in invented)
b5 = sum(int(r["rules_passed_two_lens_dates"]) >= 5 for r in invented)
n = lambda P, ok: sum(ok(p) for p in P)
all6 = lambda p: p["rules_passed"] == "6"
ten = lambda p: all6(p) or (p["rules_passed"] == "5" and int(p["as_good_of_1000"]) <= 10)
five = lambda p: int(p["rules_passed"]) >= 5
seven = lambda p: five(p) and int(p["as_good_of_1000"]) <= 7   # wide enough for the page's nine on our curves
print(len(lens), "lens systems,", len(pairs), "pairs,", len(classified), "of them of classified lenses")
print("free to choose:", free, "classified doubles,", free_all, "with the unclassified pairs")
print("dates: %d against %d of %d invented pairs with a gain of 5 or more, factor %.2f (rules 1 to 5: %d against %d)"
      % (a, b, len(invented), a / b, a5, b5))
expect = lambda k, m, systems, factor: systems * k / m * factor / 2
for text, P, ok, systems, factor in (
        ("all six rules", classified, all6, free, a / b),
        ("with the unclassified pairs", pairs, all6, free_all, a / b),
        ("factor 2 instead", classified, all6, free, 2),
        ("10 instead of 5 of 1,000", classified, ten, free, a / b),
        ("limits widened for all nine", classified, seven, free, a / b),
        ("without the 1,000-trial rule", classified, five, free, a / b)):
    k = n(P, ok)
    print("  %-30s %2d of %d pass, at most %.2f false ones among the nine" % (text, k, len(P), expect(k, len(P), systems, factor)))
print("  fresh pairs, seed 1             4 of 2974 (rules.py new 1 4000), at most %.2f" % expect(4, 2974, free, a / b))
print("  both draws together            12 of 5910, at most %.2f" % expect(12, 5910, free, a / b))

rnd = random.Random(1)
names = sorted({p["first_lens"] for p in classified} | {p["second_lens"] for p in classified})
out = []
for _ in range(1000):
    w = dict.fromkeys(names, 0)
    for x in rnd.choices(names, k=len(names)):
        w[x] += 1
    total = good = 0
    for p in classified:
        q = w[p["first_lens"]] * w[p["second_lens"]]
        total += q
        good += q * (p["rules_passed"] == "6")
    out.append(expect(good, total, free, a / b * math.exp(rnd.gauss(0, math.sqrt(1 / a + 1 / b)))))
out.sort()
print("  range (95 in 100, whole lenses drawn anew): %.2f to %.2f" % (out[25], out[974]))
P = [abs(int(p["shift_days"])) for p in classified if all6(p)]
print("  shifts of the false ones:", sorted(P), "| middle", sorted(P)[len(P) // 2 - 1:len(P) // 2 + 1])

print("\nDELAYS KNOWN BEFORE")
ok = [r for r in known if r["rules_passed"] == "6"]
off = [r for r in ok if abs(float(r["our_days"]) - float(r["printed_days"])) > 25]
print(len(known), "printed up to 450 days,", len(ok), "pass,", len(ok) - len(off), "within 25 days, not:",
      [(r["name"], r["printed_days"], r["our_days"]) for r in off], "| at nine delays: %.1f" % (9 * len(off) / len(ok)))

print("\nTHE NINE")
for r in nine:
    print("%-16s page %6.1f +- %4.1f | rebuilt %4s | second model %4s +- %4s %-3s | over no delay, all fitted: %s to %s"
          % (r["name"], float(r["page_days"]), float(r["page_error"]), r["rebuilt_days"], r["second_model_days"],
             r["second_model_error"], r["second_model_passes"],
             min(r["fitted_over_no_delay_line"], r["fitted_over_no_delay_curve"], key=float),
             max(r["fitted_over_no_delay_line"], r["fitted_over_no_delay_curve"], key=float)))
print("second model within", max(abs(float(r["page_days"]) - float(r["second_model_days"])) for r in nine),
      "days at most, passes its own limits for", sum(r["second_model_passes"] == "yes" for r in nine))
print("under the page's 5.3 once everything is fitted:",
      [r["name"] for r in nine if float(r["fitted_over_no_delay_line"]) < 5.3])
