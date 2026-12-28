"""Same fixed forecasts referenced to distinct nights, matched by passband.

Reuse entire offset paths for each data reduction, without treating repeated
same-sky reference measurements as independent samples.
"""

from omega_score import *
from omega_zp import mad

ref = folder / "ref"


def frame_set(k, mode="main"):
    q = all_rows()
    q = q[q.target == k].reset_index(drop=True)
    d = pd.read_csv(score / (k + "-" + mode + "-frames.csv"))
    s = pd.read_csv(score / (k + "-" + mode + "-scores.csv"))
    zp = pd.read_csv(folder / "zeropoint.csv").set_index("exposure")
    name = [detector(r) for r in q.itertuples(index=False)]
    assert list(d.name) == list(s.columns) == name
    conv = zp.reindex(name).nJy_per_adu.to_numpy(float)
    raw = d.scatter.to_numpy() * conv
    flux = s.to_numpy().T * raw[:, None]
    return q, d, s, zp, raw, flux


def pairs(k):
    q, d, s, zp, scale, on = frame_set(k)
    a = pd.read_csv(folder / "ref-candidates.csv")
    a = a[(a.target == k) & a.eligible]
    tables = []
    for key, b in a.groupby("ref"):
        tmp = pd.read_csv(ref / (key + ".csv"))
        assert len(b) == len(tmp)
        tables.append(tmp)
    t = pd.concat(tables, ignore_index=True)
    t["conv"] = zp.loc[t.ref].nJy_per_adu.values
    t["nJy"] = (t.native_adu - t.field) * t.conv
    t["err_nJy"] = t.scatter * t.conv
    t.to_csv(score / (k + "-reference-links.csv"), index=False)
    f = []
    e = []
    nref = []
    for r in q.itertuples(index=False):
        b = t[t.on == detector(r)]
        vals = []
        err = []
        for row in b.itertuples(index=False):
            a = np.load(ref / (row.ref + ".npz"))["score"][row.j]
            vals.append(a * row.conv)
            err.append(row.err_nJy)
        if not vals:
            f.append(np.full(len(grid()), np.nan))
            e.append(np.full(len(grid()), np.nan))
            nref.append(0)
            continue
        flux = np.stack(vals)
        good = np.isfinite(flux)
        W = good / (np.array(err)[:, None] ** 2)
        sumw = np.where(good.any(0), W.sum(0), np.nan)
        f.append(np.nansum(flux * W, axis=0) / sumw)
        e.append(1.0 / np.sqrt(sumw))
        nref.append(int(good[:, 0].sum()))
    off = np.stack(f)
    sref = np.stack(e)
    sigma = np.hypot(scale[:, None], sref)
    direct = np.broadcast_to(scale[:, None], on.shape)
    a = on - off
    rows = []
    for label, measure, error in [
        ("difference", a, sigma),
        ("control", off, sref),
        ("on", on, direct),
    ]:
        z = measure / error
        result, t = evaluate(q, z, label)
        rows.append(result)
        if label != "on":
            t.to_csv(
                score / (k + "-" + label + "-translated.csv"),
                index=False,
                float_format="%.8g",
            )
    sample = d[["name", "target", "date", "band", "valid"]].copy()
    sample["nref"] = nref
    sample["on_nJy"] = on[:, 0]
    sample["off_nJy"] = off[:, 0]
    sample["diff_nJy"] = a[:, 0]
    sample["sigma_nJy"] = sigma[:, 0]
    sample["Z"] = a[:, 0] / sigma[:, 0]
    sample.to_csv(score / (k + "-paired.csv"), index=False)
    summary = pd.DataFrame(rows)
    summary.to_csv(score / (k + "-pair-summary.csv"), index=False)
    print(k, "paired", np.isfinite(sample.Z).sum(), "positive", (sample.Z > 0.0).sum())
    print(summary.round(3).to_string(index=False))
    return sample, q, d, on, direct, a, sigma


def estimate(k, g, flux, error, d, mode):
    flux = flux[g]
    error = error[g]
    days = d.date[g].to_numpy()
    use = np.isfinite(flux[:, 0])
    flux = flux[use]
    error = error[use]
    days = days[use]
    good = np.isfinite(flux) & np.isfinite(error)
    W = np.where(good, 1.0 / error**2, 0.0)
    sw = np.sum(W, axis=0)
    f = np.nansum(W * flux, axis=0) / np.where(sw > 0, sw, np.nan)
    n = good.sum(0)
    ctrl = f[1:][n[1:] >= n[0] * 0.80]
    V = f[0] - np.nanmedian(ctrl)
    scat = mad(ctrl)
    z = V / scat
    rows = []
    for day in np.unique(days):
        keep = days != day
        v = flux[:, 0][keep]
        w = W[:, 0][keep]
        rows.append(v @ w / w.sum())
    rows = np.array(rows)
    jack = np.std(rows) * np.sqrt(len(rows) - 1.0)
    sig = max(scat, jack, 1.0 / np.sqrt(sw[0]))
    ab = 31.4 - 2.5 * np.log10(V) if V > 0 else np.nan
    return dict(
        target=k,
        band=d.band[g].iloc[0],
        method=mode,
        n=n[0],
        nights=len(rows),
        flux_nJy=V,
        noise_nJy=sig,
        AB=ab,
        sd_AB=1.08574 * sig / V,
        median_control=np.nanmedian(ctrl),
        field_sd=scat,
        day_jackknife=jack,
        white=1.0 / np.sqrt(sw[0]),
        nctrl=len(ctrl),
        white_score=V * np.sqrt(sw[0]),
        field_score=z,
        larger=int(np.sum(np.abs(ctrl - np.nanmedian(ctrl)) >= abs(V))),
    )


def run(k):
    frame, q, d, on, direct, diff, sigma = pairs(k)
    _, s0, _, _, err, sharp = frame_set(k, "sharp")
    e0 = np.broadcast_to(err[:, None], sharp.shape)
    rows = []
    for method, v, noise in [
        ("main", on, direct),
        ("paired", diff, sigma),
        ("unbroadened", sharp, e0),
    ]:
        for band in ("g", "i"):
            rows.append(estimate(k, d.band.eq(band).values, v, noise, d, method))
    t = pd.DataFrame(rows)
    t.to_csv(score / (k + "-photometry.csv"), index=False)
    print(
        t[
            [
                "target",
                "method",
                "band",
                "n",
                "nights",
                "AB",
                "sd_AB",
                "nctrl",
                "field_score",
                "larger",
            ]
        ]
        .round(3)
        .to_string(index=False)
    )
