"""Test public three-track curvature against orbit fits with complete or duplicate tracks."""

import numpy as np, pandas as pd
from geometry import Arc, read, frame, chord, norm, sec, ephemeris, BASE, mu, elem
from scipy.linalg import block_diag
from scipy.optimize import least_squares, minimize_scalar
from itertools import combinations
from pathlib import Path


def extract(a):
    # Linearized transformation of published gnomonic u,v and rates
    xy = frame(209.4, -10.87)
    out = []
    for q in a.itertuples(index=False):
        J = (
            frame(q.ra, q.de)[1:]
            @ xy[1:].T
            / np.linalg.norm([1.0, q.u / sec, q.v / sec])
        )
        C = np.array(
            [
                [getattr(q, f"cov{min(j,k)}{max(j,k)}") for k in range(4)]
                for j in range(4)
            ]
        )
        H = np.zeros((4, 4))
        H[:2, :2] = J
        H[2:, 2:] = J / 24.0
        out.append(H @ C @ H.T)
    return np.array(out)


def solve(a, floor=0.0038, rate=False, rf=0, vr=0, Rfix=None, V=None, ret=False):
    arc = Arc(a)
    r0 = chord(a, False)[0] if Rfix is None else Rfix
    b = arc.pair(r0, vr, (0, 2))[1]
    if V is None:
        V = extract(a)
    cols = 4 if rate else 2
    V = V + np.diag([floor**2] * 2 + [rf**2] * 2)
    L = np.linalg.inv(np.linalg.cholesky(block_diag(*(z[:cols, :cols] for z in V))))
    vm = a[["ve", "vn"]].to_numpy()

    def radius(x):
        return x[4] if Rfix is None else Rfix

    def residual(x):
        off, v = arc.predict(x[:4], radius(x), vr)
        return L @ np.c_[off, v - vm][:, :cols].ravel()

    def jac(x):
        step = np.array([0.0005] * 4 + [0.00005])[: len(x)]
        return np.stack(
            [
                (residual(x + h) - residual(x - h)) / (2 * s)
                for h, s in zip(np.diag(step), step)
            ],
            1,
        )

    fit = least_squares(
        residual,
        np.r_[b, r0] if Rfix is None else b,
        jac=jac,
        ftol=1e-10,
        xtol=1e-11,
        x_scale="jac",
        max_nfev=15,
    )
    sig = np.sqrt(np.linalg.inv(fit.jac.T @ fit.jac)[-1, -1]) if Rfix is None else 0.0
    retvals = (radius(fit.x), sig, fit.fun @ fit.fun)
    if ret:
        off, v = arc.predict(fit.x[:4], radius(fit.x), vr)
        return retvals, off, v - vm, elem(*arc.state(fit.x[:4], radius(fit.x), vr))
    return retvals


def collect():
    d = pd.read_csv(BASE / "published-tracks.csv")
    orbital = pd.read_csv(BASE / "triplet-models.csv").set_index("orbit")
    rows = []
    for obj, q in d.groupby("orbit"):
        if len(q) < 3:
            continue
        q = q.sort_values("tdb")
        for subset in combinations(range(len(q)), 3):
            a = q.iloc[list(subset)].copy()
            T = a.tdb.to_numpy() - 59974.0
            epochs = np.digitize(T, [-2, 2])
            kind = (
                "target"
                if obj in ["JPB25", "JPB26"]
                else "duplicate" if len(set(epochs)) == 2 else "full"
            )
            r, s, c = solve(a)
            true = orbital.loc[obj, "distance"] if obj in orbital.index else np.nan
            row = dict(
                name=obj,
                kind=kind,
                ids=" ".join(a.id),
                R=r,
                sigma=s,
                chi2=c,
                published=true,
                error=r - true,
                pull=(r - true) / s,
            )
            for extra in [0, 0.025]:
                rr, sig, chi = solve(a, rate=True, rf=extra)
                row.update(
                    {
                        ("rate" if extra == 0 else "inflate") + k: v
                        for k, v in zip(["R", "S", "Chi2"], [rr, sig, chi])
                    }
                )
            rows.append(row)
    y = pd.DataFrame(rows)
    print(
        y[
            [
                "name",
                "kind",
                "R",
                "sigma",
                "chi2",
                "published",
                "error",
                "pull",
                "rateR",
                "rateChi2",
                "inflateChi2",
            ]
        ]
        .round(4)
        .to_string(index=False)
    )
    for kind in ["full", "duplicate"]:
        x = y[y.kind == kind]
        print(
            kind,
            len(x),
            np.nanmedian(abs(x.error)),
            x.error.abs().max(),
            x.pull.abs().max(),
            np.median(x.rateChi2),
            x.rateChi2.max(),
            sum(x.rateChi2 > 35),
        )
    return y


if __name__ == "__main__":
    collect().to_csv(BASE / "calibration.csv", index=False)
