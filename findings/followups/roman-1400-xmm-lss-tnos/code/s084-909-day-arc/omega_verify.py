"""Verify the VST/OmegaCAM fixed positions, native-pixel PSF fits and comparison paths."""

from pathlib import Path
import numpy as np, pandas as pd
from dynamics import pred, ang, axes, tangent
from scipy.ndimage import map_coordinates
from scipy.linalg import qr
from scipy.fft import fft2, ifft2, fftfreq
import hashlib, json

data = Path(__file__).resolve().parent / "omega_data"
kind = (data / "target.csv").read_text().strip().splitlines()[-1]


def verify_forecast(q):
    # These values are frozen. The VST field did not participate in either orbit.
    info = pd.read_csv(data / "start.csv", float_precision="round_trip")
    for tag in ("main", "alt"):
        a = info[info.test == tag].iloc[:, 1:].to_numpy()
        z, A = a[0], a[1:]
        ti = q.tdb.to_numpy()
        obs = q[["ox", "oy", "oz"]].to_numpy()
        v = pred(z, ti, obs)
        ra, de = ang(v)
        _, east, north = axes(ra, de)
        delta = np.stack(
            [
                tangent(pred(z + p, ti, obs) - pred(z - p, ti, obs), east, north) * 0.5
                for p in A.T
            ],
            axis=2,
        )
        cov = delta @ np.swapaxes(delta, 1, 2)
        s = "" if tag == "main" else tag + "_"
        dr = (
            np.hypot(
                (ra - q[s + "ra" if s else "predra"]) * np.cos(np.deg2rad(de)),
                de - q[s + "de" if s else "predde"],
            )
            * 3600.0
        )
        assert dr.max() < 0.0002, dr.max()
        np.testing.assert_allclose(
            cov[:, [0, 0, 1], [0, 1, 1]],
            q[[s + "cee", s + "cen", s + "cnn"]],
            atol=3.0e-5,
        )
        print(
            tag,
            len(dr),
            "forecasts, maximum sky error in mas",
            round(dr.max() * 1000, 5),
        )


def run():
    f = data / "frozen.csv"
    assert (
        hashlib.sha256(f.read_bytes()).hexdigest()
        == "62cdf450529f772715e1c78b2b597b87fba923e3a4f19c4fd882fcce8dba533b"
    )
    q = pd.read_csv(f).sort_values(["utc", "hdu"])
    q = q[q.target == kind].reset_index(drop=True)
    verify_forecast(q)
    d = pd.read_csv(data / "main-frames.csv")
    values=(d.native_adu-d.field)/d.scatter
    np.testing.assert_allclose(values[d.valid], d.S[d.valid])
    refs = pd.concat(
        [pd.read_csv(data / name) for name in ("outcome.csv", "pair-summary.csv")],
        ignore_index=True,
    ).set_index("mode")
    paired=pd.read_csv(data/'paired.csv')
    off=pd.read_csv(data/'rank.csv')
    for name,signals in [('main',d.S.to_numpy()),('difference',paired.Z.to_numpy())]:
        z,n,days,positive,each=daily(q,signals[:,None])
        row=refs.loc[name]
        use=off[name+'_use'].astype(bool)
        t=off.loc[use,name]
        actual=[z[0],n[0],days[0],positive[0],len(t),t.min(),t.max()]
        truth=row[['score','n','days','positive','nctrl','minimum','maximum']].to_numpy(float)
        np.testing.assert_allclose(actual,truth,atol=1.e-5)
        print(name,round(z[0],4),'positions',n[0],'dates',days[0],'controls',len(t),'max absolute',round(abs(t).max(),4))

def grid():
    x = np.arange(-26.25, 26.25001, 1.25)
    g = np.stack(np.meshgrid(x, x), axis=-1).reshape(-1, 2)
    r = np.linalg.norm(g, axis=1)
    return np.r_[np.zeros((1, 2)), g[(r >= 4.0) & (r <= 26.25)]]


def psf_model(p, tcov, J, trail, mode):
    C = tcov + np.eye(2) * (0.10**2) + np.outer(trail, trail) / 12.0
    if mode == "sharp":
        C = np.eye(2) * (0.03**2)
    ara = J.T @ C @ J
    freq = fftfreq(len(p))
    v = np.stack(np.meshgrid(freq, freq), axis=-1)
    f = np.exp(-2.0 * np.pi**2 * np.einsum("ijk,kl,ijl->ij", v, ara, v))
    return ifft2(fft2(p) * f).real


def daily(q, S):
    # Same-cluster clipping is applied to every translated score.
    W = np.where(q.band.eq("g").values, 0.65, 1.0)[:, None] * np.isfinite(S)
    n = np.isfinite(S).sum(0)
    rows = []
    for key in sorted(q.date.unique()):
        k = q.date.eq(key).to_numpy()
        data = np.nansum(W[k] * np.clip(S[k], -4.0, 4.0), axis=0)
        scale = np.sqrt((W[k] ** 2).sum(0))
        rows.append(data / np.where(scale > 0, scale, np.nan))
    if not rows:
        return (
            np.zeros(S.shape[1]) + np.nan,
            n,
            np.zeros_like(n),
            np.zeros_like(n),
            np.empty((0, S.shape[1])),
        )
    a = np.stack(rows)
    days = np.isfinite(a).sum(0)
    positive = (a > 0).sum(0)
    score = np.nansum(np.clip(a, -4.5, 4.5), axis=0) / np.sqrt(
        np.where(days > 0, days, np.nan)
    )
    return score, n, days, positive, a


def evaluate(q, S, mode):
    k = q.target.iloc[0]
    offsets = grid()

    def stat(mask):
        m = np.asarray(mask)
        return daily(q[m], S[m])[0]

    total, n, days, pos, a = daily(q, S)
    Gi = stat(q.band == "i")
    Gg = stat(q.band == "g")
    first = stat(q.date.isin(["2024-08-08", "2024-08-09"]))
    last = stat(q.date.isin(["2024-08-26", "2024-08-28"]))
    complete = (np.isfinite(a) == np.isfinite(a[:, 0:1])).all(0)
    keep = complete & (n >= np.ceil(0.80 * n[0])) & (np.arange(len(n)) > 0)
    null = total[keep]
    assert len(null)
    limit = 12 if k == "S084" else 10
    result = dict(
        target=k,
        mode=mode,
        score=total[0],
        n=n[0],
        days=days[0],
        positive=pos[0],
        i=Gi[0],
        g=Gg[0],
        first=first[0],
        last=last[0],
        nctrl=len(null),
        minimum=null.min(),
        maximum=null.max(),
        exceeds=(abs(null) >= total[0]).sum(),
    )
    result["passed"] = bool(
        n[0] >= limit
        and pos[0] >= 3
        and first[0] > 0
        and last[0] > 0
        and total[0] > 5.0
        and Gi[0] > 1.0
        and Gg[0] > 1.0
        and len(null) >= 500
        and not result["exceeds"]
    )
    tab = pd.DataFrame(
        dict(
            east=offsets[:, 0],
            north=offsets[:, 1],
            score=total,
            n=n,
            days=days,
            positive=pos,
            i=Gi,
            g=Gg,
            first=first,
            last=last,
            use=keep,
        )
    )
    for j, t in enumerate(sorted(q.date.unique())):
        tab[t] = a[j]
    return result, tab


def native(z, offsets, mode):
    center = z["alt" if mode == "alt" else "ctr"]
    J = z["J"]
    xy = center + offsets @ J
    p = psf_model(
        z["psf"], z["altcov" if mode == "alt" else "cov"], J, z["trail"], mode
    )
    yy, xx = np.mgrid[-13:14, -13:14].reshape(2, -1)
    ix = np.rint(xy).astype(int)
    dp = xy - ix
    X = ix[:, 0, None] + xx
    Y = ix[:, 1, None] + yy
    im = z["raw"]
    valid = z["mask"]
    assert (
        X.min() >= 0
        and Y.min() >= 0
        and X.max() < im.shape[1]
        and Y.max() < im.shape[0]
    )
    t = im[Y, X].astype(float)
    ok = valid[Y, X].all(1) & np.isfinite(t).all(1)
    t[~ok] = 0.0
    Q = qr(np.stack([np.ones(len(xx)), xx, yy], axis=1), mode="economic")[0]

    def plane(a):
        return a - (a @ Q) @ Q.T

    t = plane(t)
    if mode == "aperture":
        rr = np.hypot(xx - dp[:, 0, None], yy - dp[:, 1, None])
        P = np.clip(5.0 - rr, 0.0, 1.0)
        P /= P.sum(1)[:, None]
    else:
        P = map_coordinates(
            p, [20 + yy - dp[:, 1, None], 20 + xx - dp[:, 0, None]], order=3
        )
    U = plane(P)
    norm = (U * U).sum(1)
    flux = (U * t).sum(1) / norm
    formal = z["sigma"] / np.sqrt(norm)
    residual = (t - U * flux[:, None]) / z["sigma"]
    rms = np.sqrt((residual * residual).mean(1))
    excursion = np.max(abs(residual), axis=1)
    # Veto missing pixels, severe contamination or unmodelled sharp spikes.
    ok &= (rms <= 2.25) & (excursion < 32.0)
    return flux, formal, ok, rms, excursion


if __name__ == "__main__":
    run()
