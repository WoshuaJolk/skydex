"""Fit the infrared hydrogen line and list the speed of the absorbing gas."""
import csv, os
import numpy as np
D = os.path.dirname(os.path.abspath(__file__))
def load(n):
    r = list(csv.reader(open(os.path.join(D, n))))[1:]
    return np.array(r, float).T
l, f, e, t = load("infrared_photometry.csv")
k = (l > 2.42) & (l < 3.4); l, f, e, t = l[k], f[k], np.hypot(e[k], .03 * f[k]), t[k]
def fit(m):
    best = (1e99,)
    for c in np.arange(2.5, 3.3, .002):
        for s in np.arange(.02, .1, .004):
            A = np.c_[np.ones(m.sum()), l[m] - 2.7, np.exp(-.5 * ((l[m] - c) / s) ** 2)] / e[m][:, None]
            b = np.linalg.lstsq(A, f[m] / e[m], rcond=None)[0]; x = ((A @ b - f[m] / e[m]) ** 2).sum()
            if b[2] > 0 and x < best[0]: best = (x, c, s, b)
    return best
for n, m in (("all", t > 0), ("June 2025", t < 60950), ("December 2025", t > 60950)):
    x, c, s, b = fit(m); A = np.c_[np.ones(m.sum()), l[m] - 2.7] / e[m][:, None]; b0 = np.linalg.lstsq(A, f[m] / e[m], rcond=None)[0]
    print("%-14s line at %.3f um, redshift %.3f, peak/continuum %.1f, chi2 %.0f with line, %.0f without (%d points)" % (n, c, c / .6565 - 1, 1 + b[2] / b[0], x, ((A @ b0 - f[m] / e[m]) ** 2).sum(), m.sum()))
w, y, s = load("visible_spectrum.csv"); g = (s < 1); w, y = w[g], y[g]
for n, r in (("C IV", 1549.), ("Al II", 1671.), ("Fe III", 2070.), ("Fe II", 2382.)):
    q = (w > r * 3.92 * .97) & (w < r * 3.92 * 1.03); i = np.argmin(np.convolve(y, np.ones(9) / 9, "same")[q]); a = w[q][i] / r / 4.16
    print("%-6s deepest point %.0f A, speed %.0f km/s" % (n, w[q][i], 299792 * (1 - a * a) / (1 + a * a)))
