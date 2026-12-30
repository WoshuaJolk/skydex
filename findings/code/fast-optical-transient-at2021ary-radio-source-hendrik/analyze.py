"""Fading rate of the optical flash and summary of the radio measurements."""
import csv
import os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
rows = lambda f: list(csv.DictReader(open(os.path.join(here, f))))
o = rows("optical.csv")
jd = np.array([float(x["jd"]) for x in o])
m = np.array([float(x["g_mag"] or "nan") for x in o])
h = (jd - jd[0]) * 24
print(f"Last visit without a source: {o[0]['date_utc']}, first detection {h[1]:.1f} hours later at {m[1]:.2f} mag")
print(f"Fading: {m[-1] - m[1]:.2f} mag in {h[-1] - h[1]:.1f} hours")
for start in (0.0, h[1] / 2, h[1] - 0.5):
    p = np.polyfit(np.log10(h[1:] - start), -0.4 * m[1:], 1)
    print(f"If it began {start:.1f} hours after the last empty visit, brightness falls as time to the power {p[0]:.2f}")
r = rows("radio.csv")
d = [x for x in r if x["peak_mjy"]]
f = np.array([float(x["peak_mjy"]) for x in d])
print(f"Radio: {len(d)} catalog detections, {f.min():.1f} to {f.max():.1f} mJy")
for x in r:
    if not x["peak_mjy"]:
        print(f"{x['source']} {x['date']}: nothing above {3 * float(x['noise_mjy']):.1f} mJy (three times the noise)")
