from compact import load_chips, seed

"""Reproduce the fit of all pre-test data and the all-data fit, or every sensitivity variant."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from dynamics import T, mu, base, eph, axes, norm, unit, bodies, pred, sec
from sensitivity import solve

columns = ["x", "y", "z", "vx", "vy", "vz"]


def heliocentric(states):
    """Match the published JPL solution's frame and epoch, MJD 61200 TDB."""
    grid = CubicSpline(eph.tdb.to_numpy(), bodies, axis=0)

    def force(t, z):
        u = z.reshape((-1, 6))
        dr = grid(t)[None] - u[:, None, :3]
        acc = (dr * mu[None, :, None] / norm(dr)[:, :, None] ** 3).sum(1)
        return np.c_[u[:, 3:], acc].ravel()

    sol = solve_ivp(
        force, (T, 61200.0), states.ravel(), method="DOP853", atol=1e-14, rtol=1e-12
    )
    assert sol.success
    s = sol.y[:, -1].reshape((-1, 6)) - np.loadtxt(
        base / "sun_61200.csv", delimiter=","
    )
    r = norm(s[:, :3])
    h = np.cross(s[:, :3], s[:, 3:])
    a = 1 / (2 / r - norm(s[:, 3:]) ** 2 / mu[0])
    e = np.sqrt(1.0 - norm(h) ** 2 / (a * mu[0]))
    inc = np.rad2deg(np.arccos(unit(h) @ axes(270.0, 66.56071)[0]))
    return pd.DataFrame(dict(mjd=61200.0, r=r, a=a, q=a * (1.0 - e), e=e, i=inc))


def run(tag, full=False):
    q = pd.read_csv(base / (tag + "_chips.csv"), float_precision="round_trip")
    arrays = load_chips()
    state = seed()
    data = pd.read_csv(base / "astrometry.csv", float_precision="round_trip")
    stats = pd.read_csv(base / (tag + "_stats.csv"), float_precision="round_trip")
    for j, row in enumerate(stats.itertuples(index=False)):
        if j and not full:
            break
        result, z, basis = solve(
            q, arrays["im"], arrays["psf"], arrays["J"], data, state, row.tag
        )
        assert result["frames"] == row.frames
        np.testing.assert_allclose(
            [result["a"], result["q"]], [row.a, row.q], rtol=0.0, atol=0.0003
        )
        if not j:
            heli = heliocentric(z[None])
            print(
                tag,
                "Heliocentric a, q, i at MJD 61200 TDB",
                heli[["a", "q", "i"]].round(6).values[0],
            )
            expected = pd.read_csv(base / (tag + "_heliocentric.csv"))
            np.testing.assert_allclose(
                heli[["a", "q", "i"]].values[0],
                expected[["a", "q", "i"]].values[0],
                rtol=0.0,
                atol=0.0003,
            )
    print(tag, "orbit replay passed")


if __name__ == "__main__":
    for name in ["pilot", "final"]:
        if (base / (name + "_stats.csv")).exists():
            run(name, "--full" in sys.argv)
