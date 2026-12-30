"""Recount the result of the search from the attached table. Python 3, no packages."""
import csv
from pathlib import Path

rows = list(csv.DictReader(open(Path(__file__).resolve().parent / "companion_search.csv")))
for r in rows:
    d = float(r["chi2_one_companion_gaia_hipparcos"]) - float(r["chi2_one_companion_gaia"])
    assert abs(d - float(r["increase"])) < 0.11, r["star"]
for limit in (20, 30, 40):
    q = [r["star"] for r in rows if float(r["increase"]) > limit]
    print(f"increase above {limit}: {len(q)} of {len(rows)}", ", ".join(q) if limit == 30 else "")

# table for the chart
with open(Path(__file__).resolve().parent / "chart.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["star", "listed_period_d", "above_limit", "below_limit", "limit"])
    for r in sorted(rows, key=lambda r: float(r["listed_period_d"])):
        v = r["increase"]
        w.writerow([r["star"], r["listed_period_d"], *((v, "") if float(v) > 30 else ("", v)), 30])
