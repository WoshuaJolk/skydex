#!/usr/bin/env python3
# Size and time of the fading in NEOWISE. Standard library only.
import csv, os
from datetime import date, timedelta
from statistics import median
H = os.path.dirname(os.path.abspath(__file__)); R = lambda n: [{k: float(v) for k, v in r.items()} for r in csv.DictReader(open(os.path.join(H, n)))]
day = lambda m: (date(1858, 11, 17) + timedelta(days=int(m))).isoformat()[:7]
v = sorted(R("neowise.csv"), key=lambda r: r["mjd"]); a = [r for r in v if r["mjd"] < 59700]; b = v[-2:]
for w in ("w1", "w2"):
    m = median(r[w] for r in a); s = 1.48 * median(abs(r[w] - m) for r in a); n = median(r[w] for r in b)
    print(f"{w.upper()}: {m:.2f} (scatter {s:.2f}) in {len(a)} visits from {day(a[0]['mjd'])} to {day(a[-1]['mjd'])}, {n:.2f} in the last two, {100 * 10 ** (-.4 * (n - m)):.0f} percent of the earlier light")
print("Decline, W1:", ", ".join(f"{day(r['mjd'])} {r['w1']:.2f}" for r in v[-6:]))
print("W1-W2:", ", ".join(f"{day(r['mjd'])} {r['w1'] - r['w2']:.2f}" for r in v[-6:]))
g = [r["g_mag"] for r in R("gaia.csv")]; print(f"Gaia G, 2014 to 2020: {min(g):.2f} to {max(g):.2f}")
