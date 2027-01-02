"""Recurrence of the visible fades and infrared flares. Usage: python3 young_fit.py star.csv"""
import csv, sys
import numpy as np
rows = list(csv.DictReader(open(sys.argv[1])))
red = np.array([(float(r["mjd"]), float(r["red"])) for r in rows if r["red"]])
ir = np.array([(float(r["mjd"]), float(r["infrared"])) for r in rows if r["infrared"]])
low = red[red[:, 1] < 63]  # fainter by more than 0.5 mag
starts = []
for t, v in low:
    if not starts or t - starts[-1][1] > 120: starts.append([t, t, v])
    else: starts[-1][1] = t; starts[-1][2] = min(starts[-1][2], v)
for a, b, v in starts: print(f"fade: MJD {a:.0f} to {b:.0f}, faintest {v:.0f}% of normal")
for t, v in ir:
    if v > 120: print(f"infrared: MJD {t:.0f}, {v:.0f}% of normal")
t0 = np.array([s[0] for s in starts]); k = np.arange(len(t0))
p, a = np.polyfit(k, t0, 1); print(f"period from fade starts {p:.0f} d, next start MJD {a + p * len(t0):.0f}")
