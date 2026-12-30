"""Numbers used in the entry, from the photon list next to this file."""
import csv, os
from collections import defaultdict
here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, "events.csv"))))
AREA = 25**2 / (90**2 - 45**2)  # source circle divided by background ring
ONSET = 26450.0
def net(sel):
    s = sum(1 for r in rows if r["region"] == "source" and sel(r))
    b = sum(1 for r in rows if r["region"] == "background" and sel(r)) * AREA
    return s, b, s - b, (s + b * AREA) ** 0.5
T = lambda r: float(r["time_s"])
E = lambda r: float(r["energy_ev"])
for cam in ("M1", "M2", "PN"):
    a = net(lambda r: r["camera"] == cam and T(r) < 25000)
    b = net(lambda r: r["camera"] == cam and T(r) >= ONSET - 250)
    print(f"{cam}: before {a[0]} photons, {a[1]:.0f} expected from the background; after the onset {b[2]:.0f} +- {b[3]:.0f} net photons")
a = net(lambda r: T(r) >= ONSET - 250)
print(f"all cameras after the onset: {a[2]:.0f} +- {a[3]:.0f} net photons, 0.3 to 8 keV")
for lo, hi in ((0, 500), (500, 1500), (1500, 3000), (3000, 6000), (6000, 10000)):
    w = lambda r: ONSET + lo <= T(r) < ONSET + hi
    s = net(lambda r: w(r) and E(r) < 1500)
    h = net(lambda r: w(r) and E(r) >= 1500)
    t = s[2] + h[2]
    err = 2 * (max(s[2], 1) * max(h[2], 1) * t) ** 0.5 / t**2
    print(f"{lo} to {hi} s after the onset: {t / (hi - lo) * 1000:.0f} net photons per 1000 s, hardness ratio {(h[2] - s[2]) / t:+.2f} +- {err:.2f}")
