#!/usr/bin/env python3
"""Mean flux in time windows (ZTF), infrared change (NEOWISE). Needs numpy."""
import csv, os
import numpy as np
D = os.path.dirname(os.path.abspath(__file__))
def load(f): return list(csv.DictReader(open(os.path.join(D, f))))
Z = load("ztf_lightcurve.csv")
W = [("quiet, 2018 to June 2020", 58150, 59030), ("first outburst, October to December 2020", 59110, 59195), ("late 2021 to mid 2022", 59470, 59770), ("second outburst, December 2022 to January 2023", 59920, 59980),
     ("spring 2023", 60030, 60110), ("third outburst, December 2023 to January 2024", 60280, 60340), ("winter 2024/25", 60600, 60820), ("October to November 2025", 60940, 61015), ("January 2026", 61045, 61090)]
for b in "rg":
    R = np.array([(float(x["mjd"]), float(x["flux_ujy"]), float(x["err_ujy"])) for x in Z if x["band"] == b])
    for n, lo, hi in W:
        q = R[(R[:, 0] >= lo) & (R[:, 0] < hi)]
        if len(q) < 2: continue
        w = 1 / q[:, 2] ** 2; m = (q[:, 1] * w).sum() / w.sum(); e = w.sum() ** -.5
        e *= max(1, np.sqrt((w * (q[:, 1] - m) ** 2).sum() / (len(q) - 1)))
        print(f"{b} band, {n}: {m:.1f} +- {e:.1f} microjansky ({len(q)} images)")
N = load("neowise.csv")
for b in ("W1", "W2"):
    R = np.array([(float(x["mjd"]), float(x["flux_ujy"]), float(x["err_ujy"])) for x in N if x["band"] == b]); q = R[:, 0] < 59000; p = R[~q]
    m = np.average(R[q, 1], weights=R[q, 2] ** -2); i = p[:, 1].argmax()
    print(f"{b}: {m:.0f} microjansky until mid 2020 (scatter {R[q, 1].std():.0f}), highest {p[i, 1]:.0f} +- {p[i, 2]:.0f} in {2000 + (p[i, 0] - 51544.5) / 365.25:.1f}, factor {p[i, 1] / m:.2f}")
