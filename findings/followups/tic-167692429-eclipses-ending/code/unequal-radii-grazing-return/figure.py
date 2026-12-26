"""Make the two-panel figure from the supplied machine-readable tables."""

import argparse
from pathlib import Path
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from aperture import curve
from eclipses import rows

HERE = Path(__file__).resolve().parent
NAVY = "#11283f"
MUTED = "#425872"
TEAL = "#007c75"
COPPER = "#bb4924"
BLUE = "#2459a9"
GRID = "#d7e1eb"


def draw(folder, out):
    t = 59289.0857  # first complete S36 secondary
    q = [r for r in rows(HERE, "qlp.csv") if float(r["mjd_mid"]) == t]
    x = np.array([(float(r["mjd_bary"]) - t) * 24 for r in q])
    flux = np.array([float(r["sap_flux"]) for r in q])
    fit = next(r for r in rows(folder, "radii.csv") if float(r["mjd_mid"]) == t)

    def profile(label, h):
        cols = "ratio b speed dt_h amplitude limb baseline slope".split()
        pars = np.array([float(fit[label + c]) for c in cols])
        return curve(pars, h, True)

    forecast = rows(folder, "forecast.csv")
    sub = [r for r in forecast if 20 <= int(r["cycle"]) <= 29]
    z = (
        1 - np.array([float(r["separation_sum_radii"]) for r in sub]).reshape(-1, 10)
    ) * 100
    xs = np.array([float(r["mjd_bary"]) for r in sub[:10]])
    ix = np.array([0, 1, 3, 5, 7, 9])
    dates = [
        f"{int(sub[i]['barycentric_calendar'][8:10])} "
        + ["Jul", "Aug", "Sep", "Oct"][int(sub[i]["barycentric_calendar"][5:7]) - 7]
        for i in ix
    ]
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "text.color": NAVY,
            "axes.labelcolor": MUTED,
            "xtick.color": MUTED,
            "ytick.color": MUTED,
            "font.size": 11,
        }
    )
    fig = plt.figure(figsize=(13, 6.7))
    ax = fig.add_axes([0.080, 0.397, 0.374, 0.349])
    res = fig.add_axes([0.080, 0.18, 0.374, 0.19])
    sky = fig.add_axes([0.566, 0.18, 0.403, 0.566])
    fig.text(
        0.025,
        0.953,
        "TIC 167692429     /     TESS    +    THREE-BODY MODEL",
        fontsize=10,
        weight="bold",
        color=BLUE,
    )
    fig.text(
        0.025,
        0.889,
        "Unequal stars and a possible pause in the fading eclipses",
        size=21,
        weight="bold",
    )
    fig.text(0.080, 0.803, "A   |   The radius ratio", size=14, weight="bold")
    fig.text(0.566, 0.803, "B   |   Model for 2026", size=14, weight="bold")
    fig.text(0.080, 0.766, "TESS sector 36  ·  secondary eclipse", color=MUTED, size=11)
    fig.text(
        0.566,
        0.766,
        "One point per main conjunction  ·  range of refits",
        color=MUTED,
        size=11,
    )
    for a in (ax, res, sky):
        a.spines[:].set_visible(False)
        a.tick_params(length=0, pad=6)
        a.set_axisbelow(True)
        a.grid(axis="y", lw=0.8, color=GRID)
    h = np.linspace(-2.2, 2.2, 300)
    ax.scatter(x, 100 * flux, s=14, c=NAVY, zorder=5, label="QLP")
    for label, color, style, name in [
        ("twin_", COPPER, "--", "Equal radii"),
        ("", TEAL, "-", "Ratio 0.77"),
    ]:
        ax.plot(h, 100 * profile(label, h), color=color, ls=style, lw=2.2, label=name)
        res.plot(
            x,
            1000 * (flux - profile(label, x)),
            color=color,
            lw=1.6,
            ls=style,
            marker="o",
            ms=3.7,
        )
    ax.legend(loc="upper center", ncol=3, frameon=False, fontsize=10, columnspacing=1)
    ax.set(ylim=(63.4, 78.5), ylabel="Flux (%)", yticks=[65, 68, 71, 74])
    res.set(
        ylim=(-10, 10),
        yticks=[-8, 0, 8],
        xlabel="Hours from eclipse center",
        ylabel="Residual (ppt)",
    )
    res.axhline(0, lw=0.8, color=MUTED, zorder=1)
    ax.set_xticks([])
    for a in (ax, res):
        a.set_xlim(-2.15, 2.15)
    sky.axhspan(-2.25, 0, color="#fcf0ec")
    sky.axhline(0, color=COPPER, lw=1.1)
    sky.fill_between(xs, np.min(z, axis=0), np.max(z, axis=0), fc="#a7c7ef", alpha=0.8)
    sky.plot(xs, z[0], color=BLUE, lw=2.1)
    sky.scatter(
        xs,
        z[0],
        s=62,
        c=np.where(z[0] < 0, COPPER, BLUE),
        edgecolor="white",
        lw=1.25,
        zorder=5,
    )
    sky.set(
        ylim=(-2.25, 6),
        xlim=(xs[0] - 5, xs[-1] + 4),
        ylabel="Overlap (% of combined radii)",
        xlabel="Barycentric date",
        yticks=[-2, -1, 0, 1, 2, 3, 4, 5, 6],
    )
    sky.set_xticks(xs[ix], dates, size=10)
    sky.text(
        xs[-1] - 2,
        5.53,
        "23 July    5.65 mmag",
        ha="right",
        fontsize=11,
        weight="bold",
        color=BLUE,
    )
    sky.text(
        xs[-1] - 2,
        4.51,
        "3 August   no overlap",
        ha="right",
        fontsize=11,
        weight="bold",
        color=COPPER,
    )
    sky.text(
        xs[-1] - 2,
        3.52,
        "23 August   0.82 mmag",
        ha="right",
        fontsize=11,
        weight="bold",
        color=BLUE,
    )
    sky.text(xs[3], -1.74, "Disks miss", ha="center", color=COPPER, fontsize=11)
    sky.annotate(
        "Grazing return",
        xy=(xs[3], z[0, 3] + 0.22),
        xytext=(xs[3] + 3, 2.81),
        color=BLUE,
        fontsize=11,
        arrowprops=dict(arrowstyle="-", color=BLUE),
    )
    fig.text(
        0.025,
        0.043,
        "Dots at left are 10-minute aperture samples. At right, the line guides the eye. Sub-millimagnitude events remain unconfirmed.",
        size=10.4,
        color=MUTED,
    )
    fig.savefig(
        out, dpi=130, facecolor="white", pil_kwargs={"quality": 88, "method": 6}
    )
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tables", type=Path, default=HERE)
    parser.add_argument("--output", type=Path, default=Path("figure.webp"))
    args = parser.parse_args()
    draw(args.tables, args.output)
