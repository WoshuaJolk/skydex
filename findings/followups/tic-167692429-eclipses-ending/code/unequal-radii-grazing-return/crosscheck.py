"""Independent shape-only test for TIC 167692429 using TESS QLP SAP.

Usage: python crosscheck.py qlp.csv > crosscheck.csv
Append --quadratic for a curved local baseline instead of a line.
Inputs: prefiltered 10-minute SAP data from 13 windows about 0.8 d wide.
R_A is eclipsed in main, R_B in second. k = R_B/R_A.
Output: sum of squared residuals (sse) in QLP units squared and best
free event parameters. Divide summed SSE by summed n and take the square
root for a pooled RMS. background_flux is in original QLP units.

Quadratic limb darkening is profiled separately for every eclipse by
nonnegative least squares on three template intensities. The three are
1, mu^2 and 2 mu - mu^2. Their nonnegative cone spans every quadratic
profile that is nonnegative and nondecreasing with mu = cos(theta).
The uneclipsed flux of each background star is free. Even unphysical
dilution factors are allowed to favour the null. No Keplerian relation
between events, impact parameters or durations is used.
"""

import csv
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import least_squares, nnls
from numba import njit


def nodes(n):
    x, w = np.polynomial.legendre.leggauss(n)
    return (1 + np.sin(0.5 * np.pi * x)) / 2, w * (np.pi / 4) * np.cos(0.5 * np.pi * x)


U, W = nodes(24)
# Five-point Gauss-Legendre average over a ten-minute exposure.
E, F = np.polynomial.legendre.leggauss(5)
E *= 5.0 / 1440.0
F *= 0.5


@njit
def blocked(z, k):
    """Area, first and second mu moments divided by pi R_background^2.
    The common chord splits the occulted disk into a full cap and
    shorter vertical strips with exact integrals along each strip.
    """
    if z >= 1 + k:
        return 0.0, 0.0, 0.0
    if k >= 1 + z:
        return 1.0, 2.0 / 3.0, 0.5
    left = z - k
    if z + k <= 1:
        right = z + k
        B0 = B1 = B2 = 0.0
    else:
        right = min(1.0, max(-1.0, (z * z + 1 - k * k) / (2 * z)))
        theta = np.arccos(right)
        pr = right * np.sqrt(max(0.0, 1 - right * right))
        B0 = theta - pr
        B1 = np.pi / 6 * (1 - right) ** 2 * (2 + right)
        B2 = (3 * theta - pr * (5 - 2 * right * right)) / 6
    for i in range(len(U)):
        x = left + (right - left) * U[i]
        weight = (right - left) * W[i]
        d = max(0.0, (1 - x) * (1 + x))
        h2 = max(0.0, (k + x - z) * (k - x + z))
        h = np.sqrt(h2)
        rim = np.sqrt(max(0.0, d - h2))
        B0 += weight * 2 * h
        B1 += weight * (h * rim + d * np.arctan2(h, rim))
        B2 += weight * 2 * h * (d - h2 / 3)
    return B0 / np.pi, B1 / np.pi, B2 / np.pi


@njit
def templates(t, k, q):
    """Here k denotes the local ratio R_foreground/R_background."""
    b, duration, delay = q
    out = np.zeros((len(t), 3))
    for j in range(len(t)):
        for m in range(len(E)):
            x = (t[j] + E[m] - delay) / duration
            z = (1 + k) * np.sqrt(b * b + (1 - b * b) * x * x)
            a, g, c = blocked(z, k)
            out[j, 0] += F[m] * a
            out[j, 1] += F[m] * c
            out[j, 2] += F[m] * (2 * g - c)
    return out


def inputs(path):
    groups = {}
    with open(path) as fi:
        for r in csv.DictReader(fi):
            key = (float(r["mjd_mid"]), r["eclipse"], int(r["sector"]))
            groups.setdefault(key, []).append(
                (float(r["mjd_bary"]), float(r["sap_flux"]))
            )
    for (t0, kind, s), vals in sorted(groups.items()):
        assert kind in ("main", "second")
        if len(vals) < 100:
            continue
        t, y = np.array(vals).T
        yield t - t0, y, kind, t0, s


def event(t, y, k, kind, starts=(0.04, 0.3, 0.55), quad=False):
    # b is impact parameter divided by the sum of radii. Duration
    # is half of T14 in days. Times are relative to measured midpoints.
    # Eliminate free baseline coefficients by projecting both the data
    # and occultation model orthogonally to the fitted polynomial.
    Q = np.linalg.qr(np.vander(t, 3 if quad else 2))[0]
    yr = y - Q @ (Q.T @ y)
    radius = k if kind == "main" else 1 / k

    def solve(p):
        X = templates(t, radius, p)
        X -= Q @ (Q.T @ X)
        coeff, _ = nnls(X, -yr)
        return yr + X @ coeff, coeff

    best = None
    for b in starts:
        seed = (b, 0.18 if kind == "main" else 0.25, 0.0)
        res = least_squares(
            lambda v: solve(v)[0],
            seed,
            bounds=([0.0, 0.075, -0.026], [0.99, 0.39, 0.026]),
            x_scale=[0.2, 0.02, 0.001],
            ftol=1e-8,
            gtol=1e-9,
            max_nfev=65,
        )
        if best is None or res.cost < best.cost:
            best = res
    p = best.x
    dy, c = solve(p)
    # Recover I(mu)/I(1) = 1 - u1 (1-mu) - u2 (1-mu)^2.
    intensity = c[0] + c[1] + c[2]
    u1 = 2 * c[1] / intensity
    u2 = (c[2] - c[1]) / intensity
    return [float(dy @ dy), *p, float(c @ [1, 0.5, 5 / 6]), u1, u2]


def scan(folder, grid, starts=(0.04, 0.3, 0.55), quad=False):
    data = list(inputs(folder))
    assert len(data) == 13
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(
        "k,mjd,kind,sector,n,sse,b_fraction,half_width_days,dt_days,background_flux,u1,u2".split(
            ","
        )
    )
    for k in grid:
        for t, y, kind, t0, s in data:
            ans = event(t, y, k, kind, starts, quad)
            out.writerow([k, t0, kind, s, len(t), *ans])
            sys.stdout.flush()


GRID = [
    0.65,
    0.70,
    0.73,
    0.74,
    0.75,
    0.76,
    0.765,
    0.770,
    0.775,
    0.78,
    0.785,
    0.79,
    0.80,
    0.81,
    0.82,
    0.85,
    0.90,
]
GRID += [j / 100 for j in range(95, 106)]
GRID += [
    1.10,
    1.15,
    1.18,
    1.20,
    1.22,
    1.24,
    1.26,
    1.28,
    1.30,
    1.32,
    1.35,
    1.40,
    1.45,
    1.50,
    1.60,
]

if __name__ == "__main__":
    scan(
        Path(sys.argv[1]),
        GRID,
        starts=(0.015, 0.11, 0.25, 0.45, 0.70),
        quad="--quadratic" in sys.argv[2:],
    )
