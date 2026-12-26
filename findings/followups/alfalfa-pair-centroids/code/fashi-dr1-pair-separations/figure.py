"""Plot direct differences in angular separation for matched radio pairs."""

import argparse
import json
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def plot(source, output):
    data = pd.read_csv(source / "matched.csv")
    s = json.loads((source / "checks.json").read_text())["matched"]
    close = data[data.optical_sep < 420]
    assert len(close) == 67 and len(data) == 356
    ink, minor, grid = "#182f44", "#4a6375", "#e1e8ed"
    teal, copper = "#006c72", "#b24914"
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "text.color": ink,
            "axes.labelcolor": ink,
            "font.size": 10.4,
        }
    )
    fig = plt.figure(figsize=(10.5, 5.8))
    a = fig.add_axes([0.078, 0.225, 0.414, 0.483])
    b = fig.add_axes([0.699, 0.225, 0.27, 0.483])
    fig.text(
        0.04,
        0.91,
        "The same galaxy pairs look farther apart in FAST",
        fontsize=17.5,
        weight="bold",
    )
    fig.text(
        0.04,
        0.847,
        "FASHI DR1 and ALFALFA   /   Positive values mean a larger separation between the two FAST radio positions",
        fontsize=10.2,
        color=minor,
    )
    fig.text(0.04, 0.761, "67 close pairs", weight="bold", fontsize=13)
    fig.text(
        0.549, 0.761, "Mean difference with 95% intervals", weight="bold", fontsize=13
    )
    for ax in a, b:
        ax.set_axisbelow(True)
        ax.tick_params(labelsize=9.5, colors=minor, length=0, pad=5)
        for spine in ax.spines.values():
            spine.set_visible(False)
    a.grid(color=grid, axis="y")
    a.axhline(0, c=ink, lw=1.1)
    a.set_xlim(3.4, 7.1)
    a.set_ylim(-74, 125)
    a.set_yticks([-50, 0, 50, 100])
    a.set_xticks([3.5, 4, 4.5, 5, 5.5, 6, 6.5, 7])
    a.set_xlabel("Optical separation (arcmin)", labelpad=7)
    a.set_ylabel("FAST − Arecibo (arcsec)", labelpad=6)
    for overlap, col, marker in [(True, teal, "o"), (False, copper, "D")]:
        z = close[close.overlap == overlap]
        a.scatter(
            z.optical_sep / 60,
            z.delta,
            s=42,
            c=col,
            marker=marker,
            edgecolors="white",
            lw=0.8,
            zorder=3,
            alpha=0.93,
        )
    b.grid(color=grid, axis="x")
    b.axvline(0, c=ink, lw=1.1)
    b.set_ylim(-0.53, 3.53)
    b.set_xlim(-24, 54)
    b.set_xticks([-20, 0, 20, 40])
    b.set_yticks([])
    b.set_xlabel("FAST − Arecibo (arcsec)", labelpad=7)
    groups = [
        ("close", "Close pairs", "3.5′ to <7′", ink),
        ("ALFA_overlap", "Overlap", "Close pairs", teal),
        ("ALFA_split", "No overlap", "Close pairs", copper),
        ("wide", "Wide pairs", "7′ to 30′", minor),
    ]
    for i, (key, title, subtitle, c) in enumerate(groups):
        t = s[key]["delta"]
        j = 3 - i
        mean = t["mean"]
        lo, hi = t["ci"]
        b.text(
            -28,
            j + 0.1,
            title,
            color=c,
            fontsize=10.2,
            ha="right",
            va="center",
            weight="bold",
        )
        b.text(
            -28,
            j - 0.17,
            f"{subtitle}   ·   {t['n']}",
            color=minor,
            fontsize=8.8,
            ha="right",
            va="center",
        )
        b.errorbar(
            [mean],
            [j],
            xerr=[[mean - lo], [hi - mean]],
            color=c,
            elinewidth=2.1,
            capsize=3,
            fmt="D" if key == "ALFA_split" else "o",
            markersize=6.2,
        )
        b.text(
            mean,
            j + 0.205,
            f"{mean:+.1f}″".replace("-", "−"),
            fontsize=9.3,
            color=c,
            va="bottom",
            bbox=dict(facecolor="white", edgecolor="none", pad=0.6),
            ha="center",
            weight="bold",
        )
        if j:
            b.axhline(j - 0.5, c=grid, lw=0.75)
    fig.text(0.04, 0.107, "●  Overlap", color=teal, weight="bold")
    fig.text(0.175, 0.107, "◆  No overlap", color=copper, weight="bold")
    fig.text(
        0.345,
        0.107,
        "Overlap uses the two ALFALFA velocity intervals at half height.",
        color=minor,
        fontsize=10,
    )
    fig.text(
        0.04,
        0.044,
        "FAST gives the larger separation in 44 of 49 close pairs with overlapping intervals.",
        weight="bold",
        fontsize=11,
    )
    fig.savefig(output, dpi=135, facecolor="white", metadata={"Software": "Matplotlib"})
    plt.close(fig)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--input", type=Path, default=Path("fashi-results"))
    cli.add_argument("--output", type=Path, default=Path("two-surveys.png"))
    args = cli.parse_args()
    plot(args.input, args.output)
