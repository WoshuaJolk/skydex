"""Prints the numbers of this follow-up from ring-counts.csv and works the gaps out again (Python 3, nothing else needed)."""
import csv, os
from math import hypot
R = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ring-counts.csv"), encoding="utf-8-sig")))
for r in R:
    g, e, c, s = (float(r[k]) for k in ("galaxy_excess_on_ring_pct", "error_pct", "gas_cloud_excess_pct", "gas_cloud_count_error_pct"))
    print(f"{r['ring']}, {r['outline']}, {r['galaxy_sample']}: galaxies {g:+.1f} +- {e:.1f} %, gas clouds {c:+.1f} +- {s:.1f} %, {(c - g) / hypot(e, s):.2f} sigma below (table {r['sigma_below_gas_clouds']})")
for r in R:
    if r["ring"] == "Giant Ring" and "Extended" not in r["galaxy_sample"]:
        print(f"Giant Ring, {r['galaxy_sample']}: {(float(r['gas_cloud_excess_pct']) - float(r['galaxy_excess_on_ring_pct'])) / float(r['error_pct']):.2f} sigma if the error of the gas clouds is left out (only to compare with the README here)")
g, e = next((float(r["galaxy_excess_on_ring_pct"]), float(r["error_pct"])) for r in R if r["ring"] == "Big Ring" and r["role"] == "main")
print(f"Big Ring main count against the parent's unused clouds (+29 +- 27 %): {(29 - g) / hypot(e, 27):.2f} sigma")
