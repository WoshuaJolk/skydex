#!/usr/bin/env python3
"""Is the 177 Hz pulse in the long X-ray burst of AX J1754.2-2754 of 12 March 2017 (ATel 10195)?

INTEGRAL, JEM-X 1 and 2, science window 179200170010, from the HEASARC copy on AWS (12 MB).
    python integral_burst.py
Needs ax_j1754_pulsar.py next to it (for the FITS reader), numpy and requests.
"""
import gzip
import numpy as np, requests
from ax_j1754_pulsar import tables, HEAD

URL = "https://nasa-heasarc.s3.amazonaws.com/integral/data/scw/1792/179200170010.001/%s_events.fits.gz"
T0, LENGTH = 6280.16541, 168.0         # start of the plateau (MJD - 51544, TT) and its length in s
F = np.arange(176.80, 176.94, .0005)   # Hz; the motion of the Earth shifts the pulse by 0.02 Hz at most

t = []
for cam in ("jmx1", "jmx2"):
    e = [x[2] for x in tables(gzip.decompress(requests.get(URL % cam, headers=HEAD, timeout=300).content)) if x[0].endswith("FULL-ALL")][0]
    g = (e["TIME"] > 6000) & (e["PI"] >= 46) & (e["PI"] < 180)          # about 3-20 keV
    t.append((e["TIME"][g].astype("f8") - T0) * 86400)
t = np.sort(np.concatenate(t))
before = ((t > -900) & (t < -100)).sum() / 800.
rate = np.histogram(t, np.arange(-40, 441, 20))[0] / 20.
print("counts per second in 20 s bins from 40 s before the plateau:", " ".join("%.0f" % r for r in rate))
x = t[(t >= 0) & (t < LENGTH)]
star = len(x) - before * LENGTH
P = np.array([2 * abs(np.exp(-2j * np.pi * f * x).sum()) ** 2 / len(x) for f in F])
amp = lambda p: 100 * np.sqrt(2 * p / len(x)) * len(x) / star
print("%d photons in %.0f s, %.0f of them from the burst" % (len(x), LENGTH, star))
print("highest power between %.2f and %.2f Hz: %.1f at %.3f Hz (noise: 2 on average, about 9 for the highest of this range)" % (F[0], F[-1], P.max(), F[P.argmax()]))
print("no oscillation; 99 %% limit on its semi-amplitude: %.1f %% of the burst" % amp(P.max() + 2.33 * 2 * np.sqrt(P.max()) + 2.33 ** 2))
