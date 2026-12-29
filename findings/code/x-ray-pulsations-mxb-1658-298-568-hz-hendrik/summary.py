"""Pulse detections and limits of MXB 1658-298 from the measured tables. Needs numpy."""
import csv
import os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, "observations.csv"))))
print("Segments with a power above 25 at 567.9333 Hz (chance probability of one below 4e-6):")
for r in rows:
    if float(r["power_at_567_9333_hz"]) > 25:
        print(f"{r['observation']}, {r['start_utc'][:10]}: power {r['power_at_567_9333_hz']}, amplitude {r['amplitude_percent']} percent")
old = [float(r["upper_limit_95_percent"]) for r in rows if r["start_utc"] < "2000"]
print(f"1999: {len(old)} segments, no detection, median upper limit {np.median(old):.2f} percent")
n = np.array([int(r["photons"]) for r in csv.DictReader(open(os.path.join(here, "profile.csv")))])
for k, name in ((1, "fundamental"), (2, "second harmonic")):
    s = abs((n * np.exp(-2j * np.pi * k * np.arange(len(n)) / len(n))).sum())
    print(f"10 August 2001, folded profile, {name}: power {2 * s ** 2 / n.sum():.0f}, amplitude {200 * s / n.sum():.2f} percent")
p = sorted((float(r["highest_power"]), float(r["frequency_from_hz"])) for r in csv.DictReader(open(os.path.join(here, "search_10_august_2001.csv"))))[::-1]
print(f"Search from 20 to 2000 Hz: highest power {p[0][0]:.0f} near {p[0][1]:.0f} Hz, next {p[1][0]:.0f}")
m = 4 * np.pi ** 2 * 0.729 ** 3 / (4.925491e-6 * 25618.0 ** 2)
for ns in (1.4, 2.0):
    c = np.linspace(0.05, 1, 95001)
    print(f"companion at least {c[np.searchsorted(c ** 3 / (c + ns) ** 2, m)]:.2f} solar masses for a neutron star of {ns}")
