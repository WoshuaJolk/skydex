"""Counts how many steady stars are as far off as HD 22877 in each comparison of two satellites. Python 3, nothing to install.

steps.csv: one row per star and pair. A: 1983 against 2010 (IRAS, WISE). B: 1996 against 2006 (MSX, AKARI). C: 2006 against 2010 (AKARI, WISE), a hint only.
step_log10 is measured from the middle of the steady stars, so 0 means "the same". The sums for the shape of the light are on our page, not here."""
import csv
import pathlib

rows = list(csv.DictReader(open(pathlib.Path(__file__).parent / "steps.csv", encoding="utf-8")))
for pair, years in (("B", "1996 against 2006"), ("A", "1983 against 2010"), ("C", "2006 against 2010")):
    here = [r for r in rows if r["pair"] == pair]
    star = [r for r in here if "22877" in r["star"]][0]
    size = abs(float(star["step_log10"]))
    steady = [float(r["step_log10"]) for r in here if r["group"] == "steady"]
    far = [s for s in steady if abs(s) >= size]
    print(f"{years}: HD 22877 at {float(star['times_the_light']):.2f} times; {len(far)} of {len(steady)} steady stars as far off, {sum(s * float(star['step_log10']) > 0 for s in far)} of them the same way")
    soot = [float(r["times_the_light"]) for r in here if r["group"] not in ("steady", star["group"])]
    print(f"   known soot stars: {sum(t >= 1.3 for t in soot)} of {len(soot)} at least 1.3 times, {sum(t <= 1 / 1.3 for t in soot)} at most 1 / 1.3")
