"""Offline replay of the JPB25 candidate remeasurement, from reduced data."""

import numpy as np
import pandas as pd
from geometry import read, BASE, chord, Arc
from intervals import curvature, fingerprint
import selection, photometry, sensitivity, motion


def table(name, x, tol=1.0e-5):
    y = pd.read_csv(BASE / (name + ".csv"))
    assert x.shape == y.shape
    for k in x.columns:
        if x[k].dtype.kind == "O":
            assert all(x[k] == y[k]), k
        else:
            assert np.allclose(x[k], y[k], atol=tol, rtol=tol, equal_nan=True), (
                name,
                k,
            )
    return x


def january():
    j = pd.read_csv(BASE / "jan-fixed.csv")
    v = j["info"].sum() / np.sqrt(j.w.sum())
    print("24 Jan 2023 separately, fixed prediction S/N", round(v, 3))
    assert -2.20 < v < -2.17
    for t in pd.read_csv(BASE / "jan-check.csv").itertuples():
        controls = pd.read_csv(BASE / ("jan-control-" + str(t.sign) + ".csv"))
        assert abs(controls.submax.iloc[0] - t.peak) < 0.00001
        w = controls.iloc[1:]
        assert w.subok.sum() == t.N
        assert (w.subok & (w.submax >= t.peak)).sum() == t.exceeded
        assert (w.subok & (w.submin <= -t.peak)).sum() == t.negative
        print(
            "Test",
            t.sign,
            "peak nJy",
            round(t.peak, 2),
            "positive/negative controls and total",
            t.exceeded,
            t.negative,
            t.N,
        )


def run():
    v = read()
    print("Acquisition on reduced dither pairs")
    table("shifts", selection.check())
    x = table("locus", photometry.check(), tol=0.001)
    trial = x[x.R > 54.699]
    assert len(trial) == 125 and trial.snr.max() < 1.57
    assert np.allclose(np.round(v.tdb - 59974, 3), [-0.494, 5.131, 5.595])
    R, y, u = chord(v, verbose=False)
    print("Straight-line residual in arcsec, unaccelerated range in au", y, R)
    print(
        "Time span in days, B to C in hours",
        v.tdb.iloc[2] - v.tdb.iloc[0],
        24 * (v.tdb.iloc[2] - v.tdb.iloc[1]),
    )
    for floor in [0.0038, 0.01, 0.03]:
        result, err = curvature(v, floor)
        print(
            "Registration per axis in mas",
            floor * 1000,
            "R, miss at both endpoints",
            result,
            "standard errors",
            err,
        )
        assert abs(result[0] - 45.0174) < 0.0002
        if floor == 0.0038:
            assert abs(err[0] - 0.16785) < 0.001
    for s in [(0, 1), (1, 2), (0, 2)]:
        fingerprint(v, s)
    for fn in [
        sensitivity.profiles,
        sensitivity.rates,
        sensitivity.variants,
        sensitivity.grid,
    ]:
        q = table(fn.__name__, fn())
        if fn == sensitivity.grid:
            stats = q[q.vesc < 1].groupby("R").dr.agg(["min", "max"])
            print("Bound radial speed grid. Miss at B in arcsec")
            print(stats)
            assert stats.loc[54.7, "min"] > 0.32
        elif fn == sensitivity.variants:
            print("Distance alternatives, minimum and maximum", q.R.min(), q.R.max())
        else:
            print(q.round(4).to_string(index=False))
    tracks = motion.alternatives()
    print("Motion controls", tracks.round(3).to_string(index=False))
    static = tracks.loc[tracks.sign == 0, "delta"].to_numpy()
    assert abs(static[0]) < 2 and static[1] > 45 and static[2] > 15
    january()
    print("Offline checks passed. The assignment to JPB25 remains conditional.")


if __name__ == "__main__":
    run()
