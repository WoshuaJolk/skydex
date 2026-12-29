"""Brightening of the X-ray source in a globular cluster of M84. Needs numpy."""
import csv
import math
import os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, "observations.csv"))))
old = [r for r in rows if r["date"] < "2020"]
n = sum(int(r["counts_1.5arcsec_0.5_7keV"]) for r in old)
b = sum(float(r["expected_background"]) for r in old)
t = sum(float(r["exposure_ks"]) for r in old)
# 95 percent upper limit on the source counts for n counts on background b, normalised to b (Bayesian, flat prior)
s = np.linspace(0, 40, 40001)
logp = n * np.log(s + b) - s
p = np.exp(logp - logp.max())
up = s[np.searchsorted(np.cumsum(p) / p.sum(), 0.95)]
print(f"{len(old)} observations 2000 to 2019: {n} counts, {b:.1f} expected from the background, {t:.0f} ks, source below {up / t:.4f} counts/ks (95 percent)")
for r in rows:
    if r["date"] < "2020":
        continue
    m, bg, ex = int(r["counts_1.5arcsec_0.5_7keV"]), float(r["expected_background"]), float(r["exposure_ks"])
    rate = (m - bg) / ex
    print(f"{r['date']}, observation {r['obsid']}: {m} counts, {bg:.1f} from the background, {rate:.2f} +- {math.sqrt(m) / ex:.2f} counts/ks, at least {rate / (up / t):.0f} times the old limit")
    ph = [(float(q["time_s"]), float(q["energy_keV"])) for q in csv.DictReader(open(os.path.join(here, "photons.csv"))) if q["obsid"] == r["obsid"]]
    e = np.array([q[1] for q in ph])
    print(f"   median energy {np.median(e):.2f} keV, 0.5 to 2 keV {(e < 2).sum()}, 2 to 7 keV {(e >= 2).sum()}")
