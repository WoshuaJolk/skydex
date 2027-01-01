#!/usr/bin/env python3
"""Limit on hydrogen at omega Centauri's own velocity, from the GASS spectrum at its centre.

Python alone; no network. Reads spectrum_center.csv (velocity, brightness). The zero level comes from channels
that hold neither the cluster (229.5 km/s) nor the known feature: 100-160 and 260-330 km/s.
"""
import csv, math, os
from statistics import mean, median, stdev

HERE = os.path.dirname(os.path.abspath(__file__))
S = [(float(r["v_lsr_kms"]), float(r["brightness_K"])) for r in csv.DictReader(open(os.path.join(HERE, "spectrum_center.csv"), encoding="utf-8"))]
part = lambda a, b: [t for v, t in S if a <= v <= b]
free = part(100, 160) + part(260, 330)
zero, noise = median(free), stdev(free)
radius = 5490 * 3.0857e18 * math.radians(48 / 60)               # cm, 48 arcmin at 5.49 kpc
N = 1.823e18 * 1.0645 * 3 * noise * 20                          # Gaussian line, 20 km/s wide, 3 sigma peak
M = N * math.pi * radius ** 2 * 1.6735e-24 / 1.989e33
print(f"{len(free)} line-free channels: noise {noise:.3f} K ({stdev(part(100, 160)):.3f} below, {stdev(part(260, 330)):.3f} above)")
print(f"mean within 4 km/s of the cluster velocity: {mean(part(225.47, 233.47)) - zero:.3f} K")
print(f"N_HI < {N:.1e} cm^-2, M_HI < {M:.0f} Suns within 48 arcmin")
