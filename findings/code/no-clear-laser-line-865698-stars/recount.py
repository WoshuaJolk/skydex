#!/usr/bin/env python3
"""Recounts the numbers of the entry from the small tables in this folder.

Needs Python 3 and nothing else. Ends with an error if a number doesn't fit.
It doesn't search the spectra again. README.md says what is taken as given.
"""
import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SEARCHED, NO_SPEED = 865698, 10072
SMEARED = 0.07        # stars whose speeds scatter by more than 10 km/s, 7.3 of 100 in a sample of 2,055
BLUR = 11.1           # width (sigma) of Gaia's own blur, in km/s
PLACES = 200e6        # separate places looked at


def read(name):
    with open(os.path.join(HERE, name), newline="") as handle:
        return list(csv.DictReader(handle))


def check(what, value, expected, slack=0):
    if abs(value - expected) > slack:
        raise SystemExit(f"DOES NOT FIT: {what}: {value}, the entry says {expected}")


def most_allowed(seen):
    """Largest true mean that still gives `seen` or fewer in 5 of 100 cases (Poisson)."""
    low, high = 0.0, 50.0
    for _ in range(100):
        mean = (low + high) / 2
        chance = sum(math.exp(-mean) * mean**k / math.factorial(k) for k in range(seen + 1))
        low, high = (mean, high) if chance > 0.05 else (low, mean)
    return low


# 1. The check in single passes: how many planted lines of 12 errors and more pass the rule
passes = read("check_in_passes.csv")
strong = [r for r in passes if int(r["height_in_errors"]) >= 12]
kept = sum(int(r["passed_the_rule"]) for r in strong) / sum(int(r["planted"]) for r in strong)
print(f"Check in single passes: {100 * kept:.1f} of 100 planted lines pass, {100 - 100 * kept:.0f} are lost")
check("lost in the check of single passes", round(100 - 100 * kept), 8)
nothing = [r for r in passes if r["height_in_errors"] == "0"][0]
print(f"With nothing planted {nothing['passed_the_rule']} of {nothing['planted']} places pass the same rule")
check("nothing planted, passed", int(nothing["passed_the_rule"]), 61)
check("nothing planted, tried", int(nothing["planted"]), 672)

# 2. The limit by height of the line
stars = SEARCHED - NO_SPEED
check("stars with a speed", stars, 855626)
one = most_allowed(1)
print(f"\n{stars:,} stars count. The open line counts as real: with one seen, at most {one:.2f} are allowed (95%)")
print("Height, % of the star | planted | found | of 100 | at most one star in")
total = 0
for row, (share, quoted) in zip(read("planted.csv"), ((17, 26000), (39, 60000), (59, 92000), (83, 129000), (95, 147000))):
    planted, found = int(row["planted"]), int(row["found"])
    total += planted
    part = found / planted
    reach = stars * part * round(kept, 2) * (1 - SMEARED)
    name = f"{row['height_percent_from']} to {row['height_percent_to']}" if row["height_percent_to"] else f"{row['height_percent_from']} and more"
    print(f"{name:>21} | {planted:7,} | {found:7,} | {100 * part:6.1f} | {reach / one:19,.0f}")
    check(f"share found, {name}", round(100 * part), share)
    check(f"limit in the table, {name}", int(row["one_star_in_as_quoted"]), quoted)
    if quoted > 1.005 * reach / one:
        raise SystemExit(f"DOES NOT FIT: the limit for {name} is stronger than the count allows")
    if quoted < 0.97 * reach / one:
        raise SystemExit(f"DOES NOT FIT: the limit for {name} is far weaker than the count allows")
check("planted lines outside calcium", total, 689937)

# 3. From all peaks to the lines looked at one by one
rows = read("peaks.csv")
for side in ("bright", "dark"):
    left = int(rows[0][side]) - sum(int(r[side]) for r in rows[1:4])
    check(f"{side} lines left", left, int(rows[4][side]))
print(f"\nPeaks: {rows[0]['bright']} bright and {rows[0]['dark']} dark, left {rows[4]['bright']} and {rows[4]['dark']}")

# 4. The 56 lines
lines = read("leftover-lines.csv")
check("lines", len(lines), 56)
check("their stars", len({r["gaia_dr4_source_id"] for r in lines}), 55)
kinds = {"gap between dark bands of a carbon star": [], "glowing gas": [], "edge of the colors": [],
         "shoulder of a dark line": [], "bump in a very cool star": [], "open": []}
for r in lines:
    why = r["reason"]
    if why.startswith("OPEN"):
        kinds["open"].append(r)
    elif why.startswith("gap between"):
        kinds["gap between dark bands of a carbon star"].append(r)
    elif why.startswith("rests on"):
        kinds["edge of the colors"].append(r)
    elif why.startswith("shoulder"):
        kinds["shoulder of a dark line"].append(r)
    elif "very cool star" in why:
        kinds["bump in a very cool star"].append(r)
    elif why.split()[0] in ("hydrogen", "calcium", "iron", "nitrogen"):
        kinds["glowing gas"].append(r)
    else:
        raise SystemExit("DOES NOT FIT: a reason that no group holds: " + why)
for (name, group), expected in zip(kinds.items(), (33, 10, 6, 4, 2, 1)):
    print(f"  {len(group):2d} {name}")
    check(name, len(group), expected)
check("stars with glowing gas", len({r["gaia_dr4_source_id"] for r in kinds["glowing gas"]}), 9)
gaps = kinds["gap between dark bands of a carbon star"]
check("all gaps lie in stars that ESA lists as carbon stars", sum(r["esa_class"] == "AGBC" for r in gaps), 33)
same = [r for r in gaps if "same color stands out" in r["reason"]]
check("gaps at 847.75 nm", sum(abs(float(r["color_nm_star"]) - 847.75) < 0.03 for r in same), 24)
check("gaps at 860.18 nm", sum(abs(float(r["color_nm_star"]) - 860.18) < 0.03 for r in same), 6)

# 5. The open line
line = kinds["open"][0]
check("star of the open line", int(line["gaia_dr4_source_id"]), 5339223039990901888)
check("its color", float(line["color_nm_star"]), 868.28, 0.006)
score = float(line["passes_score_above_expected"])
check("its height in noise", score, 5.8)
chance = PLACES * 0.5 * math.erfc(score / math.sqrt(2))
print(f"\nOpen line: {score} times the noise. In {PLACES / 1e6:.0f} million places noise alone gives {chance:.1f} as high")
check("expected from noise, about one", chance, 1, 0.5)
lower = [PLACES * 0.5 * math.erfc(s / math.sqrt(2)) for s in (5.3, 5.2)]
print(f"At the 5.3 and 5.2 of the other two programs: {lower[0]:.0f} and {lower[1]:.0f}")
check("10 to 20 at 5.2 to 5.3", 10 <= lower[0] <= lower[1] <= 20, True)
average, beside = (float(line["score"]), float(line["height"])), float(line["passes_score"])
check("in ESA's average, times the noise", average[0], 8.9, 0.051)
check("in ESA's average, height", average[1], 0.30, 0.005)
check("in the passes, height", float(line["passes_height_above_expected"]), 0.22, 0.0051)
halves = [float(x) for x in line["passes_halves"].split()]
scopes = [float(x) for x in line["passes_telescopes"].split()]
print(f"Against the light beside it: {beside}, halves {halves}, telescopes {scopes}. The rule asks for over 4 and over 3")
check("against the light beside it", beside, 4.3)
check("this way it meets the rule", min(halves) > 4 and min(scopes) > 3, False)

# 6. What uncertain speeds do to a line, by temperature of the star
print("\nTemperature | stars | middle scatter, km/s | height left if all scatter is error")
motion = read("motion.csv")
for row, expected in zip(motion, (98, 89, 32)):
    left = 100 / math.sqrt(1 + (float(row["middle_scatter_km_s"]) / BLUR) ** 2)
    print(f"{row['temperature_k_from'] or '0':>5} to {row['temperature_k_to'] or 'up':<5} | {row['stars']:>5} | {row['middle_scatter_km_s']:>5} | {left:.0f} of 100")
    check("height left", round(left), expected)
check("stars in this sample", sum(int(r["stars"]) for r in motion), 1471)

# 7. Beside the earlier limit from single passes (Cameron Buccellato, 12 December 2026)
print("\nEarlier limit, shares 4.4e-5 and 2.4e-5: one star in", f"{1 / 4.4e-5:,.0f} and {1 / 2.4e-5:,.0f}")
check("ours at 20 to 30 percent against the first", 129000 * 4.4e-5, 5.7, 0.05)
check("ours at 30 percent and more against the second", 147000 * 2.4e-5, 3.5, 0.05)
print("\nAll numbers fit.")
