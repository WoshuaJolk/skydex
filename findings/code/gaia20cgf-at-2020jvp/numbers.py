"""Recalculates the light-curve and distance numbers of the entry from light.csv, and one step to the pictures of 2024. Python 3, nothing to install."""
import csv
import math
import pathlib

HERE = pathlib.Path(__file__).parent
rows = [r for r in csv.DictReader(open(HERE / "light.csv", encoding="utf-8")) if r["object"] == "Gaia20cgf"]
seen = [(float(r["days_since_first_seen"]), float(r["G_mag"])) for r in rows if r["G_mag"]]
before = [r["utc"][:10] for r in rows if not r["G_mag"] and float(r["days_since_first_seen"]) < 0]

print(f"1. Visits of Gaia before the light, nothing seen: {len(before)}, from {before[0]} to {before[-1]}")
print(f"2. Level part: {seen[2][0]:.0f} days, brightest to last night {seen[2][1] - min(m for _, m in seen):.2f} magnitudes")
print(f"3. Day {seen[3][0]:.0f}: {seen[3][1] - seen[0][1]:.1f} magnitudes fainter than on the first night, "
      f"{10 ** (0.4 * (seen[3][1] - seen[0][1])):.1f} times")


def slope(points):
    n = len(points)
    mx, my = sum(x for x, _ in points) / n, sum(y for _, y in points) / n
    return 100 * sum((x - mx) * (y - my) for x, y in points) / sum((x - mx) ** 2 for x, _ in points)


late = [p for p in seen if p[0] > 100]
cobalt = 100 * 2.5 / math.log(10) / 111.3  # mean life of cobalt-56 in days
print(f"4. Fade from day {late[0][0]:.0f} to {late[-1][0]:.0f}: {slope(late):.2f} magnitudes per 100 days, "
      f"{slope(late[:-1]):.2f} without the last night; radioactive cobalt gives {cobalt:.2f}")
print(f"5. A rise of 4.8 magnitudes (from the page) is {10 ** (0.4 * 4.8):.0f} times")


def degrees(h, m, s, d, dm, ds):
    return 15 * (h + m / 60 + s / 3600), -(d + dm / 60 + ds / 3600)


light = degrees(12, 21, 49.75, 59, 42, 48.9)
galaxy = degrees(12, 21, 34.197, 59, 42, 15.35)  # from its name ZOA J122134.197-594215.35
dx = (light[0] - galaxy[0]) * math.cos(math.radians(light[1]))
gap = 60 * math.hypot(dx, light[1] - galaxy[1])
print(f"6. From the light to the galaxy: {gap:.1f} arcminutes")
for mpc in (16, 24):
    ly = mpc * 3.2616e6
    print(f"   at {mpc} megaparsecs ({ly / 1e6:.0f} million light-years): {ly * math.radians(gap / 60):,.0f} light-years")
for name, speed in (("Local Group", 1200), ("cosmic background radiation", 1690)):
    print(f"7. {speed} km/s against the {name}: {speed / 75:.1f} to {speed / 70:.1f} megaparsecs")
print(f"8. The faint light of 2024 (magnitude 24.4) is {10 ** (0.4 * (24.4 - 21.9)):.0f} times fainter "
      "than the faintest star the pictures of 2016 and 2017 could show (21.9); both magnitudes are from the entry")
