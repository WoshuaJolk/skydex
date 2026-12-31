"""R 39: brightness in red light (Gaia RP) and infrared (NEOWISE) by year."""
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
g = np.loadtxt(os.path.join(HERE, "gaia_rp.csv"), delimiter=",", skiprows=1)
for a in range(2014, 2020):
    m = g[(g[:, 0] >= a) & (g[:, 0] < a + 1), 1]
    if m.size:
        print(f"Gaia RP {a}: {np.median(m):.2f} mag from {m.size} values")
w = np.genfromtxt(os.path.join(HERE, "neowise.csv"), delimiter=",", names=True)
for r in w:
    print(f"NEOWISE {r['year']:.1f}: 3.4 micron {r['w1_mag']:.2f}, 4.6 micron {r['w2_mag']:.2f}")
d = w["w1_mag"][0] - w["w1_mag"][-1]
print(f"rise at 3.4 micron: {d:.2f} mag, a factor of {10 ** (0.4 * d):.1f}")
