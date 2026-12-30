"""at_22.py : is any 22-micrometer light left at Fresh_022 and Fresh_185? Reads pictures-22.csv and prints the two rows that at-22.csv has for them. Needs numpy, a few seconds.
A bell curve as wide as WISE's spots (12 x 1.1 arcseconds) is set at the star's place and at the neighbor's (AllWISE), both strengths and the ground are fitted. The same fit at 200 empty places gives the error.
at-22.csv holds all eight; the other six pictures aren't attached, their fit is the same without a neighbor."""
import csv, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); I = {}
AT = {'Fresh_022': (53.808718, -48.481298, 53.8135014, -48.4795894, 69.96231, 69.64080), 'Fresh_185': (41.833816, -51.59038, 41.8389353, -51.5863404, 69.55884, 70.12674)}        # star, neighbor (degrees), the star's place in the picture
PX, ZERO = 1.375, 13.0; s = 12 * 1.1 / 2.3548 / PX; Y, X = np.mgrid[:141, :141]; bell = lambda u, v: np.exp(-((X - u) ** 2 + (Y - v) ** 2) / 2 / s ** 2)
for r in csv.reader(open(os.path.join(HERE, 'pictures-22.csv'))):
    if r[0] in AT: I.setdefault(r[0], []).append([float(v) for v in r[2:]])
for n, (a, d, A, D, x, y) in AT.items():
    im = np.array(I[n]); nb = (x - (A - a) * np.cos(np.radians(d)) * 3600 / PX, y + (D - d) * 3600 / PX)
    def fit(u, v, more):
        m = np.hypot(X - u, Y - v) * PX < 18
        for q in more: m |= np.hypot(X - q[0], Y - q[1]) * PX < 20
        return np.linalg.lstsq(np.c_[(bell(u, v)[m],) + tuple(bell(*q)[m] for q in more) + (np.ones(m.sum()),)], im[m], rcond=None)[0]
    p = fit(x, y, [nb]); rng = np.random.default_rng(4); E = []
    while len(E) < 200:
        u, v = rng.uniform(20, 120, 2)
        if min(np.hypot(u - q[0], v - q[1]) * PX for q in [(x, y), nb]) > 32: E.append(fit(u, v, [])[0])
    E = np.array(E); print('%s: at the star %.3f +- %.3f, neighbor %.3f' % (n, p[0], 1.4826 * np.median(abs(E - np.median(E))), p[1]))
