"""Fit a planet transit to the folded light curve in fold.csv.
usage: python3 fit_fold.py fold.csv PERIOD_DAYS STAR_RADIUS_SUN STAR_MASS_SUN
fold.csv: hours from mid-dip, flux (ppt, 0 = out of dip), error (ppt), orbit number.
Light is scaled so that each TESScut sector matches the neighbour-corrected TGLC depth.
Also prints the odd/even comparison and the fit of a pure V shape."""
import sys
import numpy as np
from scipy.optimize import least_squares

hours, flux, err, cycle = np.loadtxt(sys.argv[1], delimiter=",", skiprows=1).T
period, r_star, m_star = map(float, sys.argv[2:5])
edges = np.linspace(0, 1, 61)
ring = (edges[1:] + edges[:-1]) / 2
mu = np.sqrt(1 - ring**2)
light = (1 - 0.25 * (1 - mu) - 0.3 * (1 - mu) ** 2) * np.diff(edges**2)
light /= light.sum()


def blocked(d, k):
    """Fraction of starlight hidden by a disc of radius k at distance d (star radii)."""
    d = np.maximum(np.abs(d), 1e-6)[:, None]
    c = np.clip((ring**2 + d**2 - k * k) / (2 * ring * d), -1, 1)
    return (np.arccos(c) / np.pi) @ light


def planet(p, h):
    t0, k, b, a_r = p[:4]
    out = 0
    for off in np.linspace(-0.25, 0.25, 7):  # half-hour averaging
        ph = 2 * np.pi * (h + off - t0) / 24 / period
        out = out - 1e3 * blocked(np.hypot(a_r * np.sin(ph), b * np.cos(ph)), k) / 7
    return out


def vee(p, h):
    out = 0
    for off in np.linspace(-0.25, 0.25, 7):
        out = out - p[1] * np.clip(1 - np.abs(h + off - p[0]) / p[2], 0, None) / 7
    return out


def soft(r):
    return 4 * np.arcsinh(r / 4)


def fit(model, start, lo, hi, use=slice(None)):
    return least_squares(lambda p: soft((flux[use] - p[-1] - model(p, hours[use])) / err[use]),
                         start, bounds=(lo, hi), x_scale=np.maximum(np.abs(start), 0.1))


best = min((fit(planet, [0, 0.2, b, 10, 0], [-1, 0.02, 0, 2, -20], [1, 0.6, 1.4, 60, 20])
            for b in (0.2, 0.5, 0.8)), key=lambda f: f.cost)
sig = np.sqrt(np.diag(np.linalg.pinv(best.jac.T @ best.jac)))
expected = 4.2 * m_star ** (1 / 3) * period ** (2 / 3) / r_star
print("points", len(hours))
print("radius ratio %.4f +- %.4f" % (best.x[1], sig[1]))
print("impact parameter %.2f +- %.2f" % (best.x[2], sig[2]))
print("a/R from the dip shape %.2f +- %.2f, expected for the star %.2f" % (best.x[3], sig[3], expected))
print("radius %.2f Jupiter" % (best.x[1] * r_star * 9.95))
v = min((fit(vee, [0, 50, w, 0], [-1, 1, 0.5, -20], [1, 300, 4, 20]) for w in (1, 1.5)), key=lambda f: f.cost)
print("chi-square of V shape minus planet: %.1f" % (2 * (v.cost - best.cost)))
shape = planet(best.x, hours)
deep = []
for odd in (0, 1):
    s = (cycle % 2 == odd) & (np.abs(hours) < 3.5)
    A = np.c_[shape[s], np.ones(s.sum())] / err[s][:, None]
    cov = np.linalg.inv(A.T @ A)
    deep.append((cov @ A.T @ (flux[s] / err[s]), cov))
(a, ca), (c, cc) = deep
ratio = c[0] / a[0]
print("odd/even depth ratio %.3f +- %.3f" % (ratio, ratio * np.hypot(np.sqrt(ca[0, 0]) / a[0], np.sqrt(cc[0, 0]) / c[0])))
