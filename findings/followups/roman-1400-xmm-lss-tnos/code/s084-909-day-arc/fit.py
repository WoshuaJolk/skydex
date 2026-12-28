"""Joint detector-pixel and Roman astrometric model for R1400-S084.

Data vectors at DECam are native-pixel counts. The positions listed for DECam
are linearization centers and forecasts. No single-frame centroids are inferred.
"""

from dynamics import *
from scipy.ndimage import spline_filter, map_coordinates
import sys

PROF = base


def roman(k, include_extra=True, floor=0.009):
    q = pd.read_csv(base / "roman.csv")
    if not include_extra:
        q = q[q.origin == "catalog"]
    return observations(
        q.tdb.values,
        q[["ox", "oy", "oz"]].values,
        q.ra.values,
        q.de.values,
        np.hypot(q.err_mas.values * 0.001, floor),
        q.exposure.values,
    )


def seed_model():
    return dict(
        z=np.loadtxt(base / "start.csv", delimiter=",")[0],
        basis=np.loadtxt(base / "start.csv", delimiter=",")[1:],
    )


def read_stamps():
    q = pd.read_csv(base / "chips.csv")
    J = q[["xE", "yE", "xN", "yN"]].values.reshape(-1, 2, 2)
    arrays = []
    for key, side in [("image", 31), ("psf", 27)]:
        files = sorted((base / "samples").glob(key + "-*.csv"))
        stamps = np.vstack([np.loadtxt(p, delimiter=",", ndmin=2) for p in files])
        assert stamps.shape == (len(q), side * side + 1)
        assert np.array_equal(stamps[:, 0], np.arange(len(q)))
        arrays.append(stamps[:, 1:].reshape((-1, side, side)))
    return q, *arrays, J


def prep(
    k, q, images, psfs, J, include, rad=11, inflate=1.0, include_extra=True, floor=0.009
):
    data = roman(k, include_extra, floor)
    d = observations(
        q.tdb.to_numpy(),
        q[["ox", "oy", "oz"]].values,
        q.ra0.values,
        q.de0.values,
        0.17,
        q.tile,
    )
    d = pd.concat([data, d]).reset_index(drop=True)
    nR = len(data)
    state = seed_model()
    z = state["z"]
    basis = state["basis"]
    h, e, n = axes(d.ra.values, d.de.values)
    t = d.tdb.values
    ob = d[["ox", "oy", "oz"]].values

    def pos(g):
        sky = pred(z + basis @ g[:6], t, ob) - h
        return np.c_[(sky * e).sum(1), (sky * n).sum(1)] * sec

    r = np.arange(-rad, rad + 1, dtype=int) + 24
    assert 1 <= rad <= 15
    inn = (
        images[:, 15 - rad : 16 + rad, 15 - rad : 16 + rad]
        .reshape((len(q), -1))
        .astype("f8")
    )
    us, vv = np.meshgrid(r, r)
    u = us.ravel()
    v = vv.ravel()
    design = np.stack([np.ones_like(u), u - 24, v - 24]).T.astype("f8")
    Q = np.linalg.qr(design)[0]

    def planar(aa):
        return aa - (aa @ Q) @ Q.T

    good = np.isfinite(inn)
    keep = (
        include
        & good.all(axis=1)
        & (q.native_sig.to_numpy() > 0)
        & np.isfinite(q.z0.values)
    )
    sky = np.nanmedian(inn, axis=1)
    inn = np.where(good, inn, sky[:, None])
    inn = inn - sky[:, None]
    raw = planar(inn)
    rms = np.sqrt(np.mean(raw**2, axis=1))
    sigma = np.maximum(q.native_sig.values, q.eff_sig.values) * inflate
    high = rms > 1.70 * sigma
    keep = keep & ~high
    psf = np.stack([spline_filter(p) for p in psfs])
    X = q.xmid.to_numpy()
    Y = q.ymid.to_numpy()
    norm24 = 10 ** (0.4 * (q.z0.values - 24.0))
    bands = sorted(q.band.unique())
    band_codes = np.array([bands.index(b) for b in q.band])
    err0 = data.sig.to_numpy()

    def render(xx, yy):
        val = np.stack(
            [
                map_coordinates(
                    psf[j],
                    [v - yy[j] + 13.0, u - xx[j] + 13.0],
                    order=3,
                    mode="constant",
                    cval=0.0,
                    prefilter=False,
                )
                for j in range(len(q))
            ]
        )
        return planar(val)

    def model(g):
        p = pos(g)
        change = np.einsum("ij,ijk->ik", p[nR:], J)
        xx = X + change[:, 0]
        yy = Y + change[:, 1]
        R = render(xx, yy)
        amp = g[6:][band_codes] * norm24
        diff = (raw - R * amp[:, None]) / sigma[:, None]
        return p, diff, R, amp, xx, yy

    def fun(g):
        sky, err, *_ = model(g)
        return np.r_[(sky[:nR] / err0[:, None]).ravel(), err[keep].ravel()]

    def jac(g):
        p, diff, R, amp, xx, yy = model(g)
        unit = 0.01
        dp = np.stack(
            [(pos(g[:6] + v) - pos(g[:6] - v)) / (2 * unit) for v in np.eye(6) * unit],
            axis=2,
        )
        q0 = (dp[:nR] / err0[:, None, None]).reshape((-1, 6))
        dq = np.einsum("ija,ijk->ika", dp[nR:], J)
        dt = 0.002
        gx = (render(xx + dt, yy) - render(xx - dt, yy)) / (2 * dt)
        gy = (render(xx, yy + dt) - render(xx, yy - dt)) / (2 * dt)
        F = -(amp / sigma)[:, None, None] * (
            gx[:, :, None] * dq[:, 0, None, :] + gy[:, :, None] * dq[:, 1, None, :]
        )
        B = (
            -R[:, :, None]
            * (norm24 / sigma)[:, None, None]
            * np.eye(len(bands))[band_codes, None, :]
        )
        return np.block(
            [
                [q0, np.zeros((len(q0), len(bands)))],
                [F[keep].reshape((-1, 6)), B[keep].reshape((-1, len(bands)))],
            ]
        )

    g0 = np.r_[np.zeros(6), np.repeat(0.63, len(bands))]
    return dict(
        q=q,
        d=d,
        z=z,
        basis=basis,
        fun=fun,
        jac=jac,
        model=model,
        g0=g0,
        keep=keep,
        bands=bands,
        sigma=sigma,
        raw=raw,
        nR=nR,
        norm24=norm24,
    )


def fit(k, a, tag="all", report=True, loss="soft_l1", save=True):
    fun = a["fun"]
    jac = a["jac"]
    g0 = a["g0"]
    q = a["q"]
    b = least_squares(
        fun,
        g0,
        jac=jac,
        loss=loss,
        f_scale=2.50,
        x_scale="jac",
        max_nfev=28,
        xtol=2.0e-6,
        ftol=1.0e-10,
        gtol=1.0e-6,
    )
    g = b.x
    state = a["z"] + a["basis"] @ g[:6]
    C = np.linalg.pinv(b.jac.T @ b.jac)
    A = a["basis"] @ np.linalg.cholesky(C[:6, :6])
    p, diff, R, amp, x, y = a["model"](g)
    nR = a["nR"]
    tau = a["sigma"]
    raw = a["raw"]
    keep = a["keep"]
    ii = (R**2).sum(1)
    F = (R * raw).sum(1) / ii
    err = tau / np.sqrt(ii)
    d2 = ((raw / tau[:, None]) ** 2 - diff**2).sum(1)
    out = q.copy()
    out["use"] = keep
    out["snr"] = F / err
    out["flux"] = F
    out["err"] = err
    out["model"] = amp
    out["pred_snr"] = amp / err
    out["d2"] = d2
    out["x"] = x
    out["y"] = y
    out["east"] = p[nR:, 0]
    out["north"] = p[nR:, 1]
    out["rms"] = np.sqrt(np.mean(diff**2, axis=1))
    out["chi_sky"] = np.mean((raw / tau[:, None]) ** 2, axis=1)
    out["r"] = np.hypot(out.east, out.north)
    out["mag"] = np.where(F > 0, q.z0 - 2.5 * np.log10(np.maximum(0.1, F)), np.nan)
    out["ra"] = q.ra0 + out.east / 3600.0 / np.cos(np.deg2rad(q.de0))
    out["de"] = q.de0 + out.north / 3600.0
    roman_chi2 = np.sum((p[:nR] / a["d"].sig.values[:nR, None]) ** 2)
    rs = elements(state[None])[0]
    m = 24.0 - 2.5 * np.log10(np.maximum(0.0001, g[6:]))
    dm = 2.5 / np.log(10) * np.sqrt(C.diagonal()[6:]) / np.maximum(0.0001, g[6:])
    if report:
        print(
            tag,
            "frames",
            keep.sum(),
            "nfev",
            b.nfev,
            "chi2R",
            round(roman_chi2, 2),
            "grad",
            round(b.optimality, 2),
            "RMS offset",
            round(np.sqrt(np.mean(out.r[keep] ** 2)), 3),
            "r,a,q,e,i",
            np.round(rs, 5),
            flush=True,
        )
        print(
            "bands",
            a["bands"],
            "mags",
            np.round(m, 3),
            "err",
            np.round(dm, 3),
            "D2",
            round(d2[keep].sum(), 2),
            "positive",
            sum(F[keep] > 0),
            flush=True,
        )
        print(
            out.groupby("date")
            .agg(
                n=("tile", "size"),
                use=("use", "sum"),
                mean=("snr", "mean"),
                d2=("d2", "sum"),
                dx=("east", "mean"),
                dy=("north", "mean"),
                rms=("rms", "mean"),
            )
            .round(3)
            .to_string(),
            flush=True,
        )
    return out, state, A, g, C


def check(tag, extra=True, floor=0.009, mask=None, verbose=False):
    q, im, psf, J = read_stamps()
    group = pd.read_csv(base / "models.csv").set_index("model").loc[tag]
    q = q[q.season >= group.earliest].copy()
    idx = q.index.to_numpy()
    if mask is None:
        mask = np.ones(len(q), bool)
    m = prep(
        "S084", q, im[idx], psf[idx], J[idx], mask, include_extra=extra, floor=floor
    )
    if group.earliest < 2025:
        z0 = pd.read_csv(base / "models.csv").set_index("model").loc["train"]
        state = z0[["x", "y", "z", "vx", "vy", "vz"]].to_numpy(float)
        m["g0"][:6] = np.linalg.solve(m["basis"], state - m["z"])
        m["g0"][6:] = z0[["Fi", "Fr"]].values
    out, z, A, g, C = fit("S084", m, tag=tag, report=verbose, save=False)
    v = elements(z[None])[0]
    print(tag, "images", out.use.sum(), "r a q e i", np.round(v, 6))
    if extra and floor == 0.009 and np.all(mask):
        target = group[["x", "y", "z", "vx", "vy", "vz"]].to_numpy(float)
        true = elements(target[None])[0]
        # The same integrator in Python and C++ agrees to well below the fitted errors.
        assert np.max(np.abs(v - true)) < 0.001
        sky = directions(z, m["d"])
        dev = norm(sky - directions(target, m["d"])) * sec
        print("largest shift in arcsec", round(dev.max(), 7))
        assert dev.max() < 0.0015
    return out, z, A


def solve_all():
    states = pd.read_csv(base / "models.csv")
    for name in states.model:
        check(name)


if __name__ == "__main__":
    solve_all()
