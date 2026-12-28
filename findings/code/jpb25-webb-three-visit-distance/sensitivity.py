"""Profile radial distance and vary the assumptions on registration and velocity."""

import numpy as np, pandas as pd
from scipy.linalg import block_diag
from scipy.optimize import minimize_scalar
from geometry import BASE, read, Arc, elem
from intervals import VAR, jac


def distance(v, vr=0.0):
    a = Arc(v)

    def obj(r):
        return a.pair(r, vr)[0]["dr"] ** 2

    o = minimize_scalar(
        obj, bounds=(36, 60), method="bounded", options={"xatol": 1.0e-7}
    )
    diag, b = a.pair(o.x, vr)
    r, w = a.state(b, o.x, vr)
    from geometry import mu

    e = np.linalg.norm(np.cross(w, np.cross(r, w)) / mu - r / o.x)
    return dict(vr=vr, R=o.x, miss=diag["dr"], inc=diag["inc"], vesc=diag["vesc"], e=e)


def variants():
    v = pd.read_csv(BASE / "visits.csv")
    return pd.DataFrame(
        [
            dict(method=m, **distance(q, vr))
            for m, q in v.groupby("variant")
            for vr in [-0.0025, 0.0, 0.0025]
        ]
    )


def grid():
    a = Arc(read())
    rows = []
    for R in [45.0174, 54.7, 75, 120, 180, 279.4]:
        for vr in np.arange(-80, 81) * 0.00005:
            z, b = a.pair(R, vr)
            rows.append([R, vr, z["dr"], z["vesc"]])
    return pd.DataFrame(rows, columns=["R", "vr", "dr", "vesc"])


def rates():
    v = read()
    a = Arc(v)
    p, b = a.pair(45.0174)
    off, pred = a.predict(b, 45.0174)
    measured = v[["ve", "vn"]].to_numpy()
    se = v[["sve", "svn"]].to_numpy()
    rows = []
    for i, visit in enumerate("ABC"):
        for j, axis in enumerate(["east", "north"]):
            delta = measured[i, j] - pred[i, j]
            rows.append(
                dict(
                    visit=visit,
                    axis=axis,
                    measured=measured[i, j],
                    sigma=se[i, j],
                    predicted=pred[i, j],
                    delta=delta,
                    formal_ratio=delta / se[i, j],
                    mas_per_12min=delta * 200,
                )
            )
    return pd.DataFrame(rows)


def profile(v, sel=(0, 2), floor=0.0038, rate_floor=0.0):
    """Diagnostic, not the discovery team's likelihood. Fix line-of-sight velocity."""
    a = Arc(v)
    measure = v[["ve", "vn"]].to_numpy()
    mat = block_diag(*[VAR[i] for i in sel]) + np.diag(
        [floor**2] * 2 + [rate_floor**2] * 2
        if len(sel) == 1
        else ([floor**2] * 2 + [rate_floor**2] * 2) * len(sel)
    )
    L = np.linalg.inv(np.linalg.cholesky(mat))

    def evaluate(R):
        _, z0 = a.pair(R, 0.0, (sel[0], sel[-1]), "line")

        def f(z):
            pos, w = a.predict(z, R, 0.0, "line")
            return L @ np.c_[pos, w - measure][list(sel)].ravel()

        J = jac(f, z0, np.full(4, 0.0001))
        z = z0 - np.linalg.lstsq(J, f(z0), rcond=None)[0]
        e = f(z)
        return e @ e

    fit = minimize_scalar(
        evaluate, bounds=(36.0, 300.0), method="bounded", options={"xatol": 0.001}
    )
    return dict(
        visits="".join("ABC"[i] for i in sel),
        floor=floor,
        rate_floor=rate_floor,
        best=fit.x,
        chi2=fit.fun,
        dof=4 * len(sel) - 5,
        at45=evaluate(45.0174),
        at54=evaluate(54.7),
        at279=evaluate(279.4),
    )


def profiles():
    return pd.DataFrame(
        [
            profile(read(), sel, 0.0038, err)
            for sel in [(0, 2), (0, 1, 2)]
            for err in [0.0, 0.025, 0.05]
        ]
    )


if __name__ == "__main__":
    print(variants().round(5).to_string(index=False))
    print(rates().round(5).to_string(index=False))
    print(profiles().round(4).to_string(index=False))
