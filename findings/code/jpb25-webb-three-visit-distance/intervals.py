"""Propagation of centroid uncertainties and rounding in published JPB25 endpoint fingerprints."""

from geometry import Arc, BASE, read, norm, np, minimize_scalar
import json

VAR = np.array(json.loads((BASE / "covariance.json").read_text()))
from scipy.optimize import minimize, LinearConstraint


def perturb(t, v):
    d = t.copy()
    d.ra += v[:, 0] / (3600 * np.cos(np.deg2rad(d.de)))
    d.de += v[:, 1] / 3600.0
    return d


def jac(f, u, step):
    return np.column_stack(
        [(f(u + s) - f(u - s)) / (2 * h) for s, h in zip(np.diag(step), step)]
    )


def covariance(v, wcs=0.0038):
    out = []
    for i in range(3):
        c = VAR[i][:2, :2].copy()
        c += np.eye(2) * wcs**2
        out.append(c)
    return np.stack(out)


def fingerprint(v, sel, wcs=0.0038):
    target = np.array([3.3, 0.05, 57.6, 164.4, 0.08, 258.4])
    half = np.tile([0.05, 0.005, 0.05], 2)
    L = np.linalg.cholesky(covariance(v, wcs))

    def test(t):
        z = np.zeros((3, 2))
        z[list(sel)] = t[:4].reshape(2, 2)
        dx = np.einsum("ijk,ik->ij", L, z)
        a = Arc(perturb(v, dx))
        pairs = [
            a.pair(r + s * 0.05, 0.0, sel, "line")[0]
            for r, s in zip([54.7, 279.4], t[4:])
        ]
        return np.array([p[k] for p in pairs for k in ["inc", "e", "a"]])

    zero = np.zeros(6)
    base = test(zero)
    J = jac(test, zero, np.r_[np.ones(4) * 0.15, 0.1, 0.1])
    cov = J[:, :4] @ J[:, :4].T
    e = np.sqrt(np.diag(cov))
    print(
        "pair",
        sel,
        "base",
        base.round(6),
        "errors",
        e.round(6),
        "max z per entry (linear)",
        np.round(
            np.maximum(abs(target - base) - half - abs(J[:, 4:]).sum(1), 0.0) / e, 1
        ),
    )
    if sel != (0, 2):
        return
    M = J / half[:, None]
    bias = (base - target) / half

    def solve(x):
        return np.dot(x[:4], x[:4]) + 0.0001 * (x[4:] @ x[4:])

    o = minimize(
        solve,
        zero,
        constraints=[LinearConstraint(M, -0.988 - bias, 0.988 - bias)],
        bounds=[(None, None)] * 4 + [(-0.985, 0.985)] * 2,
        method="SLSQP",
        tol=1e-11,
    )
    val = test(o.x)
    print(
        "fit rounding",
        o.success,
        "wcs",
        wcs,
        "sigma norm",
        round(norm(o.x[:4]), 3),
        "Rminmax",
        np.array([54.7, 279.4]) + o.x[4:] * 0.05,
        "pos",
        np.einsum("ijk,ik->ij", L[[0, 2]], o.x[:4].reshape(2, 2)).round(6),
    )
    print(
        "fingerprint", val.round(6), "round check", np.round((val - target) / half, 4)
    )


def curvature(v, wcs):
    L = np.linalg.cholesky(covariance(v, wcs))

    def test(t):
        dx = np.einsum("ijk,ik->ij", L, t.reshape(3, 2))
        tab = perturb(v, dx)
        a = Arc(tab)

        def f(R):
            row, _ = a.pair(R, 0.0, (0, 2))
            return row["dr"] ** 2

        fit = minimize_scalar(
            f, bounds=(40.0, 51.0), method="bounded", options={"xatol": 1e-7}
        )
        return np.array(
            [fit.x] + [a.pair(r, 0.0, (0, 2))[0]["dr"] for r in [54.7, 279.4]]
        )

    base = test(np.zeros(6))
    J = jac(test, np.zeros(6), np.ones(6) * 0.1)
    s = np.sqrt(np.diag(J @ J.T))
    return base, s


if __name__ == "__main__":
    t = read()
    for k in [(0, 1), (1, 2), (0, 2)]:
        fingerprint(t, k)
    for w in [0.0038, 0.010, 0.030]:
        print(w, curvature(t, w))
