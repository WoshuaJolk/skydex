#!/usr/bin/env python3
"""Recomputes the counts in this follow-up from the attached tables (standard library only). It does not measure the spectra again."""
import csv
from pathlib import Path
H = Path(__file__).parent
rd = lambda f: list(csv.DictReader((H / f).open()))
m, c, t = rd("remeasured_84.csv"), rd("control.csv"), rd("extra_spectra.csv")
print("same direction", sum(r["measured"] == r["published"] for r in m), "of", len(m))
best = lambda r: float(r[r["strongest_line"].lower() + "_line_free_sigma"])
print("same direction without a line fit, over 3 sigma", sum(best(r) * (1 if r["published"] == "turn-on" else -1) > 3 for r in m))
for n, x in (("list", m), ("control", c)):
    print(n, "pass all cuts", sum(int(r["passes_all_cuts"]) for r in x), "| [O III] scaling only", sum(int(r["passes_scaled_only_cuts"]) for r in x), "of", len(x))
print("extra spectra", len(t), "of", len({r["id"] for r in t}), "galaxies")
s = [r for r in t if r["oiii_scaled"] == "1"]
near = [r for r in s if r["source"].startswith("DESI") and abs(float(r["mjd"]) - float(r["mjd_later"])) < 548]
print("DESI within 1.5 years of the later spectrum", len(near), "nearer the later state", sum(float(r["fraction"]) > .5 for r in near), "| others:", [r["name"] for r in near if float(r["fraction"]) <= .5])
e = [r for r in s if abs(float(r["mjd"]) - float(r["mjd_earlier"])) < 400]
print("within 400 days of the earlier spectrum", len(e), "nearer the earlier state", sum(float(r["fraction"]) < .5 for r in e))
for d in ("turn-on", "turn-off"):
    last = {}
    for r in s:
        if float(r["mjd"]) > float(r["mjd_later"]) + 100 and r["published"] == d and float(r["mjd"]) > float(last.get(r["name"], {"mjd": 0})["mjd"]):
            last[r["name"]] = r
    print(d, "seen again after the later spectrum:", {k: round(float(v["fraction"]), 2) for k, v in last.items()})
