"""Counts the numbers of the 43 lights again from galaxies.csv. Standard Python only, no network."""
import csv
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "galaxies.csv"), newline="") as f:
    rows = list(csv.DictReader(f))


def fits(r):
    return abs(float(r["redshift_small_spectra"]) - float(r["redshift_galaxy"])) <= 0.0075


print("lights with a measured galaxy:", len(rows), dict(Counter(r["group"] for r in rows)))
print("distance fits within 0.0075:", sum(map(fits, rows)), dict(Counter(r["type"] for r in rows if fits(r))))
new = [r for r in rows if r["compared_before"] == "no"]
print("compared for the first time:", len(new), "| of these fit:", sum(map(fits, new)))
print("less than 1 arcsecond from the galaxy's place:", sum(float(r["arcsec_from_galaxy"]) < 1 for r in rows))
print("largest distance on the sky:", max(float(r["arcsec_from_galaxy"]) for r in rows), "arcseconds")
for r in rows:
    if not fits(r):
        print("doesn't fit:", r["ra_deg"], r["dec_deg"], r["type"], r["redshift_small_spectra"], "galaxy", r["redshift_galaxy"])
