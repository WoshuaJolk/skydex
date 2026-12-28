"""Reconstruct the Roman-only search velocities and image overlaps for the S107 visits."""

from dynamics import *
from scipy.interpolate import CubicHermiteSpline
from types import SimpleNamespace

MU = 0.00029631
det = pd.read_csv(base / "roman.csv").rename(
    columns={
        "tdb": "time",
        "ra": "ra_deg",
        "de": "dec_deg",
        "ox": "sx",
        "oy": "sy",
        "oz": "sz",
    }
)
det["id"] = "R1400-S107"


def basis(d):
    a = d.time.values
    # Use a common 20 mas floor (exploratory sensitivity to astrometric systematics).
    w = 1 / (0.020**2 + (d.err_mas.values / 1000) ** 2)
    t = np.average(a, weights=w)
    dt = a - t
    u = axes(d.ra_deg.values, d.dec_deg.values)[0]
    B = np.c_[np.ones(len(d)), dt]
    W = np.linalg.solve(B.T @ (w[:, None] * B), B.T * w)
    x, v = W @ d[["sx", "sy", "sz"]].values
    h, z = W @ u
    h = unit(h)
    return t, x, v, h, z


def family(k, floor=0.020, spacing=0.5, dv=0.00012):
    a = det.query("id==@k")
    t, x, v, u, w = basis(a)
    ra, de = ang(u)
    _, e, n = axes(ra, de)
    e0 = np.stack([e, n])
    y = a[["sx", "sy", "sz"]].to_numpy()
    meas = axes(a.ra_deg.values, a.dec_deg.values)[0]
    angles = (meas @ e0.T) / (meas @ u)[:, None]
    dt = a.time.values - t
    sig2 = (a.err_mas.values / 1000) ** 2 + floor**2
    rc = SimpleNamespace(dist_lo_au=35.16, dist_hi_au=70.95)
    dr = np.arange(max(rc.dist_lo_au * 0.78 - 1, 14), rc.dist_hi_au * 1.32 + 1, spacing)
    vs = np.arange(-0.006, 0.0061, dv)
    d, vr = np.meshgrid(dr, vs)
    d = d.ravel()
    vr = vr.ravel()
    p = x + d[:, None] * u
    r = norm(p)
    good = vr**2 < 2 * MU / r
    d, vr, p, r = d[good], vr[good], p[good], r[good]
    acc = -MU * p / r[:, None] ** 3
    eta = (dt[None, :] - ((x - y) @ u / 173.14463267)[None, :]) / (
        1 + vr[:, None] / 173.14463267
    )
    L = d[:, None] + (x - y) @ u + vr[:, None] * eta + 0.5 * (acc @ u)[:, None] * eta**2
    need = (
        L[:, :, None] * angles
        - ((x - y) @ e0.T)[None, :, :]
        - 0.5 * (acc @ e0.T)[:, None, :] * eta[:, :, None] ** 2
    )
    wt = (sec / L) ** 2 / sig2[None, :]
    av = np.sum(wt[:, :, None] * need, axis=1) / wt.sum(axis=1)[:, None]
    t0 = (wt * eta).sum(axis=1) / wt.sum(axis=1)
    ti = eta - t0[:, None]
    drift = (
        np.sum((wt * ti)[:, :, None] * need, axis=1) / (wt * ti**2).sum(axis=1)[:, None]
    )
    diff = need - av[:, None, :] - drift[:, None, :] * ti[:, :, None]
    chi2 = np.sum(wt * np.sum(diff**2, axis=-1), axis=1)
    vel = vr[:, None] * u + drift @ e0
    pos = p + (av - drift * t0[:, None]) @ e0
    good = norm(vel) ** 2 < 2 * MU / r
    best = min(chi2[good])
    keep = good & (chi2 < best + 9.21)
    i = np.where(keep)[0]
    i = i[np.argsort(chi2[i])]
    out = pd.DataFrame(
        dict(id=k, tdb=t - d[i] / 173.14463267, D=d[i], r=r[i], vr=vr[i], chi2=chi2[i])
    )
    out[["x", "y", "z", "vx", "vy", "vz"]] = np.c_[pos[i], vel[i]]
    return out


def init(rows):
    x = rows[["x", "y", "z"]].values
    vel = rows[["vx", "vy", "vz"]].values
    dt = (T - rows.tdb.values)[:, None]
    acc = -mu.sum() * x / norm(x)[:, None] ** 3
    return np.c_[x + vel * dt + 0.5 * acc * dt**2, vel + dt * acc]


def posterior(k, kind="all", floor=0.009, N=1800):
    f = family(k, floor=floor, spacing=0.04, dv=0.000025)
    f["wt"] = np.exp(-0.5 * (f.chi2 - f.chi2.min()))
    d = det.copy()
    sigma = np.hypot(floor, d.err_mas.values / 1000.0)
    v = np.column_stack(
        [
            np.ones(len(d)),
            d.time.values - (d.time / sigma**2).sum() / (1 / sigma**2).sum(),
        ]
    )
    sd = np.sqrt(np.diag(np.linalg.inv((v.T / sigma**2) @ v)))
    u, e, n = axes(d.ra_deg.mean(), d.dec_deg.mean())
    rng = np.random.default_rng(73)
    sel = rng.choice(len(f), N, p=f.wt.values / f.wt.sum())
    p = f.iloc[sel].copy()
    p["meas1"] = rng.normal(size=N) * sd[1]
    p["meas2"] = rng.normal(size=N) * sd[1]
    z = init(p)
    z[:, 3:] += (
        (p.meas1.values[:, None] * e + p.meas2.values[:, None] * n)
        * p.D.values[:, None]
        / sec
    )
    return f, p, z, sd


def reproduce():
    f, p, z, sd = posterior("R1400-S107", N=1250)
    print(
        "Roman-only grid, samples, independent positional and slope errors",
        len(f),
        len(z),
        sd,
    )
    v = pd.read_csv(base / "webb.csv")
    ep = CubicHermiteSpline(
        v.tdb.values, v[["x", "y", "z"]].values, v[["vx", "vy", "vz"]].values
    )
    q = pd.read_csv(base / "pointings.csv")
    tm = Time(np.round(q.mjd.values, 5), format="mjd", scale="utc").tdb.mjd
    ob = ep(tm)
    xyz = np.stack([pred(a, tm, ob) for a in z])
    inside = []
    for i, r in enumerate(q.itertuples(index=False)):
        raw = np.array(r.s_region.split()[1:], float).reshape(-1, 2)
        _, e, n = axes(r.s_ra, r.s_dec)
        rot = np.stack([e, n]).T
        vertices = axes(raw[:, 0], raw[:, 1])[0] @ rot
        pts = xyz[:, i] @ rot
        edges = np.roll(vertices, -1, axis=0) - vertices
        ray = pts[:, None, :] - vertices
        orient = ray[:, :, 0] * edges[:, 1] - ray[:, :, 1] * edges[:, 0]
        inside.append((orient > 0).all(1) | (orient < 0).all(1))
    inside = np.stack(inside)
    for name, g in q.groupby("group"):
        match = inside[g.index].any(0)
        weight = inside[g.index].mean()
        at = g.mjd.iloc[len(g) // 2]
        t = Time([at - 1 / 48, at + 1 / 48], format="mjd", scale="utc").tdb.mjd
        pos = np.stack([pred(a, t, ep(t)) for a in z[match]])
        _, e, n = axes(g.s_ra.mean(), g.s_dec.mean())
        rates = (pos[:, 1] - pos[:, 0]) @ np.stack([e, n]).T * sec
        print(
            name,
            match.sum(),
            "draws, mean fraction",
            round(weight, 6),
            "mean rate",
            rates.mean(0).round(6),
            "scatter",
            round(norm(rates.std(0)), 6),
        )
        assert abs(weight - g.weight.iloc[0]) < 0.0002
        np.testing.assert_allclose(
            rates.mean(0), [g.vr.iloc[0], g.vd.iloc[0]], atol=0.0006, rtol=0
        )
    # Choice between Roman-only seeds used the five initial JWST peaks.
    h = pd.read_csv(base / "initial.csv")
    t = np.array([h.tdb.mean()])
    pos = np.stack([pred(a, t, ep(t))[0] for a in z])
    d = norm(axes(h.ra.mean(), h.de.mean())[0] - pos) * sec
    print("Nearest discrete seed to visit 1 centroid (arcsec)", d.min())
    seed = pd.read_csv(base / "states.csv").set_index("set").loc["seed"].values
    np.testing.assert_allclose(z[d.argmin()], seed, rtol=0, atol=1.0e-7)


if __name__ == "__main__":
    reproduce()
