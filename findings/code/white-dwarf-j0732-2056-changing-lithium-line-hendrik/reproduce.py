"""Measures the line at 6710 Angstrom and two control windows in the SDSS-V spectra of four nights."""
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
d = np.loadtxt(os.path.join(HERE, "spectra.csv"), delimiter=",", skiprows=1)


def width(w, y, v, center, half, outer):
    line = (abs(w - center) < half) & (v > 0)
    side = (abs(w - center) > half + 5) & (abs(w - center) < outer) & (v > 0) & (abs(w - 6563) > 25)
    fit = np.polyval(np.polyfit(w[side] - center, y[side], 1, w=v[side] ** 0.5), w - center)
    scale = max(1, np.std((y - fit)[side] * v[side] ** 0.5))
    step = np.gradient(w)
    return ((1 - y / fit) * step)[line].sum(), scale * np.sqrt((step[line] ** 2 / v[line] / fit[line] ** 2).sum())


E = []
for mjd in np.unique(d[:, 0]):
    w, y, v = d[d[:, 0] == mjd][:, 1:].T
    r = [width(w, y, v, *q) for q in ((6709.6, 30, 120), (7065, 30, 120), (6430, 30, 100))]
    E.append(r[0])
    print(int(mjd), "lithium %.1f +- %.1f Angstrom, controls at 7065 and 6430: %.1f +- %.1f, %.1f +- %.1f" % (r[0] + r[1] + r[2]))
v, e = np.array(E).T
m = np.average(v, weights=1 / e ** 2)
print("constant line: chi2 %.0f for %d degrees of freedom" % ((((v - m) / e) ** 2).sum(), len(v) - 1))

S = []
for mjd in (59276, 59293):
    w, y, v = d[d[:, 0] == mjd][:, 1:].T
    v = np.where((abs(w - 6709.6) < 33) | (abs(w - 6564.6) < 33), 0, v)
    S.append(width(w, y, v, 6415, 30, 120))
a, e = np.array(S).T
print("split hydrogen would absorb at 6415 too: %.1f +- %.1f Angstrom on the two strong nights" % (np.average(a, weights=1 / e ** 2), (1 / e ** 2).sum() ** -0.5))
