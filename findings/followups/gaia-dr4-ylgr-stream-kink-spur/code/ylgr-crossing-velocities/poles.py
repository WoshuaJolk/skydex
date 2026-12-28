"""A distance-grid bound on the separation of the pair's Galactocentric orbital poles.
The axial angular momentum constraint is a hypothesis, not a distance measurement.
"""

import numpy as np, pandas as pd
from geometry import read, xyz, norm, tangent, Model, K
from dynamics import smooth
from scipy.optimize import brentq


def polynomial(t, m):
    x = t.x.to_numpy()
    y = t.y.to_numpy()
    e, b = tangent(x, y)
    n = xyz(x, y) @ m.R
    wave = (t.mux.to_numpy()[:, None] * e + t.muy.to_numpy()[:, None] * b) @ m.R * K
    v0 = m.vs + t.rv.to_numpy()[:, None] * n
    return np.stack(
        [
            np.cross(m.origin, v0),
            np.cross(m.origin, wave) + np.cross(n, v0),
            np.cross(n, wave),
        ],
        axis=1,
    )


def angular(p, d):
    """Polynomial coefficients are ordered by ascending power of distance."""
    x = np.asarray(d)[..., None]
    return p[..., 0, :] + x * (p[..., 1, :] + x * p[..., 2, :])


def solve(p, k):
    a = p[..., 2, 2]
    b = p[..., 1, 2]
    c = p[..., 0, 2] - k
    return (-b + np.sqrt(np.maximum(b * b - 4 * a * c, 0))) / (2 * a)


def theta(a, b):
    return np.rad2deg(np.arctan2(norm(np.cross(a, b)), (a * b).sum(axis=-1)))


def energy(z, m):
    p = z[..., :3]
    v = z[..., 3:]
    R2 = np.sum(p[..., :2] ** 2, axis=-1)
    Z = p[..., 2]
    a, b, md, c, mb, rc, q, vh = m.pot
    phi = -43009.1727 * (
        md / np.sqrt(R2 + (a + np.hypot(Z, b)) ** 2) + mb / (norm(p) + c)
    ) + 0.5 * vh * np.log(R2 + (Z / q) ** 2 + rc**2)
    return phi + 0.5 * norm(v) ** 2


def pair():
    d = read("stars")
    return d[d.tag.isin(["original_C", "original_A"])].reset_index(drop=True)


def exact(t, m):
    p = polynomial(t, m)

    def axis(d):
        c = angular(p[0], d)
        b = solve(p[1], c[2])
        a = angular(p[1], b)
        v = m.state(
            t.x.to_numpy(),
            t.y.to_numpy(),
            np.array([d, b]),
            t.mux.to_numpy(),
            t.muy.to_numpy(),
            t.rv.to_numpy(),
        )
        L = np.cross(v[:, :3], v[:, 3:])
        np.testing.assert_allclose(L, np.array([c, a]), atol=1.0e-6)
        return d, b, theta(c, a), c[2], float(np.diff(energy(v, m))[0])

    grid = np.linspace(5.0, 13.0, 41)
    vals = np.array([axis(c) for c in grid])
    roots = []
    for i in np.flatnonzero(vals[:-1, -1] * vals[1:, -1] < 0.0):
        r = brentq(lambda d: axis(d)[-1], grid[i], grid[i + 1])
        a = axis(r)
        if 5.0 <= a[1] <= 13.0:
            roots.append(a)
    return roots


def draw(t, n, rng, jitter, pm_floor):
    rr = []
    for j, q in t.iterrows():
        a = t.iloc[np.full(n, j)].copy().reset_index(drop=True)
        cov = np.array(
            [
                [q.errx**2 + pm_floor**2, q["cov"], 0.0],
                [q["cov"], q.erry**2 + pm_floor**2, 0.0],
                [0.0, 0.0, q.erv**2 + jitter**2],
            ]
        )
        a[["mux", "muy", "rv"]] += rng.normal(size=(n, 3)) @ np.linalg.cholesky(cov).T
        rr.append(a)
    return rr


def limits(P, Q, dd, dl, tolerances=(0, 100, 300)):
    a = angular(P[:, None], dd[None, :])
    w = a[..., 2]
    assert (
        min(P[:, 2, 2].min(), Q[:, 2, 2].min(), P[:, 1, 2].min(), Q[:, 1, 2].min()) > 0
    )
    best = np.full((len(P), len(tolerances)), np.inf)
    for dz in np.arange(-max(tolerances), max(tolerances) + dl * 0.1, dl):
        b = solve(Q[:, None], w - dz)
        ok = (b >= dd[0]) & (b <= dd[-1])
        phi = theta(a, angular(Q[:, None], b))
        y = np.min(np.where(ok, phi, np.inf), axis=1)
        for j, tol in enumerate(tolerances):
            if abs(dz) <= tol:
                best[:, j] = np.minimum(best[:, j], y)
    return best


def run(n=4096):
    t = pair()
    out = []
    rows = []
    for j in [0, 22, 47]:
        m = smooth(j)
        p = polynomial(t, m)
        for dr, dl in [(0.05, 25), (0.005, 5)]:
            y = limits(p[:1], p[1:], np.linspace(5.0, 13.0, int(8 / dr) + 1), dl)
            rows.append([j, dr, dl, *y[0]])
            print(
                "Case",
                j,
                "distance grid",
                dr,
                "Lz grid",
                dl,
                "minimum angle by tolerance",
                y[0].round(2),
                flush=True,
            )
        print(
            "Shared E and Lz solutions, D_C D_A angle Lz difference in E",
            np.round(exact(t, m), 4),
            flush=True,
        )
    m = smooth(0)
    for jitter, floor in [(0.0, 0.0), (10.0, 0.03), (25.0, 0.03)]:
        a, b = draw(t, n, np.random.default_rng(20261227), jitter, floor)
        A, B = polynomial(a, m), polynomial(b, m)
        pieces = [
            limits(A[i : i + 100], B[i : i + 100], np.linspace(5.0, 13.0, 161), 25)
            for i in range(0, n, 100)
        ]
        g = np.concatenate(pieces)
        for k, tol in enumerate([0, 100, 300]):
            vals = np.quantile(g[:, k], [0.025, 0.16, 0.50, 0.84, 0.975])
            frac = np.mean(g[:, k] < 3.0)
            row = [n, jitter, floor, tol, *vals, frac]
            print(
                "Extra velocity width",
                jitter,
                "Lz tolerance",
                tol,
                "quantiles",
                vals.round(2),
                "below 3 deg",
                round(frac, 3),
                flush=True,
            )
            out.append(row)
    return pd.DataFrame(
        out, columns="n jitter pm_floor deltaL q025 q16 median q84 q975 below3".split()
    ), pd.DataFrame(rows, columns="j gridD gridL exact within100 within300".split())


if __name__ == "__main__":
    o, s = run()
