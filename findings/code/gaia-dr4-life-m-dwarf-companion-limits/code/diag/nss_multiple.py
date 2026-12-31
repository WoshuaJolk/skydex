"""Correction of 2026-12-31: DR4 solutions of the 1,546 targets in nss_multiple_orbits and nss_multiple_orbits_supp.
Writes nss_multiple_orbits.csv next to targets.csv. Usage (in the attachments folder): python code/diag/nss_multiple.py"""
import csv
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from tap import sync  # noqa: E402


def rd(p):
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


T = {r["source_id"]: r for r in rd("targets.csv")}
V = {r["source_id"]: r for r in rd("vetting.csv")}
LS = {r["source_id"]: r for r in rd("limits_summary.csv")}
ids, rows = list(T), []
for tab in ("nss_multiple_orbits", "nss_multiple_orbits_supp"):
    for k in range(0, len(ids), 500):
        sync(f"SELECT * FROM gaiadr4.{tab} WHERE source_id IN ({','.join(ids[k:k + 500])})", "part.csv")
        for r in rd("part.csv"):
            i = r["source_id"]
            v = V.get(i)
            rows.append(dict(source_id=i, name=" ".join(T[i]["main_id"].split()), table=tab, solution_type=r["solution_type"],
                             period_d=f"{float(r['period']):.6g}", period_error_d=f"{float(r['period_error']):.3g}",
                             eccentricity=f"{float(r['eccentricity']):.3f}", significance=f"{float(r['significance']):.2f}",
                             flags=r["flags"], other_nss_types=T[i]["nss_types"], detected=LS[i]["detected"] if i in LS else "",
                             our_period_d=f"{float(v['P']):.5g}" if v and v["P"] else ""))
        time.sleep(1.5)
os.remove("part.csv")
rows.sort(key=lambda r: -float(r["significance"]))
with open("nss_multiple_orbits.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
print(len(rows), "rows")
