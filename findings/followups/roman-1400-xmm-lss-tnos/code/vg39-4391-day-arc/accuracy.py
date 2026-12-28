"""Cross-check the fixed-step directions against a separate adaptive integration."""

import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from dynamics import base, T, bodies, mu, eph, sec, norm, unit, pred


def run(name):
    z = (
        pd.read_csv(base / "final_stats.csv", float_precision="round_trip")
        .iloc[0][["x", "y", "z", "vx", "vy", "vz"]]
        .to_numpy(dtype=float)
    )
    observations = pd.concat(
        [
            pd.read_csv(base / (name + "_chips.csv")),
            pd.read_csv(base / "astrometry.csv"),
        ]
    )
    t = observations.tdb.values
    ob = observations[["ox", "oy", "oz"]].values
    grid = CubicSpline(eph.tdb.to_numpy(), bodies, axis=0)

    def force(s, u):
        d = grid(s) - u[:3]
        return np.r_[u[3:], (d * mu[:, None] / norm(d)[:, None] ** 3).sum(0)]

    backward = solve_ivp(
        force,
        (T, min(t) - 2),
        z,
        method="DOP853",
        max_step=4.0,
        rtol=1e-12,
        atol=2e-14,
        dense_output=True,
    )
    forward = solve_ivp(
        force,
        (T, max(T + 1, max(t) + 2)),
        z,
        method="DOP853",
        max_step=4.0,
        rtol=1e-12,
        atol=2e-14,
        dense_output=True,
    )
    assert backward.success and forward.success
    te = t.copy()
    for j in range(5):
        pos = np.empty_like(ob)
        for s, where in [(backward, te <= T), (forward, te > T)]:
            if np.any(where):
                pos[where] = s.sol(te[where])[:3].T
        delta = pos - ob
        te = t - norm(delta) / 173.14463267
    sep = norm(pred(z, t, ob) - unit(delta)) * sec
    print(
        name,
        "propagation discrepancy, arcsec, median and max",
        np.median(sep),
        np.max(sep),
        flush=True,
    )
    assert np.max(sep) < 0.002


if __name__ == "__main__":
    run("final")
