"""J1708+1629: light left at the places of the third and fourth image, control places, and a simple lens model."""
import os

import numpy as np
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
PIX = 58.93
# offsets east and north in milliarcseconds from RA 257.05838, Dec +16.49366
A, B, C, D = map(np.array, ((-7, -41), (5, 114), (282, -460), (621, 85)))
SHARE = np.array([0.58, 0.42, 0.124, 0.041])
off, light = np.loadtxt(os.path.join(HERE, "profile.csv"), delimiter=",", skiprows=1).T
d = np.loadtxt(os.path.join(HERE, "scans_j1708.csv"), delimiter=",", skiprows=1)
angle, x, y = np.radians(d[:, 2]), d[:, 3:4] + PIX * np.arange(12), d[:, 4:]
w = 1 / np.sqrt(np.clip(y, 0, None) + 20 + (0.02 * y.max(1, keepdims=True)) ** 2)


def g(u):
    return np.interp(u, off, light, left=0, right=0)


def along(p):
    return p[0] * np.sin(angle) + p[1] * np.cos(angle)


centers = np.zeros(len(y))
for j in range(len(y)):
    best = np.inf
    for m in x[j][np.argmax(y[j])] + np.arange(-250, 251, 10.0):
        X = np.c_[0.58 * g(x[j] - m - along(A)[j]) + 0.42 * g(x[j] - m - along(B)[j]), np.ones(12)] * w[j][:, None]
        q = ((y[j] * w[j] - X @ np.linalg.lstsq(X, y[j] * w[j], rcond=None)[0]) ** 2).sum()
        if q < best:
            best, centers[j] = q, m


def extra(p):
    """Flux at offset p after removing both main images, background and a small shift in every scan."""
    out = []
    pa, pb, pc = along(A), along(B), along(p)
    for j in range(len(y)):
        z = x[j] - centers[j]
        t = g(z - pc[j])
        if t.max() < 0.3 * g(0.0):
            continue
        main = lambda s: 0.58 * g(z - pa[j] + s) + 0.42 * g(z - pb[j] + s)
        X = np.c_[g(z - pa[j]), g(z - pb[j]), np.ones(12), (main(3) - main(-3)) / 6] * w[j][:, None]
        U, sv, _ = np.linalg.svd(X, full_matrices=False)
        U = U[:, sv > 1e-3 * sv[0]]
        v = y[j] * w[j]
        total = np.linalg.lstsq(X, v, rcond=None)[0][:2].sum()
        r = v - U @ (U.T @ v)
        s = t * w[j]
        s = s - U @ (U.T @ s)
        if s @ s < 0.02 * ((t * w[j]) @ (t * w[j])):
            continue
        out.append((s @ r, s @ s, r @ r, total))
    out = np.array(out)
    out = out[out[:, 2] < np.percentile(out[:, 2], 90)]
    rng = np.random.default_rng(0)
    boot = [out[k, 0].sum() / out[k, 1].sum() for k in rng.integers(0, len(out), (300, len(out)))]
    return len(out), out[:, 0].sum() / out[:, 1].sum(), np.std(boot), np.average(out[:, 3], weights=out[:, 1])


for name, p in (("third image C", C), ("fourth image D", D), ("control, C mirrored", -C), ("control, C turned left", np.array([460, 282])), ("control, C turned right", np.array([-460, -282])), ("control, D mirrored", -D)):
    n, flux, err, total = extra(p)
    print(f"{name:24s} {n} strips, flux {flux:4.0f} +- {err:.0f}, {100 * flux / total:5.1f} percent of A+B")

P = np.array([A, B, C, D]) / 1000
ERR = np.array([2, 2, 4, 5]) / 1000


def source(p, X):
    """Isothermal ellipsoid: where a light ray seen at X comes from."""
    c, s = np.cos(p[4]), np.sin(p[4])
    dx, dy = X[:, 0] - p[0], X[:, 1] - p[1]
    u, v, q = c * dx + s * dy, -s * dx + c * dy, p[3]
    f = np.sqrt(1 - q * q)
    psi = np.sqrt(q * q * u * u + v * v + 1e-12)
    k = p[2] * np.sqrt(q) / f
    a, b = k * np.arctan(f * u / psi), k * np.arctanh(f * v / psi)
    return X - np.c_[c * a - s * b, s * a + c * b]


def matrix(p):
    h = 1e-5
    return np.stack([(source(p, P + h * np.array(e)) - source(p, P - h * np.array(e))) / (2 * h) for e in ((1, 0), (0, 1))], 2)


def miss(p):
    r = np.linalg.solve(matrix(p), (p[5:7] - source(p, P))[..., None])[..., 0]
    return np.clip(np.nan_to_num(r / ERR[:, None], nan=1e3), -1e4, 1e4).ravel()


rng, fits = np.random.default_rng(1), []
low, high = [-1, -1, 0.1, 0.2, -4, -1, -1], [1, 1, 1, 0.999, 7, 1, 1]
for _ in range(120):
    start = rng.uniform([0, -0.4, 0.25, 0.4, 0, 0.1, -0.3], [0.6, 0.2, 0.5, 0.95, np.pi, 0.5, 0.1])
    try:
        fits.append(least_squares(miss, start, bounds=(low, high), max_nfev=150))
    except (ValueError, np.linalg.LinAlgError):
        pass
fit = min(fits, key=lambda r: r.cost)
mu = np.abs(1 / np.linalg.det(matrix(fit.x)))
print(f"lens model: chi2 {2 * fit.cost:.1f} for 1 degree of freedom, Einstein radius {1000 * fit.x[2]:.0f} mas, axis ratio {fit.x[3]:.2f}, center {1000 * fit.x[0]:.0f} mas east {1000 * fit.x[1]:.0f} mas north")
print("brightness of A, B, C, D relative to A+B: model", np.round(mu / mu[:2].sum(), 3), "measured", SHARE)
