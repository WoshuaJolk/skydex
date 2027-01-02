"""Fit in Spring, score in Fall. No Fall response enters any fit."""

import numpy as np
import pandas as pd
from scipy.stats import spearmanr
from pathlib import Path


def basis(t, extra=None, omit=()):
    log = np.log10
    cols = {
        "stars": t.logMstarTaylor,
        "gas": t.logMH,
        "distance": log(t.Dist),
        "axis": t.expAB_r,
        "snF": log(t.snr),
        "snA": log(t.SNR),
        "wA": log(t.W50),
        "wF": log(t.W_50),
    }
    if extra:
        for k in extra:
            cols[k] = t[k]
    x = np.column_stack([v for k, v in cols.items() if k not in omit])
    tr = t.spring.to_numpy() == 1
    u = (x - x[tr].mean(0)) / x[tr].std(0)
    return np.column_stack(
        [
            np.ones(len(u)),
            u,
            *[u[:, i] * u[:, j] for i in range(u.shape[1]) for j in range(i + 1)],
        ]
    )


def run(t, name, target="logSFRNUVIR", extra=None, omit=(), shape="ratio", save=False):
    X = basis(t, extra, omit)
    y = t[target].to_numpy()
    test = t.spring.to_numpy() == 0

    def fit(x, y):
        b, _, rank, _ = np.linalg.lstsq(x[~test], y[~test], rcond=None)
        assert rank == x.shape[1]
        return x[test] @ b

    a = t.W20 / t.W50
    f = t.W_20 / t.W_50
    if shape == "log":
        a, f = np.log10(a), np.log10(f)
    else:
        a, f = np.log10(a - 1), np.log10(f - 1)
    af = np.column_stack([a, f])
    p = np.column_stack(
        [fit(x, y) for x in [X, np.c_[X, a], np.c_[X, f], np.c_[X, a, f]]]
    )
    r = af[test] - fit(X, af)
    e = y[test, None] - p
    mse = np.mean(e**2, axis=0)
    rho = spearmanr(np.c_[e[:, 0], r]).statistic
    if save:
        out = t.loc[
            test,
            ["AGCNr", "fashi_id", "RAdeg_HI", "DECdeg_HI", "snr", "SNR", "neighbor"],
        ].copy()
        out[["observed", "base", "A", "F", "both", "resA", "resF"]] = np.c_[
            y[test], p, r
        ]
        out.to_csv("holdout.csv", index=False, float_format="%.10g")
    return [
        name,
        (~test).sum(),
        test.sum(),
        *mse,
        100 * (1 - mse[3] / mse[1]),
        100 * (1 - mse[3] / mse[2]),
        100 * (1 - abs(e[:, 3]).mean() / abs(e[:, 1]).mean()),
        rho[0, 1],
        rho[0, 2],
        rho[1, 2],
    ]


def main():
    t = pd.read_csv("sample.csv")
    assert len(t) == 8437 and t.spring.sum() == 6755
    data = [run(t, "primary", save=True)]
    clean = t[t.AGCNr != 1242]
    strong = (t.snr > 20) & (t.SNR > 12)
    for label, rows in {
        "omit_1242": clean,
        "high_sn": t[strong],
        "lower_sn": t[~strong],
        "sn_no1242": clean.loc[strong.loc[clean.index]],
        "dist40": t[t.Dist > 40],
        "sfr_error": t[t.logSFRNUVIR_err < 0.1],
        "width_agree": t[abs(t.W_50 * (1 + t.z_opt) ** 2 / t.W50 - 1) < 0.10],
        "no_neighbor": t[t.neighbor == 0],
        "tight_match": t[t.sep < 30],
        "distinct": t[(t.replicated_id == 0) & (t.sep > 0)],
        "axis": t[t.expAB_r < 0.8],
        "clean_combo": t[
            (t.neighbor == 0)
            & (t.sep < 45)
            & (t.logSFRNUVIR_err < 0.1)
            & (t.replicated_id == 0)
        ],
    }.items():
        data.append(run(rows, label))
    for key in ["logSFR22", "logSFRGSWLC"]:
        data.append(run(t.dropna(subset=[key]), key, target=key))
    for key in ["gmi_corr", "logMstarMcGaugh"]:
        data.append(run(t.dropna(subset=[key]), key, extra=[key]))
    for omit in [
        ("snF", "snA"),
        ("wF",),
        ("wA",),
        ("wF", "wA"),
        ("wF", "wA", "snF", "snA"),
    ]:
        data.append(run(t, "omit_" + "_".join(omit), omit=omit))
    t["uv"] = np.log10(10**t.logSFRNUVIR - 2.26 * 10 ** (t.logSFR22 - 0.48))
    data.append(run(t, "uv", target="uv"))
    data.append(
        run(
            t.dropna(subset=["logMstarMcGaugh"]),
            "color_mass",
            extra=["gmi_corr", "logMstarMcGaugh"],
        )
    )
    data.append(run(t, "log_width_ratio", shape="log"))
    out = pd.DataFrame(
        data,
        columns="fit train test MSE_base MSE_A MSE_F MSE_both gain_F_pct gain_A_pct MAE_gain_F_pct rho_A rho_F rho_AF".split(),
    )
    out.to_csv("models.csv", index=False, float_format="%.10g")
    print(out.round(4).to_string(index=False))


if __name__ == "__main__":
    main()
