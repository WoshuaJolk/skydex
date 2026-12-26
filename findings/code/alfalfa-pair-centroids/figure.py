"""Plot the measured pair offsets and the angular-separation controls."""

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def plot(folder, output):
    stats = json.loads((folder / "statistics.json").read_text())
    pairs = pd.read_csv(folder / "pairs.csv")
    h = pairs[pairs["sample"] == "holdout"]
    assert len(h) == 167 and (h.R > 0).sum() == 131
    ink, faint, grid = "#112a43", "#4b6476", "#dce6ec"
    green, amber = "#056c70", "#be561d"
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 10.5,
            "text.color": ink,
            "axes.labelcolor": ink,
            "axes.titleweight": "bold",
        }
    )
    fig = plt.figure(figsize=(10.3, 6.1))
    left = fig.add_axes([0.074, 0.244, 0.348, 0.464])
    right = fig.add_axes([0.633, 0.244, 0.328, 0.464])
    fig.text(
        0.038,
        0.908,
        "Galaxy pairs appear closer in neutral hydrogen",
        fontsize=18,
        weight="bold",
    )
    fig.text(
        0.04,
        0.846,
        "ALFALFA   /   H I positions relative to optical counterparts   /   Positive offsets point toward the other galaxy",
        color=faint,
        fontsize=10.3,
    )
    fig.text(0.04, 0.763, "The 167 held-out pairs", fontsize=13, weight="bold")
    fig.text(
        0.494,
        0.763,
        "Mean inward offset by velocity selection",
        fontsize=13,
        weight="bold",
    )
    for ax in (left, right):
        for spine in ax.spines.values():
            spine.set_visible(False)
        ax.tick_params(length=0, pad=5, labelsize=9, colors=faint)
        ax.set_axisbelow(True)
    left.grid(axis="y", color=grid)
    edges = np.arange(-60, 61, 5)
    bins, _ = np.histogram(h.R, edges)
    assert bins.sum() == 167
    left.bar(
        edges[:-1] + 2.5, bins, color=np.where(edges[:-1] < 0, amber, green), width=4.4
    )
    left.axvline(0, c=ink, lw=1)
    left.set_xlabel("Pair average (arcsec)", labelpad=7)
    left.set_ylabel("Number of pairs", labelpad=5)
    left.set_xlim(-45, 60)
    assert h.R.min() >= -45
    left.set_xticks([-40, -20, 0, 20, 40, 60])
    left.set_ylim(0, max(bins) * 1.28)
    left.text(
        0.025, 0.93, "36 outward", color=amber, transform=left.transAxes, weight="bold"
    )
    left.text(
        0.54, 0.93, "131 inward", color=green, transform=left.transAxes, weight="bold"
    )
    right.axvline(0, c=ink, lw=1)
    right.grid(axis="x", color=grid)
    right.set_xlim(-2.75, 14.75)
    right.set_xticks([0, 4, 8, 12])
    right.set_xlabel("Mean per galaxy (arcsec)", labelpad=7)
    right.set_ylim(-0.56, 3.58)
    right.set_yticks([])
    labels = [
        ("holdout", "<50 km/s", "Held out"),
        ("main", "50–350 km/s", "Initial sample"),
        ("optical", "50–350 km/s", "SDSS velocities"),
        ("projected", "1500–4000 km/s", "Projection control"),
    ]
    if "optical" not in stats:
        labels.pop(2)
    for i, (key, head, sub) in enumerate(labels):
        y = 3 - i
        right.text(
            -3.18, y + 0.1, head, fontsize=9.3, weight="bold", ha="right", va="center"
        )
        right.text(
            -3.18, y - 0.15, sub, fontsize=8.9, color=faint, ha="right", va="center"
        )
        if y:
            right.axhline(y - 0.5, c=grid, lw=0.7)
        for suffix, delta, color, marker in [
            ("", 0.14, green, "o"),
            ("_wide", -0.14, faint, "D"),
        ]:
            p = stats[key + suffix]["R"]
            m = p["mean"]
            low, high = p["ci"]
            right.errorbar(
                [m],
                [y + delta],
                xerr=[[m - low], [high - m]],
                color=color,
                fmt=marker,
                markersize=6.7 if not suffix else 5,
                elinewidth=2.1,
                capsize=3,
                markerfacecolor=color if not suffix else "white",
            )
    fig.text(0.518, 0.121, "●  3.5′ to <7′", color=green, weight="bold", fontsize=10)
    fig.text(0.66, 0.121, "◇  7′ to 30′", color=faint, weight="bold", fontsize=10)
    fig.text(0.783, 0.121, "95% pair bootstrap", color=faint, fontsize=9.7)
    m = stats["holdout"]["net_pct"]
    fig.text(
        0.04,
        0.052,
        f"The mean reduction in angular separation for the held-out pairs is {m['mean']:.1f}% "
        f"(95% interval {m['ci'][0]:.1f}–{m['ci'][1]:.1f}%).",
        color=ink,
        fontsize=11,
        weight="bold",
    )
    fig.savefig(output, dpi=134, facecolor="white", metadata={"Software": "Matplotlib"})
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("alfalfa-results"))
    parser.add_argument("--output", type=Path, default=Path("pair-centroids.png"))
    args = parser.parse_args()
    plot(args.input, args.output)
