"""Measure the depth of every event in light_curve.csv. Run: python3 check_depths.py (needs numpy)"""
import csv, os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
light = list(csv.DictReader(open(os.path.join(here, "light_curve.csv"))))
for e in csv.DictReader(open(os.path.join(here, "eclipses.csv"))):
    t0 = float(e["btjd"])
    x = np.array([(float(r["btjd"]) - t0, float(r["flux"])) for r in light if r["event"] == e["event"]])
    k = abs(x[:, 0]) < 25 / 1440
    print(f'{e["event"]:>4}  {e["type"]:<22} sector {e["sector"]:>3}  {e["date"]}  {100 * (1 - x[k, 1].mean()):6.2f} % of the light lost ({k.sum()} points)')
