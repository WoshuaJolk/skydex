"""Compare R1400-S084 with every Distant.txt orbit on its last reported date.

A short-arc orbit extrapolated to 2026 may be uncertain even if its final
position was well measured. Test the nominal orbit on its own observation date.
Only the UTC calendar date is available here. Use geocentric directions and retain
a day-of-motion allowance plus an additional 10 arcseconds on both axes.
"""

from dynamics import *
import known
import sys
from jplephem.spk import SPK


def table(eph, ts):
    return np.stack(
        [
            eph[0, b].compute(ts + 2400000.5).T / au
            for b in [10, 1, 2, 3, 4, 5, 6, 7, 8]
        ],
        axis=1,
    )


def advance(x, v, plan, h):
    a = known.accel(x, plan[0])
    b = known.accel(x + v * h / 2 + a * h**2 / 8, plan[1])
    c = known.accel(x + v * h + b * h**2 / 2, plan[2])
    return x + v * h + (a + 2 * b) * h * h / 6, v + (a + 4 * b + c) * h / 6


def sight(x, v, acc, t, ob):
    p = x - ob
    for _ in range(4):
        dt = (t - norm(p) / 173.14463267)[..., None]
        p = x - ob + dt * v + 0.5 * dt**2 * acc
    return unit(p)


def compare(file, kernel):
    eph = known.eph = SPK.open(str(kernel))
    d = known.read_catalog(file)
    date = pd.to_datetime(d["last"], format="%Y%m%d", errors="coerce")
    if date.isna().any():
        print(
            "Skipped dates without day precision",
            d.loc[date.isna(), ["name", "last"]].to_string(index=False),
        )
    d = d[date.notna()].reset_index(drop=True)
    x, v = known.start(d)
    f = d.epoch.ne(61200)
    x[f], v[f] = known.old(d[f])
    t = pd.to_datetime(d["last"], format="%Y%m%d")
    tm = Time(t.to_numpy(), format="datetime64", scale="utc").tdb.mjd
    tt = tm[:, None] + np.array([0.0, 0.5, 1.0])
    ob = (
        eph[0, 3].compute(tt.ravel() + 2400000.5)
        + eph[3, 399].compute(tt.ravel() + 2400000.5)
    ).T.reshape((*tt.shape, 3)) / au
    z, B, obs = fitall()
    ensemble = np.vstack([z, z + B.T, z - B.T])
    p, q = ensemble[:, :3].copy(), ensemble[:, 3:].copy()
    trial = table(eph, np.arange(61400.0, 61199.0, -4.0))
    for i in range(0, len(trial) - 2, 2):
        p, q = advance(p, q, trial[i : i + 3], -8.0)
    main = np.empty((len(d), 3, 3))
    alternate = np.empty((len(d), 3, len(ensemble), 3))
    counted = np.zeros(len(d), int)
    for sign in [-1, 1]:
        mid = tt[:, 1]
        i = np.flatnonzero((mid - 61200) * sign >= 0)
        if sign < 0:
            i = i[mid[i] != 61200]
        x0, v0 = x[i].copy(), v[i].copy()
        p0, q0 = p.copy(), q.copy()
        times = 61200 + sign * np.arange(0, np.max(np.abs(mid[i] - 61200)) + 16.0, 4.0)
        planet = table(eph, times)
        for j in range(0, len(times) - 2, 2):
            if not len(i):
                break
            take = (mid[i] - times[j]) * sign < 8.0
            if take.any():
                ix = i[take]
                dt = tt[ix] - times[j]
                xx = x0[take, None, :]
                vv = v0[take, None, :]
                aa = known.accel(x0[take], planet[j])[:, None, :]
                main[ix] = sight(xx, vv, aa, dt, ob[ix])
                pp = known.accel(p0, planet[j])
                alternate[ix] = sight(p0, q0, pp, dt[:, :, None], ob[ix, :, None, :])
                counted[ix] += 1
                x0 = x0[~take]
                v0 = v0[~take]
                i = i[~take]
            x0, v0 = advance(x0, v0, planet[j : j + 3], 8.0 * sign)
            p0, q0 = advance(p0, q0, planet[j : j + 3], 8.0 * sign)
    assert np.all(counted == 1)
    fit = alternate[:, :, 0]
    near = norm(main - fit) * sec
    # Finite-difference covariance at the middle of each date.
    delta = 0.5 * (alternate[:, 1, 1:7] - alternate[:, 1, 7:]) * sec
    ra, de = ang(fit[:, 1])
    _, e, n = axes(ra, de)
    rot = np.stack([e, n], axis=2)
    A = delta @ rot
    cov = np.swapaxes(A, 1, 2) @ A
    ld, rot2 = np.linalg.eigh(cov)
    sd = np.sqrt(np.maximum(ld, 0.0))
    dx = ((main[:, 1] - fit[:, 1])[:, None, :] @ rot @ rot2)[:, 0] * sec
    # A conservative allowance for the unknown observing time:
    # add the full two-body relative angular displacement during the date.
    move = norm(np.diff(main - fit, axis=1)).sum(1) * sec
    threshold = np.hypot(2.5 * sd, (10.0 + move)[:, None])
    data = d[["packed", "name", "last", "epoch"]].copy()
    data["epoch_mjd"] = tt[:, 1]
    data["nominal_min_sep"] = near.min(1)
    data["move"] = move
    data["major"] = sd[:, 1]
    data["minor"] = sd[:, 0]
    data["dx"] = dx[:, 1]
    data["dy"] = dx[:, 0]
    data["metric"] = norm(dx / threshold)
    valid = (fit[:, 1] * main[:, 1]).sum(1) > 0.0
    data.loc[~valid, "metric"] = np.inf
    print(
        len(d), t.min(), t.max(), sum(data.metric < 5.0), "within conservative screen"
    )
    print(data.nsmallest(7, "metric").round(2).to_string(index=False))
    print(
        "nearest",
        data.nsmallest(4, "nominal_min_sep")[
            ["name", "last", "nominal_min_sep"]
        ].to_string(index=False),
    )
    m = pd.concat(
        [
            data.nsmallest(24, "metric"),
            data.nsmallest(24, "nominal_min_sep"),
            data[data.name == "2025 VG39"],
        ]
    ).drop_duplicates()
    m.to_csv("lastnight.csv", index=False)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Supply the Distant.txt and de440s.bsp paths in that order.")
    compare(Path(sys.argv[1]), Path(sys.argv[2]))
