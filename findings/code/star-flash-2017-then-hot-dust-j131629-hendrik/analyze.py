"""Flash and infrared excess of J131629-454303. Needs only Python."""
import csv
import math
import os
from statistics import mean, median, stdev
here = os.path.dirname(os.path.abspath(__file__))
neo = list(csv.DictReader(open(os.path.join(here, "neowise.csv"))))
gaia = [(float(r["mjd"]), float(r["g"])) for r in csv.DictReader(open(os.path.join(here, "gaia.csv"))) if r["g"]]
flux = lambda m, zero: zero * 10 ** (-0.4 * m)
ZERO = {"w1": 309.54e3, "w2": 171.79e3}  # mJy
base = {}
for b in ZERO:
    v = [float(r[b]) for r in neo if float(r["year"]) < 2017.7]
    base[b] = median(v)
    print(f"{b.upper()} before the flash: {len(v)} half-years, median {base[b]:.2f}, scatter {stdev(v):.2f} mag")
for r in neo:
    if float(r["year"]) > 2017.7:
        e = {b: flux(float(r[b]), ZERO[b]) - flux(base[b], ZERO[b]) for b in ZERO}
        print(f"{r['year'][:7]}: W1 {float(r['w1']):.2f}, W2 {float(r['w2']):.2f}, extra light {e['w1']:.2f} and {e['w2']:.2f} mJy, W2 at {flux(float(r['w2']), 1) / flux(base['w2'], 1):.2f} times normal")
quiet = [g for t, g in gaia if t < 58010]
print(f"Gaia before the flash: {len(quiet)} transits, median {median(quiet):.3f}, scatter {1000 * stdev(quiet):.0f} mmag, last on MJD {max(t for t, g in gaia if t < 58010):.0f}")
t0, g0 = min((t, g) for t, g in gaia if t > 58010)
print(f"First transit in the flash: MJD {t0:.0f}, {1000 * (median(quiet) - g0):.0f} mmag brighter")
r = max(neo, key=lambda r: -float(r["w2"]))
e1, e2 = (flux(float(r[b]), ZERO[b]) - flux(base[b], ZERO[b]) for b in ("w1", "w2"))
planck = lambda lam, T: 1 / (lam ** 3 * (math.exp(14387.77 / (lam * T)) - 1))
T = min(range(400, 3000, 10), key=lambda T: abs(planck(3.353, T) / planck(4.603, T) - e1 / e2))
print(f"Color temperature of the extra light at its peak: about {T} K")
