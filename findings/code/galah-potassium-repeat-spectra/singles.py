"""Independent single-observation stars. Compare only narrow neighboring RV windows."""

import numpy as np
import pandas as pd
from astropy.io import fits


def single(path):
    d = fits.getdata(path, 1, memmap=True)
    ids = d["gaiadr3_source_id"].astype(np.int64)
    solo = ~pd.Series(ids).duplicated(keep=False).to_numpy()
    g = (
        solo
        & (d["flag_sp"] == 0)
        & (d["setup"] == "single")
        & (d["snr_px_ccd3"] > 25)
        & (d["teff"] >= 4000)
        & (d["teff"] <= 7000)
        & (ids > 0)
        & np.isfinite(d["v_bary_eff"])
        & np.isfinite(d["rv_comp_1"])
        & np.isfinite(d["mjd"])
        & np.isfinite(d["ra"])
        & np.isfinite(d["dec"])
    )
    fields = [
        "k_fe",
        "flag_k_fe",
        "rv_comp_1",
        "v_bary_eff",
        "teff",
        "logg",
        "fe_h",
        "snr_px_ccd4",
        "ra",
        "sobject_id",
    ]
    z = pd.DataFrame({k: d[k][g].astype(d[k].dtype.newbyteorder("=")) for k in fields})
    z["ok"] = (z.flag_k_fe == 0) & np.isfinite(z.k_fe)
    return z


def describe(z, centers):
    rows = []
    for sign in [-1, 0, 1]:
        v = z.rv_comp_1 + sign * z.v_bary_eff
        for center in centers:
            for offset in [-10, 0, 10]:
                mask = abs(v - (center + offset)) < 5
                a = z[mask & z.ok]
                rows.append(
                    [
                        sign,
                        center,
                        offset,
                        mask.sum(),
                        len(a),
                        a.k_fe.mean(),
                        a.k_fe.median(),
                        a.k_fe.sem(),
                        (a.k_fe < -0.3).sum(),
                    ]
                )
    df = pd.DataFrame(
        rows,
        columns=["bary_sign", "center", "offset", "eligible", "usable", "mean", "median", "se", "below_minus_0.30"],
    )
    df.to_csv("single.csv", index=False, float_format="%.8g")
    # Per-field comparison. Require >=1 star on each flank.
    v = z.rv_comp_1 - z.v_bary_eff
    q = z[z.ok & (abs(v + 80) < 15)].copy()
    q["visit"] = q.sobject_id // 100000
    q["bin"] = np.floor((v + 95) / 10)
    a = q.pivot_table(
        index="visit", columns="bin", values="k_fe", aggfunc="mean"
    ).dropna()
    a.columns = ["left", "middle", "right"]
    a["difference"] = a.middle - (a.left + a.right) / 2
    print("Matched visits", len(a), a.difference.mean(), (a.difference < 0).sum())
    a.to_csv("visits.csv", float_format="%.8g")
