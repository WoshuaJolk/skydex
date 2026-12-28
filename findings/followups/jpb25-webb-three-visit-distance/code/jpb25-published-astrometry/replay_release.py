"""Offline replay of the CADC comparison. Numerical source extracts are supplied."""

from contextlib import redirect_stdout
import io
import numpy as np, pandas as pd
from geometry import BASE
from calibrate import collect
from comparison import evaluate
from controls import duplicate, pairfit, control_split
from linkage import linkage, origins
from hst_overlap import screen


def verify(key, table):
    expected = pd.read_csv(BASE / (key + ".csv"))
    pd.testing.assert_frame_equal(
        table.reset_index(drop=True), expected, atol=3e-5, rtol=3e-5, check_dtype=False
    )
    return table


def run():
    with redirect_stdout(io.StringIO()):
        sample = verify("calibration", collect())
        data = evaluate()
        for key, table in data.items():
            verify(key, table)
        parts = verify("control-split", control_split(sample))
        matches = verify("linkage", linkage())
        seen = verify("hst-nearest", screen())
        doubles = verify("duplicate", duplicate(sample))
        plans = verify("pairfit", pairfit())
        ranges = verify("origins", origins())
    print("All supplied comparison outputs match the offline replay.")
    print(
        "Reference tracks only, max absolute distance error",
        parts[parts.primary].error.abs().max(),
    )
    full = sample[sample.kind == "full"]
    print(
        "Full survey controls",
        len(full),
        full.name.nunique(),
        "objects. Largest absolute residual (au)",
        full.error.abs().max(),
    )
    print(
        "Duplicate-track controls",
        len(doubles),
        doubles.name.nunique(),
        "objects. Max standardized error at 3.8 and 10 mas",
        doubles.pull38.abs().max(),
        doubles.pull10.abs().max(),
    )
    print(
        "Largest control miss at release radius (arcsec)",
        doubles.miss_at_reference.max(),
    )
    print(
        "Maximum JPB25 registration residual (mas)",
        data["registration"].residual_mas.max(),
    )
    print(
        "Maximum JPB25 detector offset (pixels)",
        data["detectors"].pixel_separation.max(),
    )
    print(
        "Accepted combinations", len(matches), "mixed identifiers", sum(~matches.same)
    )
    print(
        "Other accepted JPB25 combinations",
        sum((~matches.same) & matches.objects.str.contains("JPB25")),
    )
    for name in ["JPB25", "JPB26"]:
        print(name)
        test = sample[sample.name == name].iloc[0]
        print(
            "Position-only fit, R, standard error, chi squared, 1 dof",
            test.R,
            test.sigma,
            test.chi2,
        )
        print(
            "Joint position and rate fit, R, chi squared, 7 dof",
            test.rateR,
            test.rateChi2,
        )
        z = data[name + "-radial"]
        print("Bound radial speed range au/day", z.vr.min(), z.vr.max())
        print("Bound solution distances au", z.R.min(), z.R.max())
        print(
            "Smallest middle visit miss at first pair-table radius, arcsec",
            z.miss_B.min(),
        )
        print(
            "Smallest HST footprint gap at the trial states, arcsec",
            seen[seen.target == name].gap.min(),
        )
    print("Positions, joint rates and trial sensitivities in the remaining tables.")


def rates_figure(path):
    """Render the eastward motion comparison from the checked output table."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    d = pd.read_csv(BASE / "JPB25-position_rate.csv")
    blue, gold = "#69e3d1", "#ffbc69"
    paper, ink, muted = "#0c1523", "#f3f6ff", "#b6c7dc"
    f = plt.figure(figsize=(8, 5.6), dpi=150, facecolor=paper)
    ax = f.add_axes([0.19, 0.21, 0.75, 0.52], facecolor=paper)
    f.text(.06, .91, "JPB25    /    JWST  NIRCam    •    2023", fontsize=11,
           weight="bold", color=blue)
    f.text(.06, .82, "The first visit points the other way", fontsize=22,
           weight="bold", color=ink)
    ax.set(xlim=(-.32, .12), ylim=(-.55, 2.55))
    ax.spines[:].set_visible(False)
    ax.set_xticks(np.arange(-3, 2) / 10, ["−0.3", "−0.2", "−0.1", "0", "+0.1"])
    ax.tick_params(length=0, colors=muted, labelsize=12, pad=8)
    ax.set_yticks([2, 1, 0], ["A   29 Jan", "B   04 Feb", "C   04 Feb"],
                  color=ink, weight="bold")
    ax.grid(axis="x", color="#263954", lw=.85)
    ax.axvline(0, color="#8195b0", lw=1.15)
    ax.set_xlabel("West     ←     Motion (arcsec per hour)     →     East",
                  color=muted, labelpad=9, fontsize=12)
    yy = np.arange(2, -1, -1)
    ax.hlines(yy, d.e_rate_obs, d.e_rate_pred, color="#627893", lw=2)
    for index, row in d.iterrows():
        ax.text(.11, yy[index], f"{abs(row.e_pull):.2f}σ", ha="right", va="center",
                color=gold if index == 0 else muted, weight="bold", fontsize=12)
    points = ax.errorbar(d.e_rate_obs, yy, xerr=d.e_rate_sigma, fmt="o",
                         color=gold, lw=2.3, capsize=6, capthick=2, ms=9, zorder=4)
    model, = ax.plot(d.e_rate_pred, yy, "D", color=blue, ms=8, zorder=5)
    f.legend([points, model], ["Published rate ± 1σ", "From the three positions"],
             loc="lower center", bbox_to_anchor=(.52, .001), ncol=2,
             labelcolor=ink, frameon=False, fontsize=12)
    f.savefig(path, format="webp", pil_kwargs={"quality": 90})
    plt.close(f)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--figure", help="Optional WebP destination (requires Matplotlib)")
    options = parser.parse_args()
    run()
    if options.figure:
        rates_figure(options.figure)
