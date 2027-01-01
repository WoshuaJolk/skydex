# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy>=1.26", "astropy>=6"]
# ///
"""Recompute Gaia and VIRAC2 checks and verify the 326-row comparison table.

Run with --chart to write motions.csv to the working directory. Literature
values, object selections, SDSS and HST results are inputs (see methods.md).
"""

import argparse
import csv
from collections import Counter
from pathlib import Path

import gaia
import ir

ROOT = Path(__file__).resolve().parent


def motion_rows(rows):
    # Missing y values keep the three highlighted stars out of the other series.
    for r in sorted(rows, key=lambda x: float(x["Reported_kms"])):
        key = r["Object"]
        v = r["Updated_kms"]
        points = {x: v if x == key else "" for x in ("B32", "G02", "B31")}
        yield dict(
            row=key,
            reported=r["Reported_kms"],
            others="" if key in points else v,
            **points,
            unchanged=r["Reported_kms"],
        )


def high(r, key):
    return bool(r[key]) and abs(float(r[key])) > 1000


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chart", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("Run without -O so that numerical checks are enabled.")
    rows = gaia.load(ROOT / "census.csv")
    ref, *comparison = rows
    assert (
        ref["Object"] == "SDSS J162109.60+394632.6" and ref["Updated_kms"] == "1599.0"
    )
    assert len(rows) == len({(r["Study"], r["Object"]) for r in rows}) == 326
    assert (
        len([r for r in rows if r["Gaia_DR4"]])
        == len({r["Gaia_DR4"] for r in rows if r["Gaia_DR4"]})
        == 249
    )
    assert all(
        (r["Earlier_above_1000"] == "yes") == high(r, "Reported_kms")
        for r in comparison
    )
    assert ref["Earlier_above_1000"] == "no"
    assert sum(not r["Updated_kms"] for r in comparison) == 33
    print(
        "Reference plus",
        len(comparison),
        "comparisons. Rows without an updated speed: 33.",
    )
    old = [r for r in comparison if high(r, "Reported_kms")]
    assert len(old) == 42 and all(r["Updated_kms"] for r in old)
    counts = Counter(r["Study"] for r in old)
    assert counts == {
        "Luna 2024": 25,
        "Luna 2019": 7,
        "de la Fuente Marcos 2019": 7,
        "Paine & Darling 2022": 3,
    }
    print("Earlier central estimates above 1,000 km/s:", dict(counts))
    gaia.check(ROOT, rows)
    ir.check(ROOT, rows)
    luna = [r for r in comparison if r["Study"] == "Luna 2024"]
    assert sum(int(r["IR_positions"]) for r in luna) == 8824
    assert all(float(r["Omit_min_kms"]) < 1000 for r in luna)
    assert sum(high(r, "IR_basic_kms") for r in old if r["Study"] == "Luna 2024") == 16
    assert sum(high(r, "IR_fixed_parallax_kms") for r in luna) == 2
    survivors = [r for r in comparison if high(r, "Updated_kms")]
    assert {r["Object"] for r in survivors} == {"B32", "G02", "B31"} and len(
        survivors
    ) == 3
    assert all(
        r in old and not r["Gaia_DR4"] and r["Measure"] == "Transverse"
        for r in survivors
    )
    for r in survivors:
        print(
            r["Object"],
            "adjusted",
            r["Updated_kms"],
            "omit a year",
            r["Omit_min_kms"],
            "to",
            r["Omit_max_kms"],
        )
    for survey in counts:
        vals = [float(x["Updated_kms"]) for x in old if x["Study"] == survey]
        print(survey, "updated km/s", min(vals), "to", max(vals))
    print(
        "Largest absolute DR4 radial velocity, km/s:",
        max(abs(float(r["RV_DR4_kms"])) for r in comparison if r["RV_DR4_kms"]),
    )
    pts = list(motion_rows(luna))
    if args.chart:
        with Path("motions.csv").open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(pts[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(pts)
    else:
        assert gaia.load(ROOT / "motions.csv") == pts
    print("Census and 69 chart points checked.")


if __name__ == "__main__":
    main()
