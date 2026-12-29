"""Recalculates the numbers of the entry from light.csv, forecast.csv and colors.csv. Python 3, nothing to install, about a second."""
import csv
import math
import pathlib

HERE = pathlib.Path(__file__).parent
ROWS = list(csv.DictReader(open(HERE / "light.csv", encoding="utf-8")))
# Step from WISE's to Spitzer's bands by the color 3.4 minus 4.6, from 1,570 steady stars elsewhere (the study's colorstep.json)
COLOR, STEP = [0.0, 0.25, 0.6, 1.0, 1.8], {"3.6": [-0.08, -0.18, -0.34, -0.50, -0.42], "4.5": [-0.08, -0.05, -0.05, -0.07, 0.15]}


def curve(telescope, band, start=2012.0, end=2025.0):
    return [(float(r["year"]), float(r["magnitude"])) for r in ROWS
            if r["telescope"] == telescope and r["band_um"] == band and start < float(r["year"]) < end]


def between(points, x):
    """Straight line between neighboring points; None outside."""
    for (a, b), (c, d) in zip(points, points[1:]):
        if a <= x <= c:
            return b + (d - b) * (x - a) / (c - a)
    return None


def middle(v):
    v = sorted(v)
    return (v[(len(v) - 1) // 2] + v[len(v) // 2]) / 2


def scatter(v):
    m = sum(v) / len(v)
    return math.sqrt(sum((x - m) ** 2 for x in v) / len(v))


def share(low, high, spread):
    """Share of a normal scatter that lies between two limits."""
    return (math.erf(high / spread / math.sqrt(2)) - math.erf(low / spread / math.sqrt(2))) / 2


wise = {b: curve("WISE", b) for b in ("3.4", "4.6")}
print("1. Flare of 2020 against the quiet years 2018 and 2019")
for band, raw in (("3.4", 5.831), ("4.6", 4.456)):
    quiet = middle([m for t, m in wise[band] if 2018 < t < 2019.4])
    peak = min(m for t, m in wise[band])
    print(f"   {band} micrometers: {quiet:.2f} -> {peak:.2f}, {10 ** (0.4 * (quiet - peak)):.0f} times brighter "
          f"({10 ** (0.4 * (quiet - raw)):.0f} without the correction for the burnt-out camera)")

print("2. Which gap lays the fading of 2014 and 2015 best on the one after 2020? (three visits, two bands, a fixed step allowed)")
found = []
for i in range(800, 900):
    gap, off = i / 100, []
    for band in wise:
        off += [m - between(wise[band], t + gap) for t, m in wise[band] if t < 2015.5]
    found.append((scatter(off), gap))
best = min(found)
near = [g for s, g in found if s < 0.04]
print(f"   best {best[1]:.2f} years, scatter {best[0]:.3f} mag; below 0.04 mag from {min(near):.2f} to {max(near):.2f} (study: 8.53, range 8.42 to 8.67)")

print("3. Each Spitzer value alone, two rounds back")


def as_spitzer(t, band):
    a, b = between(wise["3.4"], t), between(wise["4.6"], t)
    color = min(max(a - b, COLOR[0]), COLOR[-1])
    return (a if band == "3.6" else b) + between(list(zip(COLOR, STEP[band])), color)


for r in ROWS:
    if r["telescope"] == "Spitzer" and float(r["year"]) < 2006:
        t = min((2020.3 + k / 500 for k in range(1950)), key=lambda x: abs(as_spitzer(x, r["band_um"]) - float(r["magnitude"])))
        print(f"   {r['year']}, {r['band_um']} micrometers, {float(r['magnitude']):.2f}: gap {(t - float(r['year'])) / 2:.2f} years")

print("4. When should the next flare begin? The last one began between the visits of 2019.25 and 2019.70")
start, end = 2019.2513 + 8.4, 2019.7008 + 8.7
print(f"   moved by 8.4 to 8.7 years: {start:.2f} to {end:.2f}, late August 2027 to late May 2028")

print("5. Chances")
print(f"   a star that flares at random passes both old tests in {35 * 18 / 100:.0f} to {35 * 43 / 100:.0f} of 100 cases (35, and 18 to 43, from the plan)")
print(f"   roughly regular flares, gaps differing by a year: the gap before 2011 fits in {100 * share(8.2 - 8.53, 9.0 - 8.53, 1):.0f} of 100 cases")
half = (end - start) / 2
print(f"   the same star begins its next flare in the window in {100 * share(-half, half, 1):.0f} of 100 cases")
wait = 2027.65 - 2024.25
print(f"   a star that flares at random every 8.53 years on average: {100 * math.exp(-wait / 8.53) * (1 - math.exp(-2 * half / 8.53)):.0f} of 100")

print("6. The forecast (brightest and faintest allowed)")
for r in csv.DictReader(open(HERE / "forecast.csv", encoding="utf-8")):
    print(f"   {r['date']}: 3.4 micrometers {r['brightest_3.4']} to {r['faintest_3.4']}, 4.6 micrometers {r['brightest_4.6']} to {r['faintest_4.6']}")
print(f"   Refuted if on 1 November 2028 the star is fainter than {10.7 - 0.5:.1f} at 3.4 and {9.7 - 0.5:.1f} at 4.6 micrometers (within half a magnitude of quiet)")

print("7. The color at 1.3 micrometers: how many stars are bluer than a giant behind the same dust (0.30 magnitudes or more)?")
colors = list(csv.DictReader(open(HERE / "colors.csv", encoding="utf-8")))
for group in dict.fromkeys(r["group"] for r in colors):
    d = sorted(float(r["distance_from_giants"]) for r in colors if r["group"] == group)
    print(f"   {group}: {sum(x <= -0.30 for x in d)} of {len(d)}, from {d[0]:+.2f} to {d[-1]:+.2f}, middle {middle(d):+.2f}")
own = float(colors[0]["distance_from_giants"])
print(f"   this star is {10 ** (-0.4 * own):.1f} times as bright at 1.3 micrometers as a giant would be")
