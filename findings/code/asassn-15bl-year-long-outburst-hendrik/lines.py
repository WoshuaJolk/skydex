"""Equivalent widths of emission lines in the ESO spectrum of ASASSN-15bl (positive = emission)."""
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
w, f, e = np.loadtxt(os.path.join(HERE, "eso_spectrum_2015-06-21.csv"), delimiter=",", skiprows=1, unpack=True)
lines = {"Fe II 5169": 5169.0, "Fe II 6248": 6247.6, "Ca II 8542": 8542.1, "Ca II 8662": 8662.1, "Mg II 4481": 4481.2,
         "H alpha": 6562.8, "H beta": 4861.3, "He I 5876": 5875.6, "He I 6678": 6678.2, "He I 7065": 7065.2}
for name, x in lines.items():
    near = abs(w - x) < 18
    side = (abs(w - x) > 22) & (abs(w - x) < 60)
    level = np.percentile(f[side], 25)
    step = np.gradient(w)
    width = ((f[near] / level - 1) * step[near]).sum()
    print(f"{name:11s} {width:6.1f} Angstrom")
