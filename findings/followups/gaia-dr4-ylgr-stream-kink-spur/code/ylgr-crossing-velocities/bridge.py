"""Exploratory sensitivity to hiding all stars in the suspected longitude band."""

import argparse
import numpy as np
import pandas as pd
from geometry import ROOT as D, read
from motion import Field, Projected, Spatial, bf, Flexible, Shape, model, se


def raw():
    d = pd.concat(
        [
            pd.read_csv(D / f"{name}.csv").assign(half=j)
            for j, name in enumerate(["even", "odd"])
        ],
        ignore_index=True,
    )
    return d[(abs(d.dy) < 1.6)].copy().reset_index(drop=True)


def setup(a, z):
    f = Field(a)
    fp = f.fit()
    q = Projected(a, f.evaluate(fp))
    p = q.fit()
    zn = Projected(z, Field(z).evaluate(fp))
    a = a.assign(wt=q.calc(p, "wt"))
    s, b = bf(a)
    _, c = bf(z, s)
    return a, q, zn, p, Spatial(q, p, b), Spatial(zn, p, c)


def test(d, lo=-5.0, hi=3.0, scope="all", kind="omit", verbose=False):
    mask = (d.x >= lo) & (d.x <= hi)
    if scope == "new":
        d = d[(d.published == 0) & (d.sdss == 0)].copy()
        mask = mask.loc[d.index]
    if kind == "omit":
        train = d[~mask]
        target = d[mask]
    elif kind == "half":
        train = d[d.half == 0]
        target = d[mask & (d.half == 1)]
    elif kind == "swap":
        train = d[d.half == 1]
        target = d[mask & (d.half == 0)]
    elif kind == "evenomit":
        train = d[(d.half == 0) & ~mask]
        target = d[mask & (d.half == 1)]
    a = train.copy().reset_index(drop=True)
    z = target.copy().reset_index(drop=True)
    a, q, h, p, st, sv = setup(a, z)
    if verbose:
        print(
            "n",
            len(a),
            len(z),
            "k",
            round(p[q.kidx], 4),
            "probability",
            a.wt.sum().round(2),
            flush=True,
        )
    fits = {}
    gates = {}
    for name in ["smooth", "step", "2", "3"]:
        if name in ["smooth", "step"]:
            shape = Flexible(a, name == "step").fit()
        else:
            sub = a[a.wt > 0.01]
            m = Shape(int(name)).design(sub)
            r = m.fit(8)
            shape = r.x
        prior = st.fit(model(a, name, shape))
        score = sv.eval(model(z, name, shape), prior, "score")
        z[name] = score
        fits[name] = shape
        gates[name] = prior
        if verbose:
            print(name, score.sum().round(2), shape.round(3), flush=True)
    out = []
    for x, y in [
        ("step", "smooth"),
        ("3", "step"),
        ("3", "smooth"),
        ("2", "step"),
        ("2", "smooth"),
        ("3", "2"),
    ]:
        diff = z[x] - z[y]
        err = se(z, diff)
        out.append(
            dict(
                scope=scope,
                test=kind,
                left=lo,
                right=hi,
                ntrain=len(a),
                ntest=len(z),
                k=p[q.kidx],
                first=x,
                second=y,
                gain=diff.sum(),
                sky=err["sky"][1],
                lon=err["longitude"][1],
                tags=err["longitude"][0],
            )
        )
    return pd.DataFrame(out), fits, z


def run(complete):
    d = raw()
    table = read("bridge")
    for scope in ["all", "new"]:
        for kind in (["omit", "half", "swap", "evenomit"] if complete else ["omit"]):
            for off in [0.0, -0.524, 0.524] if kind == "omit" else [0.0]:
                q, f, z = test(d, -5 + off, 3 + off, scope, kind)
                t = table[
                    (table.scope == scope)
                    & (table.test == kind)
                    & (np.abs(table.left + 5 - off) < 1.0e-6)
                ]
                assert np.array_equal(t[["first", "second"]], q[["first", "second"]])
                diff = max(abs(t.gain.to_numpy() - q.gain.to_numpy()))
                row = q.iloc[1]
                # L-BFGS convergence and small numerical changes in local optima can affect scores.
                print(
                    scope,
                    kind,
                    off,
                    "n",
                    row.ntest,
                    "3 versus step",
                    round(row.gain, 2),
                    "longitude SE",
                    round(row.lon, 2),
                    "largest absolute difference from reference scores",
                    round(diff, 3),
                    flush=True,
                )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--complete", action="store_true")
    args = parser.parse_args()
    run(args.complete)
