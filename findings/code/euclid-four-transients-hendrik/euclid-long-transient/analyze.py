#!/usr/bin/env python3
"""Rise, decline and color of the transient. Needs numpy."""
import csv, os
import numpy as np
r = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lightcurve.csv"))))
D = {(x["band"], x["date"]): (float(x["mjd"]), float(x["flux_ujy"]), float(x["err_ujy"])) for x in r}
t0, f0, _ = D["VIS", "2024-11-29"]
for d in ("2024-08-03", "2024-08-22", "2024-11-29", "2025-05-11"):
    t, f, e = D["VIS", d]; h, eh = D["H", d][1:] if ("H", d) in D else (np.nan, np.nan)
    print(f"{d}: VIS {f:.2f} +- {e:.2f} microjansky ({23.9 - 2.5 * np.log10(f):.1f} mag), VIS - H = {2.5 * np.log10(h / f):.2f} +- {1.086 * np.hypot(e / f, eh / h):.2f} mag")
t, f, e = D["VIS", "2025-05-11"]; print(f"Decline in VIS from 29 November to 11 May: {2.5 * np.log10(f0 / f):.2f} mag in {t - t0:.0f} days")
