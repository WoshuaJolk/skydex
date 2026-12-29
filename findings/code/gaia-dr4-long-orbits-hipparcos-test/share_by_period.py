"""Recompute the numbers of the entry from the two attached tables. Python 3, no packages.
Writes share_by_period.csv, from which the chart is drawn."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
orbits = [(float(r["listed_period_d"]), r["conflict_3sigma"] == "1") for r in csv.DictReader(open(HERE / "orbits.csv"))]


def share(lo, hi):
    c = [bad for p, bad in orbits if lo <= p < hi]
    return sum(c), len(c)


print("orbits compared with Hipparcos:", len(orbits))
for lo, hi in ((1500, 2200), (100, 1300)):
    k, n = share(lo, hi)
    print(f"listed values, {lo}-{hi} d: {k} of {n} in conflict ({100 * k / n:.0f}%)")

fits = list(csv.DictReader(open(HERE / "joint_fit_hipparcos.csv")))
for sample in sorted({r["sample"] for r in fits}):
    q = [r for r in fits if r["sample"] == sample]
    for col in ("rejected_within_25pct", "rejected_half_to_twice", "rejected_up_to_3x", "rejected_up_to_5x"):
        v = [r[col] for r in q if r[col] != ""]
        if v:
            print(f"new fit, {sample}, {col}: {v.count('1')} of {len(v)} ({100 * v.count('1') / len(v):.0f}%)")

edges = [100, 200, 400, 700, 1000, 1300, 1500, 1600, 1700, 1800, 1900, 2000, 2200, 2500, 3000, 5000]
with open(HERE / "share_by_period.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["period_d", "percent_in_conflict", "error", "in_conflict", "orbits"])
    for lo, hi in zip(edges, edges[1:]):
        k, n = share(lo, hi)
        s = k / n
        w.writerow([round((lo * hi) ** 0.5), round(100 * s, 1), round(100 * (s * (1 - s) / n) ** 0.5, 1), k, n])
