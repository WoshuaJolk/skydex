"""Finds the emission lines in the Gaia spectra of both nebulae and in the SPHEREx data of J1148-1830."""
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
for name in ("j1148", "j0001"):
    w, f, e = np.loadtxt(os.path.join(HERE, f"gaia_{name}.csv"), delimiter=",", skiprows=1).T
    level = np.median(f[(w > 540) & (w < 620)])
    for line, rest, lo, hi in (("[O III]", 500.8, 470, 540), ("H alpha", 656.5, 620, 700)):
        k = (w > lo) & (w < hi)
        i = f[k].argmax()
        print(f"{name} {line}: peak at {w[k][i]:.0f} nm (rest {rest}), {f[k][i] / e[k][i]:.0f} sigma, {f[k][i] / level:.0f} times the light at 540-620 nm")
w, f, e = np.loadtxt(os.path.join(HERE, "spherex_j1148.csv"), delimiter=",", skiprows=1).T
for line, rest in (("He I 1.083", 1.083), ("Pa beta 1.282", 1.282), ("Pa alpha 1.876", 1.876), ("Br alpha 4.052", 4.052)):
    near = abs(w - rest) < 0.012 * rest
    side = (abs(w - rest) > 0.03 * rest) & (abs(w - rest) < 0.12 * rest)
    i = f[near].argmax()
    print(f"SPHEREx {line} um: {f[near][i]:.2f} +- {e[near][i]:.2f} mJy, surroundings {np.median(f[side]):.2f} mJy")
