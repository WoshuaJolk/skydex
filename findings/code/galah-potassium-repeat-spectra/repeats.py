"""Form one pair per clean repeated star and compare abundance estimates."""

import hashlib
import sys

import numpy as np
import pandas as pd
from astropy.io import fits
from scipy.stats import ttest_1samp

from singles import describe, single


def build(path):
    with open(path, "rb") as f:
        assert (
            hashlib.file_digest(f, "sha256").hexdigest()
            == "cbb4a51c3eaae39c56c8959a93209f2faa9a57b23c7fb16e1769f3c06cd4b7bd"
        )
    d = fits.getdata(path, 1, memmap=True)
    assert len(d) == 1085520
    y = [n for n in d.names if n.endswith("_fe") and not n.startswith(("flag", "e_"))]
    print(np.unique(d["setup"], return_counts=True), flush=True)
    assert len(y) == 31
    g = (
        (d["flag_sp"] == 0)
        & (d["setup"] == "single")
        & (d["snr_px_ccd3"] > 25)
        & (d["teff"] >= 4000)
        & (d["teff"] <= 7000)
        & (d["gaiadr3_source_id"] > 0)
        & np.isfinite(d["v_bary_eff"])
        & np.isfinite(d["rv_comp_1"])
        & np.isfinite(d["mjd"])
        & np.isfinite(d["ra"])
        & np.isfinite(d["dec"])
    )
    print("Clean spectra", g.sum(), flush=True)
    sel = np.flatnonzero(g)
    t = pd.DataFrame(
        {
            "i": sel,
            "id": d["gaiadr3_source_id"][g].astype(np.int64),
            "v": d["v_bary_eff"][g].astype(float),
            "obs": d["sobject_id"][g].astype(np.int64),
        }
    )
    t = t[t.duplicated("id", keep=False)].sort_values(["id", "v", "obs"])
    print("Repeat stars", t.id.nunique(), "spectra", len(t))
    pairs = t.drop_duplicates("id").merge(t.drop_duplicates("id", keep="last"), on="id")
    a, b = (pairs.i_x.to_numpy(), pairs.i_y.to_numpy())

    def delta(k):
        return abs(d[k][a].astype(float) - d[k][b].astype(float))

    da = delta("ra")
    sep = (
        np.hypot(
            np.minimum(da, 360 - da) * np.cos(np.deg2rad(d["dec"][a])), delta("dec")
        )
        * 3600
    )
    ok = (
        (delta("mjd") > 1)
        & (delta("rv_comp_1") < 3)
        & (sep < 2)
        & (delta("v_bary_eff") > 0)
    )
    a, b = a[ok], b[ok]
    print("Retained", len(a), flush=True)
    fields = [
        "sobject_id",
        "gaiadr3_source_id",
        "ra",
        "dec",
        "mjd",
        "teff",
        "logg",
        "fe_h",
        "rv_comp_1",
        "rv_gaia_dr3",
        "v_bary_eff",
        "snr_px_ccd1",
        "snr_px_ccd2",
        "snr_px_ccd3",
        "snr_px_ccd4",
        "vsini",
        "field_id",
        "flag_sp",
        "chi2_sp",
        "flag_red",
        "ebv",
        "rv_comp_nr",
    ]
    out = {}
    for end, i in [("a", a), ("b", b)]:
        for k in fields + y + ["flag_" + v for v in y] + ["e_" + v for v in y]:
            x = d[k][i]
            out[k + "_" + end] = x.astype(x.dtype.newbyteorder("="))
    data = pd.DataFrame(out)
    data["sep"] = sep[ok]
    data["train"] = (data.ra_a // 10) % 2 == 0
    assert data.gaiadr3_source_id_a.is_unique and data.gaiadr3_source_id_a.equals(
        data.gaiadr3_source_id_b
    )
    return data


def elem(t):
    return [
        k[:-2]
        for k in t.columns
        if k.endswith("_fe_a") and not k.startswith(("flag", "e_"))
    ]


def search(t):
    keys = elem(t)
    vel = np.array([t["rv_comp_1_" + i] - t["v_bary_eff_" + i] for i in ["a", "b"]])
    val = np.column_stack(
        [t[k + "_a"].values - t[k + "_b"].values for k in keys]
    ).astype(float)
    ok = np.column_stack(
        [(t["flag_" + k + "_a"] == 0) & (t["flag_" + k + "_b"] == 0) for k in keys]
    ) & np.isfinite(val)
    val = np.where(ok, val, 0)
    rows = []
    for center in range(-100, 101, 5):
        for width in [10, 20, 40]:
            near = (abs(vel - center) < width / 2).astype(int)
            z = near[0] - near[1]
            n = (z * z) @ ok
            effect = z @ val
            sq = (z * z) @ (val * val)
            with np.errstate(invalid="ignore", divide="ignore"):
                mean = effect / n
                score = effect * np.sqrt((n - 1) / (sq * n - effect * effect))
                for k, m, u, v in zip(keys, n, mean, score):
                    if m >= 100 and np.isfinite(v):
                        rows.append([k, center, width, m, u, v])
    a = pd.DataFrame(rows, columns=["element", "center", "width", "n", "mean", "t"])
    a = a.iloc[a.t.abs().argsort()[::-1]]
    print(a.drop_duplicates("element").head(13).round(4).to_string(index=False))
    return a


def win(t, k, c, w, bary=-1, rv="rv_comp_1", use_flags=True):
    a, b = [(t[rv + "_" + i] + bary * t["v_bary_eff_" + i]).astype(float) for i in "ab"]
    cut = (
        (t["flag_" + k + "_a"] == 0)
        & (t["flag_" + k + "_b"] == 0)
        & np.isfinite(t[k + "_a"])
        & np.isfinite(t[k + "_b"])
    )
    if not use_flags:
        cut = np.isfinite(t[k + "_a"]) & np.isfinite(t[k + "_b"])
    cut &= np.isfinite(a) & np.isfinite(b)
    qa, qb = [abs(v - c) < w / 2 for v in [a, b]]
    mask = (qa ^ qb) & cut
    res = pd.DataFrame({"id": t.gaiadr3_source_id_a, "train": t.train, "sep": t.sep})
    for name in [
        k,
        "e_" + k,
        "sobject_id",
        "ra",
        "dec",
        "mjd",
        "teff",
        "logg",
        "fe_h",
        "rv_comp_1",
        "v_bary_eff",
        "snr_px_ccd1",
        "snr_px_ccd2",
        "snr_px_ccd3",
        "snr_px_ccd4",
        "field_id",
        "vsini",
        "chi2_sp",
        "ebv",
        "flag_red",
        "rv_comp_nr",
    ]:
        res[name + "_in"] = np.where(qa, t[name + "_a"], t[name + "_b"])
        res[name + "_out"] = np.where(qa, t[name + "_b"], t[name + "_a"])
    res = res.loc[mask].copy()
    res["delta"] = res[k + "_in"] - res[k + "_out"]
    return res


def stats(x):
    u = x.to_numpy(dtype=float)
    return [
        len(u),
        np.mean(u),
        np.median(u),
        u.std(ddof=1) / np.sqrt(len(u)),
        np.sum(u < 0),
        ttest_1samp(u, 0).pvalue,
    ]


def controls(test, p):
    rows = []

    def add(label, d):
        rows.append([label, *stats(d)])

    add("primary", p.delta)
    add("wrong_sign", win(test, "k_fe", -80, 10, 1).delta)
    add("Gaia_RV", win(test, "k_fe", -80, 10, rv="rv_gaia_dr3").delta)
    add("ignore_K_flags", win(test, "k_fe", -80, 10, use_flags=False).delta)
    dx = lambda k: p[k + "_in"] - p[k + "_out"]
    sn = p.snr_px_ccd4_in / p.snr_px_ccd4_out
    for label, m in [
        ("high_SNR", (p.snr_px_ccd4_in > 50) & (p.snr_px_ccd4_out > 50)),
        ("similar_SNR", abs(np.log(sn)) < 0.2),
        (
            "stable_fit",
            (abs(dx("teff")) < 50)
            & (abs(dx("logg")) < 0.1)
            & (abs(dx("fe_h")) < 0.05)
            & (abs(dx("rv_comp_1")) < 0.5),
        ),
        ("earlier", dx("mjd") < 0),
        ("later", dx("mjd") > 0),
        ("low_reddening", (p.ebv_in < 0.05) & (p.ebv_out < 0.05)),
        ("clean_reduction", (p.flag_red_in == 0) & (p.flag_red_out == 0)),
        ("single_RV", (p.rv_comp_nr_in == 1) & (p.rv_comp_nr_out == 1)),
    ]:
        add(label, p.delta[m])
    add("Fe_H", dx("fe_h"))
    add("K_H", p.delta + dx("fe_h"))
    # Same schedule but never in the window. Orient by increasing barycentric correction.
    a, b = [test["rv_comp_1_" + i] - test["v_bary_eff_" + i] for i in "ab"]
    good = (
        (abs(a + 80) >= 5)
        & (abs(b + 80) >= 5)
        & (test.flag_k_fe_a == 0)
        & (test.flag_k_fe_b == 0)
    )
    ref = (
        (test.k_fe_a - test.k_fe_b)[good]
        .groupby([test.sobject_id_a // 100000, test.sobject_id_b // 100000])
        .agg(["count", "median"])
    )
    change = []
    for r in p.itertuples():
        s = 1 if r.v_bary_eff_in < r.v_bary_eff_out else -1
        visits = (r.sobject_id_in // 100000, r.sobject_id_out // 100000)[::s]
        if visits in ref.index and ref.loc[visits, "count"] >= 10:
            change.append(r.delta - s * ref.loc[visits, "median"])
    add("same_visits_adjusted", pd.Series(change))
    for k in elem(test):
        a = win(test, k, -80, 10)
        d = a.delta[a.index.isin(p.index)]
        if len(d) > 2:
            add("same_stars_" + k, d)
    df = pd.DataFrame(rows, columns=["test", "n", "mean", "median", "se", "negative", "p_nominal"])
    print(df.head(15).round(5).to_string(index=False))
    df.to_csv("controls.csv", index=False, float_format="%.9g")


def signcheck(p):
    import astropy.units as u
    from astropy.coordinates import EarthLocation, SkyCoord
    from astropy.time import Time
    from astropy.utils import iers

    iers.conf.auto_download = False
    site = EarthLocation.from_geodetic(149.0661, -31.277, 1165)
    for s in ["_in", "_out"]:
        c = SkyCoord(p["ra" + s].values, p["dec" + s].values, unit="deg")
        v = c.radial_velocity_correction(
            obstime=Time(p["mjd" + s].values, format="mjd", scale="utc"), location=site
        ).to_value(u.km / u.s)
        print(
            "median barycentric disagreement (km/s), correct vs reversed",
            np.median(abs(v - p["v_bary_eff" + s])),
            np.median(abs(v + p["v_bary_eff" + s])),
        )
        assert np.median(abs(v - p["v_bary_eff" + s])) < 0.1


def run(path):
    from oxygen import fromwave, lines, strong

    t = build(path)
    train, test = t[t.train], t[~t.train]
    scan = search(train)
    top = scan.drop_duplicates("element").copy()
    assert list(top.iloc[0, :3]) == ["k_fe", -80, 10]
    print("Trials", len(scan), "no eligible window", set(elem(t)) - set(top.element))
    res = pd.DataFrame(
        [
            stats(win(test, r.element, r.center, r.width).delta)
            for r in top.itertuples()
        ],
        columns=["n_test", "mean_test", "median_test", "se_test", "negatives_test", "p_test"],
        index=top.index,
    )
    res["bonferroni"] = np.minimum(1, res.p_test * len(top))
    top.join(res).to_csv("search.csv", index=False, float_format="%.10g")
    base = win(t, "k_fe", -80, 10)
    p = base[~base.train]
    signcheck(p)
    controls(test, p)
    cols = ["id", "train", "sep", "delta"] + [
        k + "_" + i
        for i in ["in", "out"]
        for k in [
            "sobject_id",
            "ra",
            "dec",
            "mjd",
            "rv_comp_1",
            "v_bary_eff",
            "k_fe",
            "e_k_fe",
            "snr_px_ccd4",
            "teff",
            "logg",
            "fe_h",
        ]
    ]
    base[cols].to_csv("pairs.csv", index=False, float_format="%.10g")
    chart = []
    for name, g in [("Search", train), ("Test", test)]:
        for c in np.arange(-105, -54.9, 2.5):
            y = win(g, "k_fe", c, 10).delta
            chart.append([name, c, len(y), y.mean(), y.sem()])
    pd.DataFrame(chart, columns=["sample", "velocity", "n", "change", "se"]).to_csv(
        "bins.csv", index=False, float_format="%.7g"
    )
    centers = list(dict.fromkeys([-80] + [round(fromwave(n)[1]) for n, s in lines]))
    dates = set(base.sobject_id_in // 10**9) | set(base.sobject_id_out // 10**9)
    results = []
    for c in centers:
        for offset in [-10, 0, 10]:
            q = win(t, "k_fe", c + offset, 10)
            a = q[~q.id.isin(base.id)]
            b = a[
                ~(a.sobject_id_in // 10**9).isin(dates)
                & ~(a.sobject_id_out // 10**9).isin(dates)
            ]
            beyond = q[
                (abs(q.rv_comp_1_in - q.v_bary_eff_in) > 120)
                & (abs(q.rv_comp_1_out - q.v_bary_eff_out) > 120)
            ]
            results.append(
                [
                    c,
                    c in strong(),
                    offset,
                    len(q),
                    q.delta.mean(),
                    q.delta.sem(),
                    len(a),
                    a.delta.mean(),
                    len(b),
                    b.delta.mean(),
                    len(beyond),
                    beyond.delta.mean(),
                ]
            )
    pd.DataFrame(
        results,
        columns=["center", "strong", "offset", "n", "mean", "se", "fresh_n", "fresh_mean", "other_dates_n", "other_dates_mean", "beyond_n", "beyond_mean"],
    ).to_csv("oxygen.csv", index=False, float_format="%.9g")
    describe(single(path), centers)


if __name__ == "__main__":
    run(sys.argv[1])
