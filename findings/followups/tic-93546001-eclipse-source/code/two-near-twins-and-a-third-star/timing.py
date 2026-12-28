"""Eclipse time shifts (eclipse_times.csv, from TESSCut pixels) against Gaia's 235-day orbit, then without one sector at a time.
Sectors 9 and 35 are too noisy and are left out."""
import os
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
P, E, W, TP = 235.33628637679365, 0.0813098286043542, np.radians(23.477669245431866), -77.7224753551126 + 936.875
d = pd.read_csv(os.path.join(HERE, "eclipse_times.csv"))
d = d[~d.sector.isin([9, 35]) & (d.error_min < 3) & d.depth_ratio.between(.6, 1.5)]
g = d.groupby(["sector", "series"])
m = g.agg(t=("predicted_btjd", "mean"), shift=("shift_min", "median"), n=("shift_min", "size"), err=("error_min", "median"),
          scatter=("shift_min", lambda x: 1.4826 * np.median(abs(x - x.median())))).reset_index()
m["e0"] = 1.25 * np.maximum(m.scatter, m.err) / np.sqrt(m.n)


def delay(t):
    a = 2 * np.pi * ((t - TP) / P % 1)
    x = a.copy()
    for _ in range(50):
        x -= (x - E * np.sin(x) - a) / (1 - E * np.cos(x))
    v = 2 * np.arctan2(np.sqrt(1 + E) * np.sin(x / 2), np.sqrt(1 - E) * np.cos(x / 2))
    return (1 - E * E) / (1 + E * np.cos(v)) * np.sin(v + W)


def fit(q):
    """Offset per eclipse series, linear drift, orbit; extra sector-to-sector noise is free."""
    t = q.t.values
    X = np.c_[q.series == 0, q.series == 1, (t - 3000) / 1000, delay(t)].astype(float)
    best = None
    for j in np.linspace(.05, 3, 60):
        s = np.hypot(q.e0, j).values
        A = X / s[:, None]
        c = np.linalg.lstsq(A, q["shift"] / s, rcond=None)[0]
        l = -.5 * ((A @ c - q["shift"] / s) ** 2).sum() - np.log(s).sum()
        if best is None or l > best[0]:
            best = (l, c[-1], np.sqrt(np.linalg.pinv(A.T @ A)[-1, -1]))
    return best[1:]


print("all sectors: %.2f +- %.2f minutes (expected 1.7)" % fit(m))
for s in sorted(m.sector.unique()):
    print("without sector %d: %.2f +- %.2f" % (s, *fit(m[m.sector != s])))
