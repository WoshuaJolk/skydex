"""Check the primary test, group paired dates, verify line checks and population counts offline."""

from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr, ttest_1samp

from oxygen import strong


def read(name):
    return pd.read_csv(Path(__file__).with_name(name + ".csv"))


def clusters(t):
    # Union all dates connected through any shared star, irrespective of date order.
    a, b = t.sobject_id_in // 10**9, t.sobject_id_out // 10**9
    roots = {i: i for i in set(a) | set(b)}

    def get(i):
        while i != roots[i]:
            i = roots[i]
        return i

    for i, j in zip(a, b):
        roots[get(i)] = get(j)
    loo = [t.delta[(a != d) & (b != d)].mean() for d in roots]
    g = t.groupby(a.map(get)).delta.agg(["mean", "sum", "count"])
    print("Dates, leave-one-date range", len(roots), min(loo), max(loo))
    rng = np.random.default_rng(73197)
    counts = rng.multinomial(len(g), np.repeat(1 / len(g), len(g)), size=30000)
    boot = (counts @ g["sum"].values) / (counts @ g["count"].values)
    print(
        "Connected groups, falling, group-weighted mean, star-weighted bootstrap 95%",
        len(g),
        (g["mean"] < 0).sum(),
        g["mean"].mean(),
        np.quantile(boot, [0.025, 0.975]),
    )
    assert len(g) == 31 and max(loo) < -0.087 and np.quantile(boot, 0.975) < 0


def paired():
    p = read("pairs")
    v, u = [p["rv_comp_1_" + i] - p["v_bary_eff_" + i] for i in ["in", "out"]]
    assert p.id.is_unique and (p.sep < 2).all()
    assert (abs(v + 80) < 5).all() and (abs(u + 80) >= 5).all()
    assert (abs(p.mjd_in - p.mjd_out) > 1).all() and (
        abs(p.rv_comp_1_in - p.rv_comp_1_out) < 3
    ).all()
    assert np.allclose(p.delta, p.k_fe_in - p.k_fe_out, atol=1e-7)
    ra = np.where(p.v_bary_eff_in < p.v_bary_eff_out, p.ra_in, p.ra_out)
    assert np.array_equal((ra // 10) % 2 == 0, p.train)
    chart = read("bins")
    for name, group in [("Search", p[p.train]), ("Test", p[~p.train])]:
        r = chart[(chart["sample"] == name) & (chart.velocity == -80)].iloc[0]
        assert len(group) == r.n and np.allclose(
            [group.delta.mean(), group.delta.sem()], [r.change, r.se], atol=1e-7
        )
        print(
            name,
            len(group),
            group.delta.mean(),
            group.delta.median(),
            ttest_1samp(group.delta, 0),
        )
    t = p[~p.train]
    assert len(t) == 168 and (t.delta < 0).sum() == 119
    assert np.isclose(t.delta.mean(), -0.09259230)
    print("Low tail", [(t[k] < -0.3).sum() for k in ["k_fe_in", "k_fe_out"]])
    print("Subwindows", t.delta.groupby(np.floor((v + 85) / 2.5)).agg(["size", "mean"]))
    clusters(t)
    assert (t.delta.groupby(t.ra_in // 10).mean() < 0).all()
    return t.set_index("id")


def spectra(t):
    data = read("integrals")
    d = data.pivot(index="id", columns="visit")
    assert len(d) == 29
    for k in ["in", "out"]:
        assert np.array_equal(t.loc[d.index, "sobject_id_" + k], d["sid"][k])
    assert list(d.index[d.core35["in"].isna()]) == list(
        d.index[d.sid["in"] == 140309004701029]
    )
    d = d.dropna()
    v = t.loc[d.index, "rv_comp_1_out"] - t.loc[d.index, "v_bary_eff_out"]
    safe = np.min(abs(v.to_numpy()[:, None] - np.array(strong())), axis=1) >= 5
    for k in ["core25", "core35", "core50", "blue", "red"]:
        y = d[k]["in"] - d[k]["out"]
        print(
            k,
            len(y),
            (y < 0).sum(),
            y.mean(),
            y.median(),
            spearmanr(y, t.loc[y.index, "delta"]).statistic,
            "other lines excluded",
            safe.sum(),
            y[safe].mean(),
        )
        if k == "core35":
            assert len(y) == 28 and y.mean() < -10


def oxygen():
    a = read("oxygen")
    b = read("single")
    assert sorted(strong()) == sorted(a[a.strong].center.unique())
    for c in [-80] + sorted(strong()):
        q = b[(b.bary_sign == -1) & (b.center == c)]
        r, s = q[q.offset == 0].iloc[0], q[q.offset != 0]
        d = a[(a.center == c) & (a.offset == 0)].iloc[0]
        print(
            c,
            "pairs",
            d.n,
            d["mean"],
            "single center and flanks",
            r.usable,
            r.iloc[-1],
            s.usable.sum(),
            s.iloc[:, -1].sum(),
            r["mean"] - np.average(s["mean"], weights=s.usable),
        )
        assert d["mean"] < -0.07 and r["mean"] < s["mean"].min()
        if c == -80:
            assert (r.usable, r.iloc[-1], s.usable.sum(), s.iloc[:, -1].sum()) == (
                5521,
                760,
                12483,
                215,
            )
    v = read("visits")
    assert np.allclose(v.difference, v.middle - (v.left + v.right) / 2, atol=1e-7)
    assert len(v) == 853 and (v.difference < 0).sum() == 774


if __name__ == "__main__":
    spectra(paired())
    oxygen()
    print("Checks passed")
