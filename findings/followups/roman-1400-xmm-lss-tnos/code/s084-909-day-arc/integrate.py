"""Optional independent DOP853 orbit propagation check against DE440s."""

from dynamics import *
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicHermiteSpline
from jplephem.spk import SPK
import sys


def force(z, d):
    t = d.tdb.to_numpy()
    ob = d[["ox", "oy", "oz"]].values
    h, e, n = axes(d.ra.values, d.de.values)
    lin = np.arange(t.min() - 10, T + 2, 0.5)
    bodies = []
    for body in (10, 1, 2, 3, 4, 5, 6, 7, 8):
        pos, vel = eph[0, body].compute_and_differentiate(lin + 2400000.5)
        bodies.append((pos.T / au, vel.T / au))
    spl = CubicHermiteSpline(
        lin,
        np.stack([x for x, y in bodies], axis=1),
        np.stack([y for x, y in bodies], axis=1),
    )

    def rhs(t, x):
        v = spl(t) - x[:3]
        return np.r_[x[3:], np.sum(v * (mu / norm(v) ** 3)[:, None], axis=0)]

    ans = solve_ivp(
        rhs,
        [T, t.min() - 2],
        z,
        method="DOP853",
        rtol=2.0e-13,
        atol=1.0e-15,
        max_step=5.0,
        dense_output=True,
    )
    assert ans.success
    ts = t.copy()
    for j in range(6):
        vec = ans.sol(ts)[:3].T - ob
        if not j:
            instant = unit(vec)
        ts = t - norm(vec) / 173.14463267424
    check = unit(vec)
    numerical = norm(tangent(directions(z, d) - check, e, n)) * 1.0e3
    delay = norm(tangent(instant - check, e, n)) * 1.0e3
    print(
        "DOP853 max disagreement (mas)",
        numerical.max(),
        "omitting light time (mas)",
        np.round([delay.min(), delay.max()], 3),
        flush=True,
    )
    return pd.DataFrame(dict(label=d.label, offset_mas=numerical, no_delay_mas=delay))


if __name__ == "__main__":
    eph = SPK.open(sys.argv[1])
    z, _, d = fitall()
    result = force(z, d)
    assert result.offset_mas.max() < 0.001
    result.to_csv("integration.csv", index=False)
