"""Reproduce the CANUCS DR1 catalog result. Optional map tests are in models.py."""

import argparse
import hashlib
from pathlib import Path

import numpy as np
from catalog import (
    EXAMPLES,
    LENS,
    QUANTITIES,
    bounds,
    cohorts,
    field_data,
    manifest,
    save,
)


def field_stats(name, d, other, offsets, groups):
    n = len(d["MU"])
    row = dict(field=name, rows=n)
    for pct in ("50", "84"):
        for direction in ("RAD", "TAN"):
            key = "MU_" + direction + "_" + pct
            row[key + "_offset"] = offsets[key]
        a = d["MU_RAD_" + pct].view("V8")
        b = d["MU_TAN_" + pct].view("V8")
        row["identical_" + pct] = int((a == b).sum())
    # Test a one-row shift on the distinct-direction subset within this field.
    mask = groups["distinct"]
    eq = [(d["MU_RAD_" + p][mask] == np.roll(d["MU_TAN_" + p][mask], 1)) for p in ("50", "84")]
    row["shifted_both_distinct"] = int((eq[0] & eq[1]).sum())
    finite = groups["finite"]
    row["incomplete"] = n - int(finite.sum())
    row["all_unity"] = int(np.all([d[k] == 1 for k in LENS], axis=0).sum())
    product = abs(d["MU_TAN"] * d["MU_RAD"])
    row["best_product_mismatch_1e-8"] = int(
        (finite & ~np.isclose(product, d["MU"], rtol=1e-8, atol=0)).sum()
    )
    if other is not None:
        row["same_magnifications"] = n  # field_data rejects any difference
        row["phot_flags_differ"] = int(
            (
                (d["USE_PHOT"] != other["USE_PHOT"])
                | (d["USE_PHOT_APER03"] != other["USE_PHOT_APER03"])
            ).sum()
        )
    row["lens_sha256"] = hashlib.sha256(
        np.column_stack([d[k] for k in LENS]).astype(">f8").tobytes()
    ).hexdigest()
    return row


def order_fails(d, key):
    return (d[key + "_16"] > d[key + "_50"]) | (d[key + "_50"] > d[key + "_84"])


def analyze(name, d, groups, low, high):
    t, m, u = (d["MU_TAN_" + q] for q in ("16", "50", "84"))
    stats = {
        "tan16_above_50": t > m,
        "tan16_above_84": t > u,
        "different_lower": t != d["MU_RAD_16"],
        "twofold_conflict": (t > 2) & (m < 2),
        "bound_above_two_abs50_below": (low > 2) & (abs(m) < 2),
        "bound_margin_005": (low > 2.05) & (abs(m) < 1.95),
        "abs50_outside_bound": (abs(m) < low) | (abs(m) > high),
        "abs16_outside_bound": (abs(t) < low) | (abs(t) > high),
    }
    for key in QUANTITIES:
        stats[key + "_unordered"] = order_fails(d, key)
    for label, keep in groups.items():
        yield dict(
            field=name,
            group=label,
            n=int(keep.sum()),
            **{k: int((keep & bad).sum()) for k, bad in stats.items()},
        )


def totals(records, skip):
    return {key: sum(row[key] for row in records) for key in records[0] if key not in skip}


def audit(cache, folder, download, mast_only, one):
    names = sorted({row["field"] for row in manifest()})
    if one:
        names = ["a370-clu"]
        mast_only = True
    fields, counts, sample, selection = [], [], [], []
    chart = {i: dict(stretch=i / 100, p16=0, p50=0) for i in range(100, 401, 5)}
    for name in names:
        d, other, offsets = field_data(cache, name, download, mast_only)
        groups = cohorts(d, other)
        fields.append(field_stats(name, d, other, offsets, groups))
        low, high = bounds(d)
        counts.extend(analyze(name, d, groups, low, high))
        for label in ("16", "50"):
            values = d["MU_TAN_" + label][groups["positive"]]
            for point in chart.values():
                point["p" + label] += int((values > point["stretch"]).sum())
        for i in np.flatnonzero(np.isin(d["SOURCE"], EXAMPLES)):
            sample.append(
                dict(
                    field=name,
                    SOURCE=int(d["SOURCE"][i]),
                    **{k: d[k][i] for k in ["RA", "DEC", "Z_SPEC", "Z_Q"] + LENS},
                    abs_median_low=low[i],
                    abs_median_high=high[i],
                )
            )
        if not mast_only:
            sel = groups["high"] & (low > 2) & (abs(d["MU_TAN_50"]) < 2)
            for i in np.flatnonzero(sel):
                selection.append(
                    dict(
                        field=name,
                        SOURCE=int(d["SOURCE"][i]),
                        Z_SPEC=d["Z_SPEC"][i],
                        listed_T50=d["MU_TAN_50"][i],
                        abs_median_low=low[i],
                        abs_median_high=high[i],
                    )
                )
    if sorted(r["SOURCE"] for r in sample) != sorted(EXAMPLES[:1] if one else EXAMPLES):
        raise ValueError("Check example identifier")
    for group in groups:
        sub = [r for r in counts if r["group"] == group]
        counts.append(dict(field="ALL", group=group, **totals(sub, ("field", "group"))))
    save(folder, "fields.csv", fields)
    save(folder, "counts.csv", counts)
    save(folder, "thresholds.csv", list(chart.values()))
    save(folder, "example.csv", sample)
    if not mast_only:
        save(folder, "bound_selection.csv", selection)
    print(
        "Input rows and byte tests",
        totals(fields, {k for k in fields[0] if k.endswith("_offset")} | {"field", "lens_sha256"}),
    )
    for row in counts:
        if row["field"] == "ALL":
            print(
                row["group"],
                "rows",
                row["n"],
                "T16 > T50",
                row["tan16_above_50"],
                "T16 > 2 > T50",
                row["twofold_conflict"],
                "conditional lower bound > 2 > |T50|",
                row["bound_above_two_abs50_below"],
            )
    print("Chart at two", chart[200])
    for example in sample:
        print(
            "Example",
            example["SOURCE"],
            "Z_SPEC",
            example["Z_SPEC"],
            "MU_TAN_(16,50,84)",
            [float(example["MU_TAN_" + q]) for q in ("16", "50", "84")],
        )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cache", type=Path, default=Path("canucs-cache"))
    p.add_argument("--out", type=Path, default=Path("canucs-audit"))
    p.add_argument("--download", action="store_true", help="Fetch missing, pinned public files")
    p.add_argument("--mast-only", action="store_true", help="Skip second archive and joint cuts")
    p.add_argument("--one", action="store_true", help="Check just the Abell 370 CLU MAST table")
    p.add_argument(
        "--with-models",
        action="store_true",
        help="Also check all posterior maps (about 22.9 GB of additional input)",
    )
    p.add_argument("--reuse", action="store_true", help="Trust your local map interpolations")
    args = p.parse_args()
    if args.with_models and (args.one or args.mast_only):
        p.error("--with-models needs the full two-archive catalog audit")
    audit(args.cache, args.out, args.download, args.mast_only, args.one)
    if args.with_models:
        from models import LENSES, run
        from resolution import compare

        args.cluster, args.table_z, args.order = list(LENSES), False, 1
        run(args)
        compare(args.cache, args.out, args.download, args.reuse, sampled_600=True)
