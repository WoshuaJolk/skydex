"""Recounts the numbers of the entry from the two tables beside it. Plain Python 3, no packages: python3 numbers.py"""
import csv, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
stars = list(csv.DictReader(open(os.path.join(HERE, "stars.csv"))))
print("Stars near each track, and stars on the line")
for source in ("DESI DR1", "Gaia DR4"):
    for stream in dict.fromkeys(r["stream"] for r in stars if r["speeds_from"] == source):
        g = [r for r in stars if r["stream"] == stream and r["speeds_from"] == source]
        print(f"  {source}  {stream:28s} {len(g):3d} stars, {sum(r['on_line'] == 'yes' for r in g):3d} on the line")

def normal(a, b, middle, width):
    return 0.5 * (math.erf((b - middle) / width / 2**.5) - math.erf((a - middle) / width / 2**.5))

def at_least(k, n, p):
    return sum(math.comb(n, i) * p**i * (1 - p)**(n - i) for i in range(k, n + 1))

print("\nPotomac: the DESI group and the Gaia giants")
for source in ("DESI DR1", "Gaia DR4"):
    for r in stars:
        if r["stream"] == "Potomac" and r["speeds_from"] == source and r["on_line"] == "yes":
            print(f"  {r['star']}  G {r['G']}  place {float(r['place_along_deg']):+6.2f} deg  {float(r['speed_km_s']):+7.1f} +- {r['error_km_s']} km/s")
print("\nA rough check with one formula (not the test of the entry): giants beside Potomac's track have")
print("speeds at rest of -22 km/s with a scatter of 154. The window around the predicted line is 40 km/s wide.")
p = normal(100, 140, -22, 154)
print(f"  one such giant lands in it in {100 * p:.0f} of 100 cases; four or more of five in 1 of {1 / at_least(4, 5, p):,.0f}")

ravi = list(csv.DictReader(open(os.path.join(HERE, "ravi-fields.csv"))))
print("\nRavi's own fields: stars within 30 km/s of the predicted speed")
for group in dict.fromkeys(r["group"] for r in ravi):
    for source in dict.fromkeys(r["source"] for r in ravi if r["group"] == group):
        g = [r for r in ravi if r["group"] == group and r["source"] == source]
        print(f"  {group:12s} {source:5s} {len(g):3d} stars, {sum(r['within_30_km_s'] == 'yes' for r in g):3d} within 30 km/s")
