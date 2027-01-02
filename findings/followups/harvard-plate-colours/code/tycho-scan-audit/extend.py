"""Recompute the second test without relaxing the initial one."""

from pathlib import Path
import sys
import pandas as pd
import numpy as np

here = Path(__file__).resolve().parent


def cuts(t):
    win = t.colorsmall > 0.5
    good = (
        (t.colorn >= 30)
        & (t.magn >= 40)
        & (t.magp < 0.0001)
        & (t.magsmall >= 0.7)
        & (t.magbig >= 0.6)
        & (t.colorp < 0.05 / 329)
        & (abs(t.colorz) >= 2.6)
        & (((t.colorbig - 0.5) * (t.colorsmall - 0.5)) > 0)
        & (t.isocolorn >= 20)
        & (((t.isocolorsmall - 0.5) * (t.colorsmall - 0.5)) > 0)
        & (t.colornull.between(0.28, 0.72))
        & (((t.colorleft - 0.5) * (t.colorsmall - 0.5)) > 0)
        & (((t.colorright - 0.5) * (t.colorsmall - 0.5)) > 0)
    )
    return good, win


def evaluate():
    s = pd.read_csv(here / "inputs.csv")
    old = pd.concat([pd.read_csv(here / f) for f in ["controls.csv", "targets.csv"]])
    m = pd.read_csv(here / "contrasts.csv")
    assert len(m) == len(s) == len(old) == 507
    d = s.merge(m, on="plate", validate="1:1").merge(
        old[["plate", "parent_direction", "response", "reason"]],
        on="plate",
        validate="1:1",
    )
    assert len(d) == 507
    ok, blue = cuts(d)
    d["match"] = np.where(ok, np.where(blue, "blue", "longer"), "open")
    bad_id = (d.wrong_jacket == 1) | (d.header_id != d.plate)
    days = (pd.to_datetime(d.star_date) - pd.to_datetime(d.fits_date)).dt.days.abs()
    disagree = ((d.gaia == "blue") & ~blue) | ((d.gaia == "not blue") & blue)
    d["veto"] = np.select(
        [bad_id, ~ok, ~days.le(1), d.entries != 1, disagree],
        ["ID", "pair test", "date", "multiple entries", "Gaia disagreement"],
        default="",
    )
    d["combined"] = np.where(
        (d.response == "open") & (d.veto == ""), d.match, d.response
    )
    study = d.group.isin(["provisional", "disputed"])
    prior = d.response != "open"
    new = study & ~prior & (d.combined != "open")
    d["agreement"] = np.where(
        d.combined == "open",
        "open",
        np.where(d.combined == d.parent_direction, "same", "opposite"),
    )
    d["unused_sign"] = np.select(
        [d.unused_rho > 0, d.unused_rho < 0],
        ["blue", "longer"],
        default="indeterminate",
    )
    assert study.sum() == 329 and sum(prior & study) == 99
    assert not (study & prior & ok & (d.match != d.response)).any()
    print("original passes recovered", sum(study & prior & ok))
    print(pd.crosstab(d.group, d.match))
    print("control checks (prior to metadata vetoes)")
    print(
        pd.crosstab(
            d[~study & ok].group,
            d[~study & ok].match == d[~study & ok].parent_direction,
        )
    )
    print("new", new.sum(), "same as parent", sum(new & (d.agreement == "same")))
    print(
        "including",
        sum(new & d.gaia.isin(["too few stars", "uncertain"])),
        "with inconclusive Gaia",
    )
    print(pd.crosstab(d[study].group, d[study].combined))
    print(pd.crosstab(d[study].gaia, d[study].agreement))
    print("primary pair evidence at both IR plates")
    print(
        d[d.plate.isin(["ir07251", "ir07252"])][
            ["plate", "colorn", "colorsmall", "colorbig", "veto", "all_rho"]
        ]
    )
    print(
        "Cases with reversed sign on unused stars:",
        d.loc[new & (d.match != d.unused_sign), "plate"].to_list(),
    )
    for k in [
        "all_rho",
        "bright_rho",
        "faint_rho",
        "unused_rho",
        "shift_rho",
        "epochcolorsmall",
    ] + [k for k in d if k.endswith("_wins")]:
        pred = d[k] - (0 if k.endswith("_rho") else 0.5)
        agrees = np.where(blue, pred > 0, pred < 0)
        print(k, "new", sum(new & agrees), "raw controls", sum(~study & ok & agrees))
    print(
        "New cases lacking a passing same-series control",
        sum(new & ~d.plate.str[:-5].isin(d[~study & ok].plate.str[:-5])),
    )
    print("held by vetoes", d[study & ~prior & ok].veto.value_counts().to_dict())
    print("new directions", d.loc[new, "match"].value_counts().to_dict())
    print(
        "highest unused reverse",
        d.loc[new & (d.match != d.unused_sign), "unused_rho"].abs().max(),
    )
    print("all new gaps from midpoint", abs(d.loc[new, "colorsmall"] - 0.5).min())
    res = d[
        [
            "plate",
            "group",
            "parent_direction",
            "gaia",
            "entries",
            "response",
            "reason",
            "match",
            "veto",
            "combined",
            "agreement",
            "unused_sign",
            "colorn",
            "colorsmall",
            "colorbig",
            "colornull",
        ]
    ].copy()
    res["plot_group"] = np.select(
        [~study & ok, prior, new, ok],
        ["Controls", "Initial", "Additional", "Held out"],
        default="Open",
    )
    res["small_pct"] = 100 * res.colorsmall
    res["shift_pct"] = 100 * res.colornull
    return res


if __name__ == "__main__":
    import audit

    audit.check()
    x = evaluate()
    for f, r in [
        ("combined.csv", x),
        (
            "contrast-chart.csv",
            x[(x.colorn >= 30) & x.group.isin(["provisional", "disputed"])][
                ["plate", "plot_group", "small_pct", "shift_pct"]
            ],
        ),
    ]:
        if "--write" in sys.argv:
            r.to_csv(f, index=False, float_format="%.8g")
        else:
            pd.testing.assert_frame_equal(
                r.reset_index(drop=True),
                pd.read_csv(here / f, keep_default_na=False, na_values=[""]).fillna(
                    {"veto": ""}
                ),
                atol=0.00001,
                rtol=1e-6,
            )
