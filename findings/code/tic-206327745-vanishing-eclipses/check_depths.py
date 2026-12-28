"""Measure every primary eclipse, and the light at the times where one was expected but not seen.
Run: python3 check_depths.py   (needs numpy; reads light_curve.csv next to it)"""
import csv, os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
rows = [(int(r["sector"]), float(r["btjd"]), float(r["flux"])) for r in csv.DictReader(open(os.path.join(here, "light_curve.csv")))]
s, t, f = map(np.array, zip(*rows))
print("Primary eclipses seen (mean light lost within 20 minutes of the middle):")
for sec, t0 in ((68, 3175.3144), (69, 3197.5112), (95, 3885.4699), (96, 3929.8421)):
    k = (s == sec) & (abs(t - t0) < 20 / 1440)
    print(f"  sector {sec:3d}  BTJD {t0:.4f}  {100 * (1 - f[k].mean()):5.1f} %  ({k.sum()} points)")
print("Deepest 3-hour average inside the windows where an eclipse was expected:")
for sec, a, b in ((1, 1330.90, 1335.11), (29, 2108.92, 2110.84), (103, 4173.73, 4174.06), (104, 4195.89, 4196.26), (106, 4240.21, 4240.65)):
    d, n = [], 0
    for c in np.arange(a, b, 1 / 48):
        k = (s == sec) & (abs(t - c) < 1.5 / 24)
        if k.sum() >= (5 if sec == 1 else 10):
            d.append(1 - f[k].mean()); n += 1
    print(f"  sector {sec:3d}  {100 * max(d):5.2f} %  ({n} positions tried)")
