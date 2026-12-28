"""Cross-validation with one Webb visit and one Roman group excluded at once."""

from dynamics import base, make_obs, joint, tangent, axes, directions, norm, elements
import numpy as np
import pandas as pd


def evaluate():
    d = make_obs()
    start = pd.read_csv(base / "states.csv").set_index("set").loc["full"].values
    rows = []
    for r in sorted(d.group[d.source == "Roman"].unique()):
        for w in sorted(d.group[d.source == "JWST"].unique()):
            keep = ~d.group.isin([r, w])
            state, _, fit = joint(d[keep], start)
            omitted = d[~keep].copy()
            h, e, n = axes(omitted.ra.values, omitted.de.values)
            residual = tangent(directions(state, omitted) - h, e, n)
            omitted["roman_group"] = r
            omitted["webb_visit"] = w
            omitted["fit_count"] = len(fit)
            omitted["range_au"] = elements(state[None, :])[0, 0]
            omitted[["east", "north"]] = residual
            omitted["miss"] = norm(residual)
            rows.append(
                omitted[
                    [
                        "roman_group",
                        "webb_visit",
                        "fit_count",
                        "range_au",
                        "label",
                        "source",
                        "east",
                        "north",
                        "miss",
                    ]
                ]
            )
    result = pd.concat(rows, ignore_index=True)
    assert len(result) == 126
    print(result.groupby("source").miss.agg(["size", "median", "max"]))
    print(
        result.groupby(["roman_group", "webb_visit"]).agg(
            {"range_au": "first", "miss": "max"}
        )
    )
    return result


if __name__ == "__main__":
    evaluate().to_csv(base / "omitgroups.csv", index=False, float_format="%.9f")
