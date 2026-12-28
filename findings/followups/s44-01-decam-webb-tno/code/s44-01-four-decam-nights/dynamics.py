"""Dynamical and size screens for S44, no new fitted astrometry."""

from pathlib import Path
import numpy as np, pandas as pd, sys, rebound as rb, time
from jplephem.spk import SPK

base = Path(__file__).resolve().parent
src = Path.cwd()
p = base.parents[3] / "code" / "s44-01-decam-webb-tno"
X = pd.read_csv(p / "space-state.csv").values[0]
C = pd.read_csv(p / "space-cov.csv").values
e = SPK.open(str(src / "de440s.bsp"))
gm = pd.read_csv(p / "gm.csv").GM.to_numpy()
au = 149597870.7


def vec(t):
    return np.array(
        [
            np.concatenate(e[0, i].compute_and_differentiate(2400000.5 + t), axis=0)
            / au
            for i in [10, 1, 2, 3, 4, 5, 6, 7, 8]
        ]
    )


u = vec(60760.0)
eps = np.radians(23.4392911)
rs = np.array(
    [[1, 0, 0], [0, np.cos(eps), np.sin(eps)], [0, -np.sin(eps), np.cos(eps)]]
)


def size():
    d = pd.read_csv(p / "astrometry.csv")
    from orbit import pred

    t = d.tdb.to_numpy()
    ob = d[["ox", "oy", "oz"]].values
    # Iteratively solve for geometric positions at light emission by direct integration in the Solar System
    from scipy.integrate import solve_ivp

    def f(b, x):
        r = vec(b)[:, :3] - x[:3]
        return np.r_[x[3:], (r * (gm / np.linalg.norm(r, axis=1) ** 3)[:, None]).sum(0)]

    B = [
        solve_ivp(
            f,
            (60760.0, v),
            X,
            dense_output=True,
            rtol=2e-12,
            atol=1e-14,
            method="DOP853",
        ).sol
        for v in [t.min() - 1, t.max() + 1]
    ]
    te = t.copy()
    for k in range(4):
        r = np.stack([B[int(v > 60760.0)](v)[:3] for v in te])
        delta = np.linalg.norm(r - ob, axis=1)
        te = t - delta / 173.14463267
    assert (
        np.max(np.linalg.norm((r - ob) / delta[:, None] - pred(X, t, ob), axis=1))
        * 206265
        < 0.001
    )
    orb = r - np.stack([vec(v)[0, :3] for v in te])
    sun = np.linalg.norm(orb, axis=1)
    alpha = np.degrees(np.arccos(np.sum(orb * (r - ob), axis=1) / sun / delta))
    d["alpha"] = alpha
    d["r"] = sun
    d["delta"] = delta
    d["h0"] = d.mag - 5 * np.log10(sun * delta)
    print("dates", len(d), d.date.nunique(), "phase", min(alpha), max(alpha))
    d[["date", "mjd", "mag", "r", "delta", "alpha", "h0"]].to_csv(
        src / "s44-distance.csv", index=False
    )
    a = []
    for beta in [0, 0.08, 0.16, 0.24]:
        h = (d.h0 - beta * d.alpha).groupby(d.date).median()
        hz = h.median()
        # approximate solar AB r = -26.93, AU in km
        size = 2 * au * 10 ** (0.2 * (-26.93 - hz))
        row = [
            beta,
            hz,
            *np.percentile(h, [10, 90]),
            *list(size / np.sqrt([0.04, 0.08, 0.15, 0.25])),
            (size / 500) ** 2,
            (size / 400) ** 2,
        ]
        print("size", np.round(row, 4))
        a.append(row)
    pd.DataFrame(
        a, columns="beta H_r p10 p90 D04 D08 D15 D25 albedo500 albedo400".split()
    ).to_csv(src / "s44-parameters.csv", index=False)


def dyn(step, n, span):
    # Group Sun and terrestrial system masses at their common barycenter.
    cm = np.average(u[:5], axis=0, weights=gm[:5])
    sim = rb.Simulation()
    sim.G = 1.0
    rng = np.random.default_rng(342559)
    c = np.linalg.cholesky((C + C.T) * 0.5)
    samples = np.vstack((X, X + c.T, X - c.T, X + rng.normal(size=(30, 6)) @ c.T))[:n]
    for idx, state in enumerate(np.vstack((cm, u[5:], samples))):
        mass = ([gm[:5].sum()] + list(gm[5:]) + [0.0] * n)[idx]
        x, y, z = rs @ state[:3]
        vx, vy, vz = rs @ state[3:]
        sim.add(m=mass, x=x, y=y, z=z, vx=vx, vy=vy, vz=vz)
    sim.N_active = 5
    sim.move_to_com()
    sim.integrator = "whfast"
    sim.dt = step * 365.25
    sim.ri_whfast.safe_mode = 0
    sim.ri_whfast.corrector = 0
    en = sim.energy()
    enmax = 0
    start = time.monotonic()
    records = []
    for j, year in enumerate(np.arange(0, span + 1, 100)):
        if j:
            sim.integrate(365.25 * year, exact_finish_time=0)
        sim.synchronize()
        enmax = max(enmax, abs(sim.energy() / en - 1))
        origin = sim.com(first=0, last=5)
        orb = [q.orbit(primary=origin) for q in sim.particles[5:]]
        nep = sim.particles[4].orbit(primary=sim.com(first=0, last=4))
        records.append(
            [
                [
                    o.a,
                    o.e,
                    o.a * (1 - o.e),
                    o.inc * 180 / np.pi,
                    o.l,
                    o.pomega,
                    o.Omega,
                    nep.l,
                    nep.pomega,
                    sim.particles[k + 5] ** sim.particles[4],
                ]
                for k, o in enumerate(orb)
            ]
        )
        if j % 1000 == 0:
            print(year, round(time.monotonic() - start, 2), enmax, flush=True)
    Xs = np.array(records)
    a, b, q, i, L, V, O, Ln, Vn, dist = Xs.transpose(2, 0, 1)
    print(
        "a, q, i, distance",
        a.min(),
        a.max(),
        q.min(),
        q.max(),
        i.min(),
        i.max(),
        dist.min(),
        enmax,
        flush=True,
    )
    label = "dyn" + str(step) + "-" + str(span)
    out = pd.DataFrame(
        dict(
            amin=a.min(0),
            amax=a.max(0),
            qmin=q.min(0),
            qmax=q.max(0),
            imin=i.min(0),
            imax=i.max(0),
            dmin=dist.min(0),
        )
    )
    out["dEmax"] = enmax
    out.to_csv(src / (label + ".csv"), index=False)


if __name__ == "__main__":
    sys.path.insert(0, str(p))
    if len(sys.argv) == 1:
        size()
    else:
        dyn(float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
