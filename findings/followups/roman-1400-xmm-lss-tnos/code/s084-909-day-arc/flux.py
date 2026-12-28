"""Recompute control and date-deletion uncertainty, using samefield.py outputs."""

from rebuild import *
import sys


def combine(banks):
    items = [np.load(f) for f in banks]
    counts = [len(a["day"]) for a in items]
    args = {
        key: np.concatenate([a[key] for a in items], axis=int(key in ["on", "ref"]))
        for key in ["on", "ref", "day", "dates", "band", "tiles", "offtiles"]
    }
    args["inds"] = np.concatenate(
        [a["inds"] + i for a, i in zip(items, np.cumsum([0] + counts)[:-1])]
    )
    return args


def summarize_fit(d, band, clean, label):
    sel = d["band"] == band
    if not sel.any():
        return
    on = d["on"].astype("f8")
    ref = d["ref"].astype("f8")
    nframes, m = on.shape[1:]
    ids = d["inds"]
    onok = np.isfinite(on).all(0) & (on[1] > 0.0) & sel[:, None]
    offok = np.isfinite(ref).all(0) & (ref[1] > 0.0) & sel[ids, None]
    if clean:
        onok &= on[2] < 1.7
        offok &= ref[2] < 1.7

    def fit(day=None):
        a = onok
        b = offok
        if day is not None:
            a = a[:, :1] & (d["day"][:, None] != day)
            b = b[:, :1] & (d["dates"][:, None] != day)
        l = a.shape[1]
        wt = np.where(b, ref[1, :, :l] ** -2, 0.0)
        val = np.where(b, ref[0, :, :l] * wt, 0.0)
        u, v = np.zeros((2, nframes, l))
        np.add.at(u, ids, val)
        np.add.at(v, ids, wt)
        ok = a & (v > 0.0)
        dF = np.where(ok, on[0, :, :l] - u / np.maximum(v, 1.0e-9), 0.0)
        w = np.where(ok, 1 / (on[1, :, :l] ** 2 + 1.0 / np.maximum(v, 1.0e-9)), 0.0)
        den = w.sum(0)
        score = np.where(den > 0.0, (dF * w).sum(0) / np.maximum(den, 1.0e-9), np.nan)
        return (
            score,
            np.maximum(den, 1.0e-9) ** -0.5,
            ok.sum(0),
            ok[:, 0],
            b[:, 0] & ok[ids, 0],
            dF[:, 0],
            w[:, 0],
        )

    f, s, n, g, h, z, w = fit()
    if not g.any():
        return
    days = np.unique(np.concatenate([d["day"][g], d["dates"][h]]))
    offs = np.array([fit(t)[0][0] for t in days])
    m0 = np.isfinite(offs)
    if m0.sum() > 1:
        jk = np.nanstd(offs) * np.sqrt(m0.sum() - 1)
    else:
        jk = np.nan
    mask = (n >= max(1, n[0] * 0.7)) & (s <= s[0] * 1.35)
    mask[0] = False
    ctrl = f[mask]
    empirical = robust(ctrl)
    low, mid, high = np.percentile(ctrl, [15.865, 50.0, 84.135])
    error = max(s[0], jk, empirical, 0.5 * (high - low))
    ab = 24.0 - 2.5 * np.log10(f[0]) if f[0] > 0 else np.nan
    row = dict(
        group=label,
        selection="clean" if clean else "all",
        band=band,
        frames=n[0],
        pairs=int(h.sum()),
        nights=len(np.unique(d["day"][g])),
        all_days=len(days),
        positive=int((z[g] > 0).sum()),
        F=f[0],
        sd=error,
        s_formal=s[0],
        s_jk=jk,
        s_field=empirical,
        ctrl_sd=ctrl.std(),
        ctrl_low=low,
        ctrl_high=high,
        nctrl=len(ctrl),
        median=mid,
        ctrl_wider=int((abs(ctrl - mid) >= abs(f[0] - mid)).sum()),
        jk_min=np.nanmin(offs) if m0.any() else np.nan,
        jk_max=np.nanmax(offs) if m0.any() else np.nan,
        ab=ab,
        sab=1.085736 * error / f[0] if f[0] > 0 else np.nan,
    )
    ctrl_frame = pd.DataFrame(
        dict(east=grid()[:, 0], north=grid()[:, 1], F=f, se=s, frames=n, accepted=mask)
    )
    ctrl_frame.to_csv(
        folder / (label + "-" + band + "-" + row["selection"] + "-translated.csv"),
        index=False,
        float_format="%.7g",
    )
    pd.DataFrame(dict(day_mjd=days, flux=offs)).to_csv(
        folder / (label + "-" + band + "-" + row["selection"] + "-date-drop.csv"),
        index=False,
    )
    return row


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python flux.py CACHE_DIR")
    folder = Path(sys.argv[1])
    stages = ["search", "test2024", "late"]
    if (base / "three-basis.csv").exists():  # Include only seasons that passed.
        stages.append("test2023")
    groups = {s: [s] for s in stages}
    groups["combined"] = stages
    groups["independent"] = [s for s in stages if s.startswith("test")]
    rows = []
    for label, seq in groups.items():
        g = combine([folder / (k + ".npz") for k in seq])
        for band in ("i", "r"):
            for clean in (False, True):
                row = summarize_fit(g, band, clean, label)
                if row is not None:
                    rows.append(row)
    result = pd.DataFrame(rows)
    result.to_csv(folder / "measurements.csv", index=False)
    src = pd.read_csv(base / "photometry.csv")
    assert len(result) == len(src)
    compare("photometric flux", result.F, src.F, 1.0e-5)
    compare("flux uncertainty", result.sd, src.sd, 1.0e-4)
    print(
        result[
            [
                "group",
                "selection",
                "band",
                "nights",
                "frames",
                "pairs",
                "ab",
                "sab",
                "s_formal",
                "s_field",
                "s_jk",
            ]
        ]
        .round(4)
        .to_string(index=False)
    )
