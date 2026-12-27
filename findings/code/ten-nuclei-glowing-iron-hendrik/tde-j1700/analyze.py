#!/usr/bin/env python3
"""Print the light-curve range per band and the line measurements. Python 3 standard library only."""
import csv, os
H = os.path.dirname(os.path.abspath(__file__)); B = {}
for r in csv.DictReader(open(os.path.join(H, "photometry.csv"))): B.setdefault(r["band"], []).append((float(r["value"]), float(r["err"]), float(r["year"])))
for b, v in B.items():
    q = [x[0] for x in v if x[2] < 2021.6]; m = max(v); print(f"{b}: {min(q)} to {max(q)} before 2021.6, brightest {m[0]} +- {m[1]} at {m[2]:.2f}")
L = {r["line"]: (float(r["flux_1e-17_erg_s_cm2"]), float(r["err"])) for r in csv.DictReader(open(os.path.join(H, "pipeline", "desi_lines.csv")))}
for k, (a, e) in L.items(): print(f"{k}: {a} +- {e} ({a/e:.1f} sigma)")
x, o, e = L["[Fe X] 6375"][0], *L["[O III] 5007"]; print(f"[Fe X] / [O III]: {x/o:.1f}, at least {x/(o+2*e):.1f} if [O III] is 2 sigma higher")
