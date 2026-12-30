"""The three wide lines of the DESI spectrum: place, width and strength, each fitted with its place left free.
Two bell curves for each line. Errors from 30 made-up copies. Needs numpy 2 and scipy. Run: python3 lines.py"""
import csv, os
import numpy as np
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
w, f, e0 = np.array([[float(r[k]) for k in ('wavelength_A', 'flux', 'error')] for r in csv.DictReader(open(os.path.join(HERE, 'spectrum.csv')))]).T
c, Z, rng, rows = 299792.458, 1.7836, np.random.default_rng(1), []
g = np.linspace(-20000, 20000, 8001)

def wide(x, p):
    return p[2] * np.exp(-.5 * ((x - p[3]) / p[4]) ** 2) + p[5] * np.exp(-.5 * ((x - p[3] - p[7]) / p[6]) ** 2)

def values(p):
    x = p[3] * (1 + g / c)
    y = wide(x, p)
    i = np.where(y > y.max() / 2)[0]
    return x[y.argmax()], (i[-1] - i[0]) * (g[1] - g[0]), np.trapezoid(y, x)

for name, rest, half in (('C IV', 1549.06, 90), ('C III]', 1908.73, 110), ('Mg II', 2798.75, 130)):
    L = rest * (1 + Z)
    k = abs(w - L) < half * 2.78 / 2 * 1.6
    x, y, e = w[k], f[k], e0[k]
    model = lambda p: p[0] + p[1] * (x - L) / 100 + wide(x, p)
    def fit(yy):
        best = None
        for s in (20, 45, 70):
            for t in (8, 20):
                o = least_squares(lambda p: (model(p) - yy) / e, [np.median(yy), 0, np.ptp(np.percentile(yy, [50, 99])), L, s, .3, t, 0],
                                  bounds=([-9, -9, 0, L - 120, 8, 0, 4, -30], [99, 9, 99, L + 120, 130, 99, 40, 30]))
                if best is None or o.cost < best.cost:
                    best = o
        return best
    o = fit(y)
    chi = 2 * o.cost / (len(x) - 8)
    peak, width, S = values(o.x)
    copies = np.array([values(fit(model(o.x) + rng.normal(0, e) * max(1, chi ** .5)).x) for _ in range(30)])
    s = copies.std(0)
    print('%-6s found at %.1f +- %.1f, redshift %.4f, width %.0f +- %.0f km/s, strength %.0f +- %.0f, chi2/n %.2f' % (name, peak, s[0], peak / rest - 1, width, s[1], S, s[2], chi))
    rows.append([name, rest, '%.1f' % peak, '%.1f' % s[0], '%.4f' % (peak / rest - 1), '%.0f' % width, '%.0f' % s[1], '%.1f' % S, '%.1f' % s[2]])
with open(os.path.join(HERE, 'lines.csv'), 'w', newline='') as h:
    out = csv.writer(h, lineterminator='\n')
    out.writerow(['line', 'rest_wavelength_A', 'found_at_A', 'error_A', 'redshift', 'width_km_s', 'error_km_s', 'strength', 'error_strength'])
    out.writerows(rows)
