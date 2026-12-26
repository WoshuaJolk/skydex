"""Offline empirical abundance ranks for HD 278427, NGC 752 and matched giants.

Use --query to get ADQL for an optional independent Gaia TAP extraction.
Use --build INPUT_DIR OUTPUT_CSV to recreate the small comparison table.
See NOTES.md for the two input files and the interpretation of these ranks.
"""

from pathlib import Path
import numpy as np
import pandas as pd

BASE = Path(__file__).resolve().parent
TARGET = 125384736914984704
LABELS = ["mh", "alphafe", "mgfe", "fem", "sife", "cafe", "tife"]
RAW = [k + "_gspspec" for k in LABELS]
CAL = [k + "_calib" for k in RAW]
PARAMS = ["phot_g_mean_mag", "parallax", "teff_gspspec_calib", "logg_gspspec_calib"]
WIDTH = [1.2, 0.8, 125, 0.20]
TI = ["tife_gspspec_calib_lower", "tife_gspspec_calib_upper", "tife_gspspec_nlines"]
MG = ["mgfe_gspspec_nlines"]
FLAGS = {"flags_gspspec": str}


def query():
    g = "source_id ra dec phot_g_mean_mag parallax tentative_parallax_bias pmra pmdec radial_velocity radial_velocity_error ruwe rv_assumed_sb2 unreliable_astrometry rv_nb_transits rv_renormalised_gof has_systemic_rv".split()
    r = ["flags_gspspec"] + PARAMS[2:] + CAL[:2] + RAW[:2]
    c = RAW[2:] + CAL[2:] + TI + MG
    fields = ", ".join(
        alias + "." + k for alias, cols in [("g", g), ("r", r), ("c", c)] for k in cols
    )
    print(f"""SELECT {fields} FROM gaiadr4.ap_rvs AS r
 JOIN gaiadr4.ap_chem AS c ON r.source_id=c.source_id
 JOIN gaiadr4.gaia_source AS g ON r.source_id=g.source_id
 WHERE r.source_id BETWEEN 1 AND 500000000000000000
 AND r.teff_gspspec_calib BETWEEN 4650 AND 5200
 AND r.logg_gspspec_calib BETWEEN 2.25 AND 3.15
 AND g.phot_g_mean_mag BETWEEN 7.0 AND 11.0
 AND g.parallax BETWEEN 1.25 AND 5
 AND g.radial_velocity_error<0.6 AND g.ruwe<1.25
 AND g.parallax_over_error>25""")


def match(d):
    return ((d[PARAMS] - d.loc[TARGET, PARAMS]).abs() < WIDTH).all(axis=1)


def build(src, out):
    from replay import core, core_state
    from position_check import catalog

    giants = core("NGC_752")
    giants = giants[(giants.logg < 3.3) & (giants.bp_rp > 0.9)]
    cluster = core_state(giants, 1.0).mean(axis=0)
    known = catalog(src / "686_NGC_752.tsv").GaiaDR3.astype("int64")
    d = (
        pd.read_csv(src / "field.csv", dtype=FLAGS)
        .sort_values("source_id")
        .set_index("source_id")
    )
    assert d.index.is_unique and len(d) == 7457, "Check for truncated export"
    good = (
        d.unreliable_astrometry.eq(False)
        & d.rv_assumed_sb2.eq(False)
        & d.has_systemic_rv.eq(False)
        & (d.rv_nb_transits >= 5)
        & (d.rv_renormalised_gof < 4)
        & d.tentative_parallax_bias.notna()
    )
    s = d.loc[good].dropna(subset=RAW + CAL).copy()
    delta = core_state(s, 1.0) - cluster
    s["dv"] = np.linalg.norm(delta[:, 3:], axis=1)
    s["dist"] = 1000 * np.linalg.norm(delta[:, :3], axis=1)
    s["sample"] = "field"
    s.loc[(s.dist < 50) | s.index.isin(known), "sample"] = "excluded"
    s.loc[s.index.isin(giants.source_id), "sample"] = "core"
    s.loc[TARGET, "sample"] = "target"
    print(
        "Query, quality, complete, eligible field:",
        len(d),
        good.sum(),
        len(s),
        (s["sample"] == "field").sum(),
    )
    keep = (s["sample"].isin(["target", "core"])) | (
        (s["sample"] == "field") & match(s)
    )
    table = s.loc[
        keep,
        ["sample"] + PARAMS + ["dist", "dv", "flags_gspspec"] + CAL + RAW + TI + MG,
    ]
    table.to_csv(out, float_format="%.9g")


def scores(train, test, rho=0.5, search=3, ti_floor=0.0):
    """Squared distances for search, withheld, full and conditional withheld."""
    cov = np.cov(train.T)
    scatter = rho * cov + (1 - rho) * np.diag(cov.diagonal())
    if ti_floor:
        scatter[-1, -1] = max(scatter[-1, -1], ti_floor**2)
    dx = test - train.mean(axis=0)

    def d2(i):
        z = dx[:, i]
        return np.sum(z * np.linalg.solve(scatter[i, i], z.T).T, axis=1)

    a = d2(slice(None, search))
    b = d2(slice(search, None))
    full = d2(slice(None))
    return np.column_stack([a, b, full, full - a])


def count(train, test, rho=0.5, search=3, ti_floor=0.0):
    """First test row is HD 278427. The rest are field controls."""
    a = scores(train, test, rho, search, ti_floor)
    field = a[1:]
    group = field[:, 0] <= np.quantile(field[:, 0], 0.2)
    return [
        len(field),
        *(field <= a[0]).sum(axis=0),
        group.sum(),
        (field[group, 3] <= a[0, 3]).sum(),
    ]


def run():
    t = pd.read_csv(BASE / "chemistry.csv", dtype=FLAGS).set_index("source_id")
    fit = t[t["sample"] == "core"]
    p = t[t["sample"] == "field"]
    assert t.index.is_unique and len(fit) == 14 and len(p) == 872
    assert match(t).loc[p.index].all() and (p.dist >= 50).all()
    target = t.loc[[TARGET]]
    compare = pd.concat([target, p])
    table = []

    def add(label, cols=CAL, rho=0.5, search=3, test=compare, ti_floor=0.0):
        table.append(
            [label] + count(fit[cols].values, test[cols].values, rho, search, ti_floor)
        )

    add("baseline")
    add("diagonal", rho=0)
    add("full_covariance", rho=1)
    add("uncalibrated", RAW)
    ti_half_width = (target[TI[1]].iloc[0] - target[TI[0]].iloc[0]) / 2
    add("Ti_floor", ti_floor=ti_half_width)
    for bound in TI[:2]:
        alternate = compare.copy()
        alternate.loc[TARGET, CAL[-1]] = target[bound].iloc[0]
        add("Ti_" + bound.split("_")[-1], test=alternate)
    add("omit_Ti_full_cov", CAL[:-1], rho=1)
    add("omit_Mg", CAL[:2] + CAL[3:], search=2)
    for k in range(3, 7):
        add("omit_" + LABELS[k], CAL[:k] + CAL[k + 1 :])
    add("dv_below_20", test=compare[compare.dv < 20])
    add(
        "same_Ti_lines",
        test=compare[compare.tife_gspspec_nlines == target.tife_gspspec_nlines.iloc[0]],
    )
    add(
        "same_Mg_flag",
        test=compare[
            compare.flags_gspspec.str[18:20] == target.flags_gspspec.iloc[0][18:20]
        ],
    )
    ordered = [
        "N",
        "search",
        "held",
        "full",
        "conditional",
        "best20_N",
        "best20_conditional",
    ]
    print("Field controls scoring at least as close as HD 278427")
    print(pd.DataFrame(table, columns=["test"] + ordered).to_string(index=False))
    reference = fit[CAL].values
    measurements = compare[CAL].values
    jack = []
    check = []
    for i in range(len(reference)):
        ref = np.delete(reference, i, axis=0)
        jack.append(count(ref, measurements))
        check.append(scores(ref, reference[[i]])[0])
    score = scores(reference, measurements)
    print("Leave-one-giant-out control count ranges (all columns)")
    print(pd.DataFrame(jack, columns=ordered).agg(["min", "max"]).to_string())
    print(
        "Cluster giants scoring at least as close under leave-one-out validation:",
        (np.array(check) <= score[0]).sum(axis=0),
    )
    print("D-squared, search, held, full, conditional:", score[0].round(4))
    print("Mean, sample SD and HD 278427, dex")
    print(
        pd.DataFrame(
            {
                "mean": fit[CAL].mean(),
                "sd": fit[CAL].std(),
                "target": target[CAL].iloc[0],
            }
        ).round(5)
    )
    print("Target Ti 16th and 84th percentiles, lines:", target[TI].values[0])
    print(
        "Target and core Mg limit/uncertainty flags:",
        target.flags_gspspec.iloc[0][18:20],
        fit.flags_gspspec.str[18:20].value_counts().to_dict(),
    )
    print(
        "Mg lines across target and core:",
        pd.concat([target, fit])[MG].value_counts().to_dict(),
    )


if __name__ == "__main__":
    import argparse

    ap = argparse.ArgumentParser()
    tasks = ap.add_mutually_exclusive_group()
    tasks.add_argument("--query", action="store_true")
    tasks.add_argument("--build", nargs=2, type=Path)
    args = ap.parse_args()
    if args.query:
        query()
    elif args.build:
        build(*args.build)
    else:
        run()
