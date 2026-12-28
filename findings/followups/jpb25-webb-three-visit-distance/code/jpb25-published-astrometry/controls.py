"""Stress tests using the citation's ordinary three-epoch and two-epoch duplicate tracks."""

import numpy as np, pandas as pd
from calibrate import solve
from comparison import pub, pairs, tracks, extract
from geometry import BASE, Arc, elem
from scipy.linalg import block_diag


def duplicate(y):
    out = []
    for row in y[y.kind == "duplicate"].itertuples():
        q = pub.set_index("id").loc[row.ids.split()].reset_index()
        delta = np.diff(q.tdb.to_numpy())
        a = Arc(q)
        # Positions conditional on the orbit-level reference distance.
        result = a.pair(row.published)[0]
        r10, s10, _ = solve(q, 0.010)
        r30, s30, _ = solve(q, 0.030)
        out.append(
            dict(
                name=row.name,
                ids=row.ids,
                short_hours=24 * delta.min(),
                long_days=delta.max(),
                reference=row.published,
                miss_at_reference=result["dr"],
                r38=row.R,
                s38=row.sigma,
                pull38=row.pull,
                r10=r10,
                s10=s10,
                pull10=(r10 - row.published) / s10,
                r30=r30,
                s30=s30,
                pull30=(r30 - row.published) / s30,
            )
        )
    return pd.DataFrame(out)


def pairfit():
    out = []
    for name in ["JPB25", "JPB26"]:
        a = tracks(name)
        ar = Arc(a)
        V = extract(a)
        for s in [(0, 1), (0, 2), (1, 2)]:
            L = np.linalg.inv(np.linalg.cholesky(block_diag(*V[list(s)])))
            for row in pairs[pairs.orbit == name].itertuples():
                radius = row.dbary

                def obj(x):
                    pos, vel = ar.predict(x, radius, 0, "line")
                    return (
                        L
                        @ np.c_[pos, vel - a[["ve", "vn"]].to_numpy()][list(s)].ravel()
                    )

                ref, z = ar.pair(radius, 0, s, "line")
                h = np.array([0.0002] * 4)
                J = np.column_stack(
                    [(obj(z + v) - obj(z - v)) / (2 * d) for v, d in zip(np.diag(h), h)]
                )
                w = z + np.linalg.lstsq(J, -obj(z), rcond=None)[0]
                chi = obj(w) @ obj(w)
                el = elem(*ar.state(w, radius, kind="line"))
                out.append(
                    dict(
                        name=name,
                        sel=ref["pair"],
                        level=row.level,
                        R=row.dbary,
                        di_degrees=el[0] - row.inc,
                        de_min=el[1] - row.emin,
                        da_min=el[2] - row.amin,
                        chi2=chi,
                        release_abgChisq=row.abgChisq,
                    )
                )
    return pd.DataFrame(out)


if __name__ == "__main__":
    t = duplicate(pd.read_csv(BASE / "calibration.csv"))
    print(t.drop(columns="ids").round(4).to_string(index=False))
    pairfit().to_csv(BASE / "pairfit.csv", index=False)
    t.to_csv(BASE / "duplicate.csv", index=False)


def control_split(t):
    refs = pd.read_csv(BASE / "triplet-models.csv").set_index("orbit")
    tab = t[t.kind == "full"].copy()
    tab["primary"] = [
        set(r.ids.split()) == set(refs.loc[r.name, "ids"].split()[:3])
        for r in tab.itertuples()
    ]
    return tab.reset_index(drop=True)
