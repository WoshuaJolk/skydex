"""Rebuild the diagnostic plate directly from calculated orbits and tables."""

import csv
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.collections import LineCollection
from matplotlib.colors import LinearSegmentedColormap
import numpy as np
from family import shoot
from orbit import REFERENCE

INK = "#15263D"
MUTED = "#4B6072"
TEAL = "#007575"
ORANGE = "#BB4D21"
GRID = "#D9E3E7"


def rows(here, name):
    with (here / name).open() as f:
        return list(csv.DictReader(f))


def plot(here):
    family = rows(here, "family.csv")
    rounded = rows(here, "rounded.csv")
    trials = rows(here, "trials.csv")
    example = next(v for v in family if float(v["m"]) == 40)
    u = [float(example[k]) for k in ("x", "yd", "half_time")]
    sol = shoot(40, u, 1.0e-13, REFERENCE, half=False, var=False, dense_output=True)
    t = np.linspace(0, 2 * u[-1], 16001)
    X, Y, P, Q = sol.sol(t)[:4]
    z = (P + 1j * Q) / (X + 1j * Y) + REFERENCE.mu
    print("Rotating path bounds", min(z.real), max(z.real), min(z.imag), max(z.imag))
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "text.color": INK,
            "xtick.color": MUTED,
            "ytick.color": MUTED,
            "axes.labelcolor": INK,
            "axes.labelsize": 11,
            "axes.titlesize": 13,
            "font.size": 11,
        }
    )
    fig = plt.figure(figsize=(13.5, 8.15), dpi=130, facecolor="white")

    def label(x, y, s, size=11, color=INK, weight="normal", **kwargs):
        return fig.text(
            x, y, s, fontsize=size, color=color, weight=weight, va="top", **kwargs
        )

    def rule(x0, y, x1, col=GRID):
        fig.add_artist(
            Line2D([x0, x1], [y, y], transform=fig.transFigure, color=col, lw=1)
        )

    label(0.038, 0.957, "HD 18195    /    THREE-BODY MODEL", 10, TEAL, "bold")
    label(
        0.038,
        0.903,
        "A hypothetical planet takes turns orbiting two stars",
        22,
        INK,
        "bold",
    )
    label(
        0.038,
        0.831,
        "Linear stability changes near 80 Earth masses for one stellar orbit and 73 for the other.",
        12,
        MUTED,
    )
    rule(0.038, 0.766, 0.962)
    label(0.038, 0.728, "Three loops around A, four around B", 14, INK, "bold")
    days = 2 * u[-1] * 101.363 / (2 * np.pi)
    label(
        0.038,
        0.678,
        f"40 Earth masses  ·  one {days:.1f}-day cycle  ·  rotating frame",
        10.5,
        MUTED,
    )
    ax = fig.add_axes([0.035, 0.259, 0.478, 0.368])
    arr = np.column_stack([z.real, z.imag])
    seg = np.stack([arr[:-1], arr[1:]], axis=1)
    cmap = LinearSegmentedColormap.from_list(
        "visit", ["#125582", "#007575", "#0A8A83", "#195784"]
    )
    lc = LineCollection(seg, cmap=cmap, lw=1.65, capstyle="round")
    lc.set_array(t[:-1])
    ax.add_collection(lc)
    ax.axhline(0, color=GRID, zorder=-1, lw=0.85, ls="--")
    ax.set_aspect("equal")
    ax.set_xlim(z.real.min() - 0.065, z.real.max() + 0.065)
    ax.set_ylim(z.imag.min() - 0.05, z.imag.max() + 0.05)
    for pos, star in [(0, "A"), (1, "B")]:
        ax.scatter(pos, 0, s=158, facecolor=INK, edgecolor="white", lw=0.9, zorder=4)
        ax.text(
            pos,
            0,
            star,
            va="center",
            ha="center",
            color="white",
            weight="bold",
            fontsize=8.5,
            zorder=5,
        )
    ax.scatter(
        z[0].real,
        z[0].imag,
        s=50,
        marker="D",
        color=ORANGE,
        edgecolor="white",
        lw=0.9,
        zorder=4,
    )
    for idx in (np.argmax(z.imag), 5350, 10650, np.argmin(z.imag)):
        p, q = arr[idx], arr[idx + 8]
        v = (q - p) / np.linalg.norm(q - p)
        ax.annotate(
            "",
            p + 0.02 * v,
            p - 0.02 * v,
            arrowprops=dict(
                arrowstyle="-|>",
                color=TEAL,
                mutation_scale=15,
                shrinkA=0,
                shrinkB=0,
                lw=1.1,
            ),
        )
    ax.axis("off")
    label(0.038, 0.247, "◆", 10, ORANGE, "bold")
    label(
        0.055,
        0.247,
        "Launch point. The distance between the stars is scaled to one.",
        10,
        MUTED,
    )
    label(0.545, 0.728, "Stability depends on the stellar orbit", 13.5, INK, "bold")
    label(
        0.545,
        0.678,
        "Above 2, small orbital deviations can grow exponentially.",
        10.5,
        MUTED,
    )
    plot_ax = fig.add_axes([0.604, 0.297, 0.348, 0.31])
    plot_ax.axhspan(2, 2.035, color="#FFF1EA")
    plot_ax.axhline(2, color=ORANGE, lw=1.05, ls=(0, (3, 2)))
    plot_ax.grid(axis="y", color=GRID, lw=0.65)
    plot_ax.set_axisbelow(True)
    for group, color, marker, line, name in [
        (family, TEAL, "o", "-", "Ross inputs"),
        (rounded, INK, "s", "--", "Second input set"),
    ]:
        mass, k = np.array([(float(row["m"]), float(row["ias_k1"])) for row in group]).T
        plot_ax.plot(
            mass,
            k,
            color=color,
            lw=2,
            marker=marker,
            markersize=3,
            linestyle=line,
            label=name,
        )
    plot_ax.set_xlim(-1, 117)
    plot_ax.set_ylim(1.85, 2.032)
    plot_ax.set_xticks([0, 20, 40, 60, 80, 100, 115])
    plot_ax.set_yticks([1.86, 1.90, 1.94, 1.98, 2.0, 2.02])
    plot_ax.tick_params(labelsize=9.5, length=0, pad=4)
    plot_ax.spines[:].set_visible(False)
    plot_ax.set_xlabel("Planet mass (Earth masses)", fontsize=10, labelpad=8)
    plot_ax.set_ylabel("Larger planar index", fontsize=10, labelpad=7)
    plot_ax.legend(frameon=False, loc="lower right", fontsize=9.5)
    plot_ax.text(1, 2.014, "UNSTABLE", color=ORANGE, fontsize=8.5, weight="bold")
    rule(0.038, 0.187, 0.962)
    txt = []
    for launch in ("seed", "corrected"):
        row = next(
            v
            for v in trials
            if float(v["m"]) == 40
            and v["launch"] == launch
            and float(v["epsilon"]) == 1e-9
            and float(v["tilt_deg"]) == 0
            and float(v["dv_fraction"]) == 0
        )
        txt.append(f"{int(row['repeats']):,}")
    label(
        0.038,
        0.148,
        f"At 40 Earth masses, the original launch keeps the pattern for {txt[0]} repeats. The adjusted launch completes all {txt[1]} tested.",
        11.5,
        INK,
        "bold",
    )
    label(
        0.038,
        0.085,
        "Newtonian point masses   ·   Initial conditions from S. Ross via R. Pinho   ·   The mass scale depends on the adopted binary parameters.",
        9.5,
        MUTED,
    )
    out = here.parent.parent / "assets" / here.name / "figure.webp"
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, format="webp", pil_kwargs={"lossless": True, "method": 6})
    plt.close(fig)
    print(out.name, out.stat().st_size)
    if out.stat().st_size > 150000:
        raise ValueError("oversized figure")


if __name__ == "__main__":
    plot(Path(__file__).resolve().parent)
