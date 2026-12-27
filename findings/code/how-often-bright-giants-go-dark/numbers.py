"""Recalculates the rates of the entry. Python 3, nothing to install, a few seconds.

Counted from stars.csv: the stars that went dark. Taken from our page (count.txt there): the number of giants watched and the shares of planted dimmings that came back. The ranges use the page's own method with random draws, so the last digits differ a little."""
import csv
import pathlib
import random

HERE = pathlib.Path(__file__).parent
YEARS = 8.25            # years in which a dimming could begin and still be seen for long enough
JUDGES = (19, 20)       # planted dimmings that the judges kept
BEFORE = (13, 17)       # published giants that an older survey had seen bright
DRAWS = 100_000


def rate(stars, giants, back, planted, before=BEFORE, years=YEARS):
    shares = [(back, planted), JUDGES, before]
    middle = stars / (giants * years)
    for kept, tried in shares:
        middle /= kept / tried
    rng = random.Random(5)
    draws = []
    for _ in range(DRAWS):
        r = rng.gammavariate(stars + 0.5, 1) / (giants * years)
        for kept, tried in shares:
            r /= rng.betavariate(kept + 0.5, tried - kept + 0.5)
        draws.append(r)
    draws.sort()
    return 1 / middle, 1 / draws[int(0.975 * DRAWS)], 1 / draws[int(0.025 * DRAWS)]


rows = list(csv.DictReader(open(HERE / "stars.csv", encoding="utf-8")))
near = [r for r in rows if r["in_the_rate"] == "yes"]
print(len(rows), "stars left by the program;", len(near), "count for the rate near the center")
print("in the main table of Lucas and others 2024:", sum(bool(r["lucas_2024_no"]) for r in near), "| only in their Table C1:", sum(not r["lucas_2024_no"] and bool(r["lucas_2024_table_c1"]) for r in near))
print("seen bright before by 2MASS:", sum(r["bright_before_by"] == "2MASS" for r in near), "| by UKIDSS:", sum(r["bright_before_by"] == "UKIDSS" for r in near))


def show(what, *numbers):
    m, low, high = rate(*numbers)
    print(f"{what:55s} {numbers[0]} stars: 1 in {m:6.0f} per year, 95% 1 in {low:5.0f} to 1 in {high:6.0f}, ends differ by {high / low:.1f}")


print()
show("near the center, as planned", len(near), 5671, 120, 233)
show("share found from invented shapes", len(near), 5671, 48, 82)
show("only stars that 2MASS had seen bright", 4, 5671, 120, 233, (9, 17))   # 9 of the 17 published giants stand in 2MASS
show("300 days or longer", 4, 5671, 111, 203)
show("without the star that may be young", len(near) - 1, 5671, 120, 233)
show("elsewhere within 8 degrees", 1, 2822, 127, 225)
print()
found = 120 / 233 * JUDGES[0] / JUDGES[1] * BEFORE[0] / BEFORE[1]
print(f"share of dimmings that survive all steps: {120 / 233:.2f} x {JUDGES[0] / JUDGES[1]:.2f} x {BEFORE[0] / BEFORE[1]:.2f} = {found:.2f}")
print(f"the other count: 5.12e-5 to 1.00e-4 per star and year = 1 in {1 / 1.00e-4:.0f} to 1 in {1 / 5.12e-5:.0f}")
