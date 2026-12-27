#!/usr/bin/env python3
"""Rise and color of the outburst. Needs numpy."""
import csv, os
import numpy as np
r = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lightcurve.csv"))))
D = {(x["band"], x["date"]): (float(x["mjd"]), float(x["flux_ujy"]), float(x["err_ujy"])) for x in r}
days = sorted({x["date"] for x in r})
q = np.array([D["VIS", d][1] for d in days if d < "2024-10"])
print(f"VIS before October 2024: mean {q.mean():.3f}, scatter {q.std():.3f} microjansky ({len(q)} visits)")
for d in [d for d in days if d > "2024-12-20"]:
    t, f, e = D["VIS", d]; h, eh = D["H", d][1:]
    print(f"{d}: VIS {f:.2f} +- {e:.2f} microjansky ({23.9 - 2.5 * np.log10(f):.1f} mag), VIS - H = {2.5 * np.log10(h / f):.2f} +- {1.086 * np.hypot(e / f, eh / h):.2f} mag")
P = [D["VIS", d] for d in days if d > "2024-12"]
for a, b in zip(P, P[1:]):
    print(f"MJD {a[0]:.0f} to {b[0]:.0f}: flux doubled every {np.log(2) * (b[0] - a[0]) / np.log(b[1] / a[1]):.1f} days")
print(f"Total rise from 12 December to 22 January: factor {P[-1][1] / P[0][1]:.0f} in {P[-1][0] - P[0][0]:.0f} days")
