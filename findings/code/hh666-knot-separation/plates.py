"""Render the registered O3 cutouts and the full-field locator with measured opening."""

import numpy as np
from scipy.ndimage import gaussian_filter
from matplotlib import pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from PIL import Image
from astropy.time import Time
from measure import align, ACS, times, read, boxes, axis, DELTA

palette = LinearSegmentedColormap.from_list(
    "Carina",
    ["#04091a", "#112039", "#2a445b", "#6e7781", "#bc8a62", "#ffca85", "#fff6d7"],
)


def stamp(v):
    # Single physical intensity scale across all three ACS epochs.
    return np.clip(
        np.arcsinh((gaussian_filter(v, 0.82) - 0.80) * 3.8)
        / np.arcsinh((1.94 - 0.80) * 3.8),
        0,
        1,
    )


def draw(maps):
    x, y, *_ = boxes["O3"] - DELTA
    for n in ACS:
        square = maps[n][y - 30 : y + 31, x - 30 : x + 31]
        assert np.all(np.isfinite(square))
        rgb = palette(stamp(square)[::-1], bytes=True)[:, :, :3]
        Image.fromarray(rgb).resize((512, 512), Image.Resampling.LANCZOS).save(
            n + ".webp", quality=92, method=6
        )

    fig = plt.figure(figsize=(8, 8), dpi=138, facecolor="#071020")
    warm = "#ffcc87"
    blue = "#9fdff4"
    pale = "#f7fbfd"
    muted = "#b7cada"
    ax = fig.add_axes([0, 0.49, 1, 0.50])
    v = gaussian_filter(maps["E25"], 1.0)
    # Local contrast enhancement for the orientation map only.
    v = v + 0.5 * (v - gaussian_filter(v, 10))
    ax.imshow(
        v,
        cmap=palette,
        vmin=0.51,
        vmax=1.62,
        origin="lower",
        extent=(499.5, 1499.5, 749.5, 1349.5),
    )
    ax.set_xlim(605, 1405)
    ax.set_ylim(873, 1273)
    ax.axis("off")
    for key in ["M3", "O3"]:
        x, y, hx, hy = boxes[key]
        ax.add_patch(plt.Circle((x, y), 25.0, fill=False, lw=1.25, color=blue))
        ax.annotate(
            key,
            xy=(x, y + 25),
            xytext=(x, y + 38),
            color=blue,
            weight="bold",
            ha="center",
            fontsize=15,
        )
    ax.plot([1264, 1364], [930, 930], color=pale, lw=2)
    ax.text(1314, 943, "5″", color=pale, fontsize=13, ha="center")
    ax.text(
        631, 1234, "HST / ACS    F658N    2025", fontsize=12, weight="bold", color=pale
    )
    ax.text(631, 1198, "N up    E left", color=pale, fontsize=11)
    ax = fig.add_axes([0.105, 0.079, 0.842, 0.30], facecolor="#071020")
    fig.text(
        0.105,
        0.42,
        "Change in separation from 2014",
        fontsize=17,
        color=pale,
        weight="bold",
    )
    fig.text(
        0.105,
        0.384,
        "Milliarcseconds along the line joining the two knots",
        fontsize=11.8,
        color=muted,
    )
    ax.set(
        xlim=(2003, 2028),
        ylim=(-345, 410),
        xticks=[2005, 2010, 2015, 2020, 2025],
        yticks=[-200, 0, 200],
    )
    ax.tick_params(length=0, labelsize=11.5, colors=muted, pad=6)
    ax.spines[:].set_visible(False)
    ax.grid(axis="y", color="#254058", lw=1)
    years = {k: Time(t, format="mjd").decimalyear for k, t in times.items()}
    line = np.array([2004.5, 2027])
    slope = axis("M3", "O3") @ np.array([221, 86]) / 8.9
    ax.plot(line, slope * (line - years["E14"]), ls=(0, (4, 3)), color=muted, lw=1.8)
    points = {
        r["target"]: float(r["projected_mas"])
        for r in read("motions.csv")
        if r["pair"] == "M3-O3" and r["template"] == "E14"
    }
    points["E14"] = 0.0
    for k in [*ACS, "W01", "W03"]:
        ax.scatter(
            years[k],
            points[k],
            s=73 if k in ACS else 34,
            marker="o" if k in ACS else "D",
            color=warm if k in ACS else blue,
            edgecolor="#071020",
            linewidth=0.8,
            zorder=5,
        )

    def label(tag):
        return f"{points[tag]:+.0f}".replace("-", "−")

    ax.text(2004.35, -327, label("E05"), color=warm, fontsize=13, weight="bold")
    ax.text(
        2025.6, 119, label("E25"), color=warm, fontsize=13, weight="bold", ha="center"
    )
    ax.text(2004, 330, "●  ACS    F658N", fontsize=11.5, color=warm)
    ax.text(2004, 239, "◆  WFC3    F656N", fontsize=11.5, color=blue)
    ax.text(2010.1, -279, label("W01") + ", " + label("W03"), color=blue, fontsize=12)
    ax.plot([2016, 2017.75], [-302, -302], color=muted, ls=(0, (4, 3)), lw=1.8)
    ax.text(2018.15, -320, "Reiter et al. (2015) rate", color=muted, fontsize=10.8)
    fig.canvas.draw()
    Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[:, :, :3]).save(
        "overview.webp", method=6, quality=90
    )
    plt.close(fig)


if __name__ == "__main__":
    draw(align())
