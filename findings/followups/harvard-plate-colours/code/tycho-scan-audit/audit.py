"""From a repository checkout, run without options to check all decisions offline.
Pass --scans CACHE to repeat photometry, downloading the catalogue and mosaics if absent.
"""

import argparse, csv, sys
from datetime import date
from pathlib import Path
from collections import Counter

here = Path(__file__).resolve().parent


def read(f):
    with (here / f).open() as stream:
        return list(csv.DictReader(stream))


inputs = read("inputs.csv")


def decode(row):
    return {
        k: float(v) for k, v in row.items() if k not in ("plate", "sample") and v != ""
    }


def decision(r):
    if "failure" in r:
        return r["failure"]
    if r["n"] < 120:
        return "few stars"
    if r["rho"] < 0.60:
        return "weak"
    if r["null_rho"] >= 0.4:
        return "shift"
    if 0.3 < r["k"] < 0.7:
        return "middle"
    blue = r["k"] >= 0.7

    def agrees(t):
        return t > 0.5 if blue else t < 0.5

    for side in ["left", "right"]:
        if r[side + "_n"] < 50 or r[side + "_rho"] < 0.45 or not agrees(r[side + "_k"]):
            return "split"
    if not agrees(r["small_k"]):
        return "aperture"
    if "lo" not in r or not agrees(r["lo"] if blue else r["hi"]):
        return "range"
    return "blue" if blue else "longer"


choices = {"blue", "longer"}


def evaluate(meta, both):
    p = meta["plate"]
    exp = "blue" if meta["star_colour"] == "blue" else "longer"
    base = dict(
        plate=p,
        group=meta["group"],
        recorded_class=meta["file_class"],
        parent_direction=exp,
        gaia=meta["gaia"],
    )
    if meta["header_id"] != p or abs(float(meta["dec"])) > 90:
        return dict(
            **base,
            primary="not fitted",
            isolated="not fitted",
            response="open",
            reason="ID" if meta["header_id"] != p else "WCS",
        )
    a, b = both
    q, z = decision(a), decision(b)
    reason = ""
    if meta["wrong_jacket"] == "1":
        reason = "ID"
    elif q not in choices:
        reason = q
    elif z != q:
        reason = "neighbour test"
    elif (
        b["pairs"] < 20
        or (b["bluer_wins"] if q == "blue" else b["pairs"] - b["bluer_wins"])
        < 0.60 * b["pairs"]
    ):
        reason = "pair test"
    elif (
        abs(
            (
                date.fromisoformat(meta["fits_date"])
                - date.fromisoformat(meta["star_date"])
            ).days
        )
        > 1
    ):
        reason = "date"
    elif int(meta["entries"]) != 1:
        reason = "multiple entries"
    elif (q == "blue" and meta["gaia"] == "not blue") or (
        q == "longer" and meta["gaia"] == "blue"
    ):
        reason = "Gaia disagreement"
    return dict(
        **base,
        primary=q,
        isolated=z,
        response="open" if reason else q,
        reason=reason,
        stars=int(a["n"]),
        k=a.get("k", ""),
        rho=a.get("rho", ""),
        pairs=int(b["pairs"]),
        bluer_wins=int(b["bluer_wins"]),
    )


def digest(rows):
    for group in ["provisional", "disputed", "targets", "comparison", "corrected"]:
        sub = [
            r
            for r in rows
            if r["group"] == group
            or (group == "targets" and r["group"] in ("provisional", "disputed"))
        ]
        decided = [r for r in sub if r["response"] in choices]
        main = [r for r in sub if r["primary"] in choices]
        print(
            group,
            len(sub),
            "primary",
            len(main),
            "primary conflicts",
            sum(r["primary"] != r["parent_direction"] for r in main),
            "retained",
            len(decided),
            "by direction",
            dict(Counter(r["response"] for r in decided)),
            "conflicts",
            sum(r["response"] != r["parent_direction"] for r in decided),
            "Gaia inconclusive",
            sum(r["gaia"] in ("uncertain", "too few stars") for r in decided),
        )
        print("exclusions", dict(Counter(r["reason"] for r in sub if r["reason"])))


def check():
    notes = read("glass.csv")
    assert len(notes) == 9 and {r["plate"] for r in notes} == {
        r["plate"] for r in inputs if r["wrong_jacket"] == "1"
    }
    print("Glass readings", Counter(r["confidence"] for r in notes))
    m = {(r["plate"], r["sample"]): decode(r) for r in read("measurements.csv")}
    assert len(m) == len(read("measurements.csv")) == 1008
    assert len(inputs) == len(set(r["plate"] for r in inputs)) == 507
    res = []
    for meta in inputs:
        p = meta["plate"]
        res.append(evaluate(meta, [m.get((p, s)) for s in ["primary", "isolated"]]))
    assert Counter(r["group"] for r in res) == dict(
        provisional=166, disputed=163, comparison=122, corrected=56
    )
    digest(res)
    for name in ["primary", "isolated"]:
        for group in ["targets", "controls"]:
            vals = [
                m[(r["plate"], name)]["null_rho"]
                for r in res
                if ((r["group"] in ("provisional", "disputed")) == (group == "targets"))
                and "null_rho" in m.get((r["plate"], name), {})
            ]
            print(
                group,
                name,
                "shifted rho >= .60",
                sum(v >= 0.60 for v in vals),
                "of",
                len(vals),
                "max",
                max(vals),
            )
    for file, subset in [("targets.csv", res[:329]), ("controls.csv", res[329:])]:
        if "--build" in sys.argv:
            with (here / file).open("w") as f:
                w = csv.DictWriter(
                    f,
                    fieldnames=list(dict.fromkeys(k for r in subset for k in r)),
                    lineterminator="\n",
                )
                w.writeheader()
                w.writerows(subset)
        assert [{k: str(v) for k, v in row.items() if v != ""} for row in subset] == [
            {k: v for k, v in row.items() if v != ""} for row in read(file)
        ]
    chart = []
    for r in res[:329]:
        if r.get("k", "") != "" and r["pairs"] >= 20 and r["rho"] >= 0.60:
            chart.append(
                dict(
                    plate=r["plate"],
                    k=str(r["k"]),
                    blue_pct=str(round(100 * r["bluer_wins"] / r["pairs"], 1)),
                    set={
                        "open": "Held open",
                        "blue": "Blue-like",
                        "longer": "Longer wavelengths",
                    }[r["response"]],
                )
            )
    assert chart == read("response-chart.csv")
    print("Chart rows", len(chart))
    print("MC 11037", next(r for r in res if r["plate"] == "mc11037"))
    pages = read("notebooks.csv")
    print(
        "notebook IDs, pages",
        len(set(r["plate"] for r in pages)),
        len(set(r["image"] for r in pages)),
    )
    print("wrong jackets", sum(int(r["wrong_jacket"]) for r in inputs))
    print(
        "date differences >1d",
        [
            r["plate"]
            for r in inputs[:329]
            if abs(
                (
                    date.fromisoformat(r["fits_date"])
                    - date.fromisoformat(r["star_date"])
                ).days
            )
            > 1
        ],
    )
    return m


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--scans", type=Path)
    ap.add_argument("--build", action="store_true", help=argparse.SUPPRESS)
    ap.add_argument("--only", nargs="+")
    args = ap.parse_args()
    measured = check()
    if args.scans:
        from repeat import repeat

        repeat(args.scans, inputs, measured, args.only)
