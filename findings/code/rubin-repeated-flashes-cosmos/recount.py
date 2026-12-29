"""Works out the numbers of the entry again from the tables beside this file. Plain Python 3, no packages, no internet:
python3 recount.py"""
import csv, math, os

HERE = os.path.dirname(os.path.abspath(__file__))


def table(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


steps, shares, tests = table("steps.csv"), table("shares.csv"), table("tests.csv")
print("Places left after each step (without / with a visible star or galaxy)")
for s in steps:
    print(f"  {s['places_without_star_or_galaxy']:>5} / {s['places_with_star_or_galaxy']:9}  {s['step']}")

print("Tests")
for t in tests:
    print(f"  {t['test']}: asked {t['asked']}, outcome {t['outcome']}, met: {t['met']}")

names = {"found_SN10_every_filter": "10 times the noise", "found_mag_22.4": "magnitude 22.4", "found_mag_23.0": "magnitude 23.0", "found_mag_23.4": "magnitude 23.4"}
print("How seldom may the flashes come, if 90 and 50 in 100 flashers are to pass the first rule? (straight line between the tested values)")
hours = [float(r["one_flash_every_hours"]) for r in shares]
for c, n in names.items():
    y = [float(r[c]) for r in shares]
    out = []
    for mark in (0.9, 0.5):
        # from the rarest flashes toward the frequent ones: the first crossing
        k = next((i for i in range(len(y) - 1, 0, -1) if y[i] < mark <= y[i - 1]), None)
        out.append("never" if k is None else f"one in {hours[k] - (mark - y[k]) / (y[k - 1] - y[k]) * (hours[k] - hours[k - 1]):.1f} hours")
    print(f"  {n:18}: 90 in 100 at {out[0]}, 50 in 100 at {out[1]}")

# The field: a circle of 1.75 degrees without the practice circle of 0.25 degrees
area = math.pi * (1.75 ** 2 - 0.25 ** 2)
print(f"Field: {area:.1f} square degrees")

# Chance: none came out in 4,000 skies of the practice field. Largest mean number that still gives none in 5 of 100 cases, for the whole field:
practice = math.pi * 0.25 ** 2
print(f"Chance repeaters to expect in the whole field: fewer than {-math.log(0.05) / 4000 * area / practice:.2f} (95 in 100)")

# The weaker limit, thought of only after the count: the struck light is counted as if it had been a flasher.
# Largest true number that still gives 1 or fewer in 5 of 100 cases:
lo, hi = 0.0, 20.0
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if math.exp(-mid) * (1 + mid) > 0.05 else (lo, mid)
found = float(next(r for r in shares if float(r["one_flash_every_hours"]) == 1.0)["found_SN10_every_filter"])
for free in (0.80, 0.85, 0.89):
    print(f"Weaker limit, one flash an hour at 10 times the noise, {100 * free:.0f} in 100 places free of stars and galaxies: "
          f"fewer than {lo / (area * free * found):.2f} per square degree (95 in 100)")

# A sender that looks like magnitude 23.0, averaged over a picture of 30 seconds, in red light
flux = 3631e-26 * 10 ** (-0.4 * 23.0)            # watts per square meter and hertz
wave, width = 622e-9, 140e-9                      # middle and width of Rubin's red filter, meters
power_here = flux * 299792458 * width / wave ** 2 * 30 / 10  # watts per square meter during a flash of 10 seconds
way = 1000 * 9.4607e15                            # 1,000 light-years in meters
mirror = math.pi * 50 ** 2                        # 100 meters across
print(f"Magnitude 23.0 is a sender of {power_here * (wave * way) ** 2 / mirror / 1000:.0f} kilowatts for 10 seconds through a mirror of 100 meters at 1,000 light-years")
