"""Fixed-energy, fixed-angular-momentum check of the two planar indices.

Run python audit.py family.csv > reduced.csv. Only the launch parameters
are taken from family.csv. The return map is built independently in the
frame attached to the stellar axis. No rotation angle is needed, and there
is no subtraction of trivial unit eigenvalues. Time and axial symmetry
are eliminated by a surface of section and an angular momentum integral.
"""

import csv
import math
import sys

from numba import njit
import numpy as np
from scipy.integrate import solve_ivp

MU = 0.175379
ECC = 0.08912617510407744
EARTH = 1.96e-6
STEP = 1e-18  # Imaginary derivative step. The base state is real.
RTOL = 4e-14


@njit(cache=True)
def integrals(Y, p, h, B):
    # r, u = AB distance, radial speed. x,y give the third body's
    # displacement from the stellar barycentre along and across AB.
    # a,b are the derivatives of x,y in this co-rotating frame.
    A = 1 - B
    r, u, x, y, a, b = Y
    k = p / ((1 + p) * A * B)
    # Both integrals are divided by stellar reduced mass A*B.
    w = (h - k * (x * b - y * a)) / (r * r + k * (x * x + y * y))
    f = (x + B * r) ** 2 + y * y
    g = (x - A * r) ** 2 + y * y
    E = (
        (u * u + r * r * w * w) / 2
        - 1 / r
        + k
        * (
            ((a - w * y) ** 2 + (b + w * x) ** 2) / 2
            - (1 + p) * (A / f**0.5 + B / g**0.5)
        )
    )
    return E, w, f ** (-1.5), g ** (-1.5)


@njit(cache=True)
def rhs(t, Y, p, h, B):
    A = 1 - B
    r, u, x, y, a, b = Y
    _, w, F, G = integrals(Y, p, h, B)
    radial = r * w * w - 1 / (r * r) + p * ((x - A * r) * G - (x + B * r) * F)
    alpha = (p * y * (G - F) - 2 * u * w) / r
    da = (
        -(1 + p) * (A * (x + B * r) * F + B * (x - A * r) * G)
        + w * w * x
        + 2 * w * b
        + alpha * y
    )
    db = -(1 + p) * (A * F + B * G) * y + w * w * y - 2 * w * a - alpha * x
    return np.array((u, radial, a, b, da, db))


def start(m, X, L, e=ECC, B=MU):
    p = m * EARTH
    d = 1 - e
    v = math.sqrt((1 + e) / d)
    y0 = np.array((d, 0.0, d * X, 0.0, 0.0, v * L), dtype=complex)
    h = d * v + p / ((1 + p) * (1 - B) * B) * d * X * v * (X + L)
    return y0, p, h


def flow(y0, p, h, B, T, rtol=RTOL):
    finish = solve_ivp(
        rhs,
        [0, T],
        y0,
        args=(p, h, B),
        rtol=rtol,
        atol=rtol * 0.01,
        method="DOP853",
        t_eval=[T],
    )
    if not finish.success:
        raise ArithmeticError(finish.message)
    return finish.y[:, 0]


def check(m, X, L, T, e=ECC, B=MU, rtol=RTOL):
    y0, p, h = start(m, X, L, e, B)
    basis = np.eye(6)
    # On the u=0 section impose the energy constraint by adjusting r.
    grad = np.array(
        [integrals(y0 + 1j * STEP * unit, p, h, B)[0].imag / STEP for unit in basis]
    )
    if abs(grad[0]) < 1e-6:
        raise ArithmeticError("Singular energy chart")
    chart = basis[2:].copy()
    chart[:, 0] = -grad[2:] / grad[0]
    Tmat = []
    for tangent in chart:
        yt = flow(y0 + 1j * STEP * tangent, p, h, B, 2 * T, rtol)
        FT = rhs(0.0, yt.real, p, h, B)
        dy = yt.imag / STEP
        # Allow the section return time to vary so that delta u = 0.
        tangent = dy - FT * dy[1] / FT[1]
        Tmat.append(tangent[2:])
    M = np.array(Tmat).T
    eig = np.linalg.eigvals(M)
    # Each reciprocal eigenvalue pair yields one real index for these rows.
    k = eig + 1 / eig
    pairs = np.sort(k.real).reshape(2, 2)
    k1, k2 = pairs.mean(axis=1)[::-1]
    misfit = max(np.max(abs(k.imag)), np.max(np.ptp(pairs, axis=1)))
    closure = np.max(abs(yt.real - y0.real))
    det = np.linalg.det(M)
    if max(abs(det - 1), misfit, closure) > 1e-6:
        raise ArithmeticError("Return map check failed")
    return k1, k2, np.max(abs(eig)), closure, det, misfit


def rows(f):
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(
        [
            "m",
            "k1",
            "k2",
            "rho",
            "closure",
            "det",
            "pair_misfit",
            "delta_ias_k1",
            "delta_ias_k2",
        ]
    )
    with open(f, encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            m, X, L, T = [float(r[f]) for f in ["m", "x", "yd", "half_time"]]
            if m not in {0, 1, 75, 79.9, 79.94, 79.95, 80, 110}:
                continue
            s = check(m, X, L, T)
            writer.writerow(
                [m, *s, s[0] - float(r["ias_k1"]), s[1] - float(r["ias_k2"])]
            )


if __name__ == "__main__":
    rows(sys.argv[1])
