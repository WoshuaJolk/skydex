"""Works out the numbers of the entry again from the tables beside this file. Plain Python 3, no packages, no internet:
python3 recount.py"""
import csv, os
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))


def table(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


stars, tests = table("stars.csv"), table("tests.csv")
counts = {r["step"]: int(r["suspects"]) for r in table("counts.csv")}

print("The suspects in the south:")
for k, v in counts.items():
    print(f"  {v:4}  {k}")
falls = [s for s in stars if s["falls_suddenly"] == "yes"]
print("Of those that fall suddenly:")
for g, n in (("known soot star", "of these known soot stars"), ("suspected by others", "of these suspected by others before"), ("everybody else", "everybody else")):
    a = [s for s in falls if s["group"] == g]
    print(f"  {g:20} {len(a):2} of {counts[n]:3}, the dust glows on in {sum(s['dust'] == 'glow stays' for s in a)}")
assert len(falls) == counts["fall suddenly"] == 31
assert counts["of these known soot stars"] + counts["of these suspected by others before"] + counts["everybody else"] == counts["suspects in the south, outside the Magellanic Clouds"]

nine = [s for s in falls if s["group"] != "known soot star" and s["our_word"] == "soot star or young star"]
assert len(nine) == 9 and all(s["dust"] == "glow stays" and abs(float(s["dust_slope"])) <= 0.20 for s in nine)
print("The nine, with the share of their light that is left at the deepest point:")
for s in sorted(nine, key=lambda s: (s["group"] != "suspected by others", float(s["bright_level_g"]))):
    print(f"  {s['star']:14} bright level {float(s['bright_level_g']):4.1f}, falls by {float(s['falls_by']):.1f}: 1 in {10 ** (0.4 * float(s['falls_by'])):5.0f}   {s['suspected_before_by'] or 'no suspicion known to us'}")

print("Tests on stars of known kind:")
for t in tests:
    print(f"  {t['passed']:>2} of {t['of']:>3} ({100 * int(t['passed']) / int(t['of']):.0f} in 100)  {t['test']}: {t['asked']} {t['outcome']}")

print("Could wrong ones alone explain the finds among everybody else?")
south = counts["everybody else"]
found_all = [s for s in falls if s["group"] == "everybody else"]
lookalike = [s for s in found_all if s["other_name"] in ("V5875 Sgr", "V5779 Sgr", "V592 Cen", "PX Mus")]
for row, found in ((1, len(found_all)), (2, len(found_all) - len(lookalike))):
    wrong, of = int(tests[row]["passed"]), int(tests[row]["of"])
    n, p = wrong + found, south / (south + of)
    chance = sum(comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(found, n + 1))
    print(f"  {wrong} of {of} in the test, so {wrong / of * south:.1f} expected among {south}; found {found}; chance of that many or more {chance:.2f}")
