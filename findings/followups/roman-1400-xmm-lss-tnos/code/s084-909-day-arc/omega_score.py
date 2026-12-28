"""Locked OmegaCAM detector tests. Each shift is a single sky path across all nights."""

from omega_source import *
from scipy.ndimage import map_coordinates
from scipy.linalg import qr
from scipy.fft import fft2, ifft2, fftfreq

cal = folder / "cal"
score = folder / "scores"
score.mkdir(exist_ok=True)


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


def fitone(z, offsets, mode):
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
    med = np.median(flux[1:][ok[1:]])
    scatter = 1.482602218 * np.median(abs(flux[1:][ok[1:]] - med))
    sn = np.where(ok, (flux - med) / scatter, np.nan)
    return sn, dict(
        x=xy[0, 0],
        y=xy[0, 1],
        rms=rms[0],
        peak_residual=excursion[0],
        native_adu=flux[0],
        field=med,
        scatter=scatter,
        formal=formal[0],
        S=sn[0],
        nctrl=int(ok[1:].sum()),
        valid=bool(ok[0]),
    )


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


def failed_psf(r):
    # A g-band field has 26 astrometric matches, all elongated beyond
    # the predeclared PSF-star ellipticity limit. Preserve it as an invalid row.
    if detector(r) != "OMEGA.2024-09-09T06:24:50.978-1":
        return False
    src = pd.read_csv(folder / "stars" / (detector(r) + ".csv"))
    keep = src[src.kept]
    if len(keep) != 26 or keep.ell.min() < 0.24:
        raise ValueError("calibration changed")
    return True


def run(k):
    q = all_rows()
    q = q[q.target == k].reset_index(drop=True)
    for r in q.itertuples(index=False):
        if not (cal / (detector(r) + ".npz")).exists() and not failed_psf(r):
            raise FileNotFoundError(detector(r))
    rows = []
    for mode in ["main", "alt", "sharp", "aperture"]:
        prefix = score / (k + "-" + mode)
        data = []
        table = []
        for r in q.itertuples(index=False):
            key = detector(r)
            if failed_psf(r):
                data.append(np.full(len(grid()), np.nan))
                receipt = json.loads(
                    (folder / "receipt" / (key + ".json")).read_bytes()
                )
                table.append(
                    dict(
                        target=k,
                        date=r.date,
                        band=r.band,
                        exp=r.exposure,
                        utc=r.utc,
                        name=key,
                        source_sha256=receipt["sha256"],
                        valid=False,
                        nreg=26,
                        npsf=0,
                    )
                )
                continue
            with np.load(cal / (key + ".npz")) as z:
                s, e = fitone(z, grid(), mode)
            data.append(s)
            v = json.loads((cal / (key + ".json")).read_bytes())
            table.append(
                dict(
                    target=k,
                    date=r.date,
                    band=r.band,
                    exp=r.exposure,
                    utc=r.utc,
                    **e,
                    **v
                )
            )
        S = np.stack(data)
        result, t = evaluate(q, S, mode)
        rows.append(result)
        if mode == "main":
            print("days", t[sorted(q.date.unique())].iloc[0].round(3).to_dict())
        t.to_csv(str(prefix) + "-controls.csv", index=False, float_format="%.9g")
        pd.DataFrame(table).to_csv(str(prefix) + "-frames.csv", index=False)
        pd.DataFrame(
            S.T, columns=[detector(r) for r in q.itertuples(index=False)]
        ).to_csv(str(prefix) + "-scores.csv", index=False, float_format="%.8g")
    summary = pd.DataFrame(rows)
    summary.to_csv(score / (k + "-outcome.csv"), index=False)
    print(summary.round(3).to_string(index=False), flush=True)
