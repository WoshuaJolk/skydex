"""Independent geocentric acquisition predictions, with an uncertainty comparison."""

from pathlib import Path
from jplephem.spk import SPK
from dynamics import *
import dynamics
import sys


def main(path):
    eph = SPK.open(path)
    record = pd.read_csv(base / "models.csv").iloc[-1]
    z, B, obs = fitall()
    d = pd.read_csv(base / "acquisition.csv")
    a = pd.read_csv(base / (record.model + "-sensitivity.csv"))
    v = pd.read_csv(base / "alternative.csv")
    cases = np.r_[
        a["sx sy sz vx vy vz".split()].values, v["x y z vx vy vz".split()].values
    ]
    c = a[a.tag.str.startswith("omit_")]["sx sy sz vx vy vz".split()].values
    cov = np.cov(c, rowvar=False) * (len(c) - 1.0) ** 2 / len(c)
    E, q = np.linalg.eigh(cov)
    B2 = q @ np.diag(np.sqrt(np.maximum(E, 0.0)))
    times = d.tdb.values
    dynamics.last = int(np.ceil((np.max(times) - T) / step)) + 2
    dates = T + np.arange(2 * first, 2 * dynamics.last + 1) * step / 2
    dynamics.bodies = np.stack(
        [
            eph[0, i].compute(dates + 2400000.5).T / au
            for i in [10, 1, 2, 3, 4, 5, 6, 7, 8]
        ],
        axis=1,
    )

    def observer(t):
        return (
            eph[0, 3].compute(t + 2400000.5) + eph[3, 399].compute(t + 2400000.5)
        ).T / au

    ob = observer(times)
    u = pred(z, times, ob)
    ra, de = ang(u)
    _, e, n = axes(ra, de)
    rn = times + 0.5 / 24
    rp = times - 0.5 / 24
    rate = tangent(pred(z, rn, observer(rn)) - pred(z, rp, observer(rp)), e, n)

    def projected(B):
        F = np.stack(
            [
                tangent(pred(z + v, times, ob) - pred(z - v, times, ob), e, n) / 2
                for v in B.T
            ],
            axis=2,
        )
        w, U = np.linalg.eigh(F @ np.swapaxes(F, 1, 2))
        angle = np.rad2deg(np.arctan2(U[:, 0, 1], U[:, 1, 1])) % 180
        return np.sqrt(w[:, 1]), np.sqrt(w[:, 0]), angle

    A, minor, angle = projected(B)
    jk, small, _ = projected(B2)
    spread = np.max([norm(pred(x, times, ob) - u) * sec for x in cases], axis=0)
    assert np.max(norm(axes(d.ra.values, d.de.values)[0] - u)) * sec < 1.0e-4
    assert np.allclose(A, d.sigma_major, atol=1.0e-5)
    assert np.allclose(jk, d.jk_major, atol=1.0e-5)
    assert np.allclose(spread, d.variant_max, atol=1.0e-5)
    assert np.allclose(rate, d[["east_per_h", "north_per_h"]].values, atol=1.0e-5)
    print(
        d[["utc", "ra", "de", "sigma_major", "jk_major", "variant_max"]]
        .round(5)
        .to_string(index=False)
    )


if __name__ == "__main__":
    main(sys.argv[1])
