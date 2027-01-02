"""Check the frozen predictions offline, with paired sky-block resampling."""

import numpy as np
import pandas as pd
from pathlib import Path
from scipy.stats import spearmanr
import sys


def sky(x, deg):
    # Equal angular bins. Center the meridian in a bin.
    return (
        (
            np.floor((x.RAdeg_HI + deg / 2) % 360 / deg) * 100
            + np.floor(x.DECdeg_HI / deg)
        )
        .astype(int)
        .to_numpy()
    )


def check():
    here = Path(__file__).resolve().parent
    d = pd.read_csv(here / "holdout.csv")
    m = pd.read_csv(here / "models.csv").set_index("fit")
    assert (
        d.AGCNr.is_unique
        and d.fashi_id.is_unique
        and not d.RAdeg_HI.between(90, 270).any()
    )
    assert len(d) == 1682 and not d.isna().any().any()
    e = d.observed.to_numpy()[:, None] - d[["base", "A", "F", "both"]].values
    np.testing.assert_allclose(
        (e**2).mean(axis=0),
        m.loc["primary", ["MSE_base", "MSE_A", "MSE_F", "MSE_both"]].values,
        rtol=1e-7,
    )
    rho = spearmanr(np.c_[e[:, 0], d.resA, d.resF]).statistic
    np.testing.assert_allclose(
        rho[np.triu_indices(3, k=1)],
        m.loc["primary", ["rho_A", "rho_F", "rho_AF"]].values,
        atol=1e-6,
    )
    np.testing.assert_allclose(
        100 * (1 - m.MSE_both / m.MSE_A), m.gain_F_pct, atol=1e-6
    )
    np.testing.assert_allclose(
        100 * (1 - m.MSE_both / m.MSE_F), m.gain_A_pct, atol=1e-6
    )
    i = d.AGCNr.eq(1242).to_numpy()
    assert i.sum() == 1 and abs(d.observed[i].iloc[0] - 7.878047) < 1e-5
    strong = (d.snr > 20) & (d.SNR > 12)
    for label, sel in [("strong", strong), ("rest", ~strong)]:
        print(
            "Locked predictions on",
            label,
            sel.sum(),
            100 * (1 - np.sum(e[sel, 3] ** 2) / np.sum(e[sel, 1] ** 2)),
        )
    print(
        "AGC 1242 share of A squared error", (e[i, 1] ** 2).sum() / (e[:, 1] ** 2).sum()
    )
    np.testing.assert_allclose(
        (e[~i] ** 2).mean(axis=0),
        m.loc["omit_1242", ["MSE_base", "MSE_A", "MSE_F", "MSE_both"]].values,
        rtol=1e-7,
    )

    def percent(v):
        return 100 * (1 - v[:, 3] / v[:, 1])

    rows = []
    rng = np.random.default_rng(1242)
    for deg in [5, 10]:
        for label, mask in [("all", np.ones(len(d), bool)), ("without1242", ~i)]:
            x = d[mask]
            sq = e[mask] ** 2
            s = pd.DataFrame(sq).groupby(sky(x, deg)).sum().values
            counts = rng.multinomial(len(s), np.full(len(s), 1 / len(s)), size=10000)
            gains = percent(counts @ s)
            delete = percent(s.sum(0) - s)
            rows.append(
                [
                    label,
                    deg,
                    len(s),
                    percent(s.sum(0, keepdims=True))[0],
                    *np.percentile(gains, [2.5, 97.5]),
                    delete.min(),
                    delete.max(),
                ]
            )
    stats = pd.DataFrame(
        rows, columns="sample degrees blocks gain p025 p975 leave_min leave_max".split()
    )
    print(stats.round(3).to_string(index=False))
    rows = []
    for name, r in [("FAST", d.resF), ("Arecibo", d.resA)]:
        quintile = pd.qcut(r, 5, labels=False)
        for k in range(5):
            z = e[quintile == k, 0]
            rows.append(
                [
                    name,
                    k + 1,
                    len(z),
                    np.mean(z),
                    np.std(z, ddof=1) / np.sqrt(len(z)),
                    np.median(z),
                ]
            )
        print(
            name,
            "high minus low",
            rows[-1][3] - rows[-5][3],
            "factor",
            10 ** (rows[-1][3] - rows[-5][3]),
        )
    bins = pd.DataFrame(rows, columns="survey fifth n mean se median".split())
    print(bins.round(4).to_string(index=False))
    for f, x in [("sky.csv", stats), ("bins.csv", bins)]:
        if "--write" in sys.argv:
            x.to_csv(f, index=False, float_format="%.9g")
        else:
            pd.testing.assert_frame_equal(
                x, pd.read_csv(here / f), rtol=1e-6, atol=1e-8
            )
    print(
        "A-only to both",
        m.loc["primary", ["MSE_A", "MSE_both", "gain_F_pct"]].to_dict(),
    )


if __name__ == "__main__":
    check()
