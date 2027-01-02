"""Recomputes the counts quoted in the entry from catalog.csv and sample_counts.csv."""
import csv, os
here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, "catalog.csv"))))
days = sorted(int(r["days"]) for r in rows)
print("galaxies", len(rows))
print("strengthened", sum(r["direction"] == "brighter" for r in rows), "faded", sum(r["direction"] == "fainter" for r in rows))
print("days between spectra", days[0], "to", days[-1], "median", days[len(days) // 2])
print("brightness change agrees at 3 sigma (ZTF g or WISE W1)", sum(r["independent_light_agrees_3sigma"] == "True" for r in rows))
print("listed as changing before", sum(bool(r["reported_before"]) for r in rows))
print("with an older Sloan spectrum", sum(bool(r["older_sloan_mjd"]) for r in rows))
for r in csv.DictReader(open(os.path.join(here, "sample_counts.csv"))):
    print(r["sample"], r["galaxies_passing"], "of", r["galaxies_compared"])
