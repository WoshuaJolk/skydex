"""Soft and hard X-ray rates per state, from counts in XMM-Newton MOS, Chandra ACIS or Swift XRT. Needs numpy.
XMM-Newton: 20 arcsec circle, both MOS cameras, background flares removed, exposure_ks summed over MOS1 and MOS2.
Chandra: 2.5 to 13.5 arcsec circle, larger far from the axis. Swift: 40 arcsec circle.
Within one galaxy all observations come from the same telescope."""
import csv
import os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
data = {}
for r in csv.DictReader(open(os.path.join(here, "counts.csv"))):
    d = data.setdefault(r["galaxy"], {}).setdefault((r["date"], r["state"]), {"soft": [0, 0], "hard": [0, 0], "t": float(r["exposure_ks"])})
    lo, hi = float(r["energy_low_keV"]), float(r["energy_high_keV"])
    band = "soft" if hi < 1.4 else "hard" if lo > 2.5 else None
    if band:
        d[band][0] += int(r["counts"])
        d[band][1] += float(r["background"])
for galaxy, states in data.items():
    ref = None
    for (date, state), d in states.items():
        d["rate"] = {b: ((d[b][0] - d[b][1]) / d["t"], np.sqrt(d[b][0] + 1) / d["t"]) for b in ("soft", "hard")}
        if state == "uncovered" and (ref is None or d["rate"]["soft"][0] > ref["soft"][0]):
            ref = d["rate"]
    for (date, state), d in sorted(states.items()):
        s, h = d["rate"]["soft"], d["rate"]["hard"]
        print(f"{galaxy} {date} {state}: soft {s[0]:.2f} +- {s[1]:.2f}, hard {h[0]:.2f} +- {h[1]:.2f} counts/ks, "
              f"soft {100 * s[0] / ref['soft'][0]:.0f} %, hard {100 * h[0] / ref['hard'][0]:.0f} % of the brightest uncovered state")
