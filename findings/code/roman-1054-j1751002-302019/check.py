"""Checks from the two tables: straight steady motion, and light in every exposure.

The position errors include 0.015 arcsec for leftover starlight, set from the scatter itself,
so chi2 of the motion is not an independent test."""

import csv
import math
from pathlib import Path

here = Path(__file__).parent
P = list(csv.DictReader(open(here / "positions.csv")))
t = [float(p["mjd_utc"]) * 24 for p in P]
w = [1 / float(p["error_arcsec"]) ** 2 for p in P]
cd = math.cos(math.radians(float(P[0]["dec_deg"])))
for name, k, s in (("east", "ra_deg", 3600 * cd), ("north", "dec_deg", 3600)):
    y = [(float(p[k]) - float(P[0][k])) * s for p in P]
    W = sum(w)
    tm, ym = sum(a * b for a, b in zip(w, t)) / W, sum(a * b for a, b in zip(w, y)) / W
    q = sum(a * (b - tm) ** 2 for a, b in zip(w, t))
    v = sum(a * (b - tm) * (c - ym) for a, b, c in zip(w, t, y)) / q
    r = [c - ym - v * (b - tm) for b, c in zip(t, y)]
    chi2 = sum(a * b * b for a, b in zip(w, r))
    print(f"motion {name}: {v:.3f} +- {q**-0.5:.3f} arcsec/h, largest offset "
          f"{max(map(abs, r)):.3f} arcsec, chi2 {chi2:.1f} for {len(y) - 2}")
L = [(float(r["light_dn_s"]), float(r["error_dn_s"])) for r in csv.DictReader(open(here / "light.csv"))]
W = sum(e**-2 for _, e in L)
m = sum(a / e**2 for a, e in L) / W
print(f"{len(L)} exposures, {sum(a > 0 for a, _ in L)} positive, S/N {m * W**0.5:.1f}, "
      f"AB {26.949 - 2.5 * math.log10(m):.2f}, chi2 of steady light "
      f"{sum(((a - m) / e) ** 2 for a, e in L):.0f} for {len(L) - 1}")
