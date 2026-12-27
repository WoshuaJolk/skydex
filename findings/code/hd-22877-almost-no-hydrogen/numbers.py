"""Recalculates the numbers of the entry from the three tables beside it. Python 3, nothing to install, under a second.

It checks the counting and the comparison. It does not judge the spectra again. Our study's numbers stand in brackets."""
import csv
import math
import pathlib

HERE = pathlib.Path(__file__).parent


def table(name):
    return list(csv.DictReader(open(HERE / name, encoding="utf-8")))


lines, stars, judged = table("hd22877_lines.csv"), table("stars.csv"), table("judged.csv")

print("1. HD 22877 with the telescope LAMOST: missing light at each line, in tenths of a nanometer")
for nm in ("656", "486", "505.22", "538.03", "711", "833.51"):
    here = [r for r in lines if r["line_nm"] == nm]
    ours = [float(r["missing_light_tenths_of_nm"]) for r in here if r["star"] == "HD 22877"]
    low, high = (next(float(r["missing_light_tenths_of_nm"]) for r in here if r["night_or_which"] == w) for w in ("lowest", "highest"))
    if here[0]["maker"] == "hydrogen":
        word = "below all 12 on every night" if max(ours) < low else "NOT below all 12"
    else:
        word = f"above all 12 on every night, {min(ours) / high:.1f} to {max(ours) / high:.1f} times the highest" if min(ours) > high else "NOT above all 12"
    print(f"   {here[0]['maker']:12s} {nm:>6s} nm: HD 22877 {min(ours):5.2f} to {max(ours):5.2f}, ordinary stars {low:5.2f} to {high:4.2f}: {word}")

print("2. The stars that passed the rule")
words = {}
for s in stars:
    words.setdefault(s["word"], []).append(s["name"])
for word, names in words.items():
    print(f"   {len(names)} x {word}: {', '.join(names)}")

hd = stars[0]
parsec = 1000 / float(hd["parallax_mas"])
bright = 10 ** (0.4 * (4.67 - (float(hd["G"]) - 5 * math.log10(parsec / 10))))
print(f"3. HD 22877: {parsec * 3.2616:,.0f} light-years [about 12,000], {bright:,.0f} times as bright as the Sun, dust in between not counted [at least 3,000], "
      f"K minus W3 {float(hd['K']) - float(hd['W3']):.2f} [2.18]")

groups = {}
for r in judged:
    n = groups.setdefault(r["group"], [0, 0])
    n[0] += 1
    n[1] += r["spectrum"].startswith("soot")
print(f"4. {len(judged)} stars judged, {sum(n[1] for n in groups.values())} passed")
for name, n in sorted(groups.items(), key=lambda g: -g[1][0]):
    print(f"   {n[1]:2d} of {n[0]:2d}  {name}")

# Expected number of wrong ones for each other kind of star, as printed in counts.txt of the study
strict = {"carbon stars": 0.02, "cool red stars": 0.02, "pulsating stars": 0.27, "double or spotted stars": 0.68,
          "too faint for a giant": 0.26, "past the giant stage": 0.07, "yellow supergiants": 0.03}
total = sum(strict.values())
print(f"5. Strictest count: {total:.2f} of the 8 open finds expected to be wrong, {100 * total / 8:.0f} in 100 [17 in 100; at most 4 of 8]")
