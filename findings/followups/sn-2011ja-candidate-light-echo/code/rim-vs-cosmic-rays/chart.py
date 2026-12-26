"""Diagnostic: how the cosmic-ray mask changes the knot and the ring."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from measure import S, CENTER, LO, KNOT, polar, aperture, shift_proxy
from archive import OUT


def draw(st, bundles, images, rows):
    ink = "#122636"
    grey = "#526775"
    blue = "#136da6"
    orange = "#bc4e12"
    plt.rcParams.update(
        {
            "font.size": 10,
            "font.family": "DejaVu Sans",
            "text.color": ink,
            "axes.labelcolor": ink,
            "xtick.color": grey,
            "ytick.color": grey,
        }
    )
    fig = plt.figure(figsize=(11.2, 8), facecolor="white")
    fig.text(
        0.048,
        0.949,
        "SN 2011ja   /   Testing the spot inside the ring",
        weight="bold",
        fontsize=18,
    )
    fig.text(
        0.048,
        0.904,
        "HST WFC3/UVIS   •   F555W   •   15 Aug 2022 and 19–20 Dec 2023   •   North up, east left",
        fontsize=11,
        color=grey,
    )
    # Same physical sky coordinates in the two difference panels.
    c = CENTER - LO
    k = KNOT - LO
    for j, (pad, label) in enumerate(
        [(0.0, "Original difference"), (1.5, "Wider cosmic-ray mask")]
    ):
        ax = fig.add_axes([0.048 + j * 0.302, 0.467, 0.281, 0.3935])
        z = images[pad][2] * 1000
        ax.imshow(
            z,
            origin="lower",
            cmap="RdBu_r",
            vmin=-6.0,
            vmax=6.0,
            interpolation="bilinear",
        )
        ax.add_patch(plt.Circle(k, 3.55, edgecolor="#18232d", lw=1.45, fill=False))
        ax.add_patch(
            plt.Circle(
                c,
                18.25,
                edgecolor="#18232d",
                lw=0.8,
                ls=(0, (3, 3)),
                fill=False,
                alpha=0.83,
            )
        )
        ax.set(xlim=[c[0] - 26, c[0] + 26], ylim=[c[1] - 26, c[1] + 26])
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_title(label, loc="left", fontsize=11, weight="bold", pad=7)
        for spine in ax.spines.values():
            spine.set_visible(False)
        ax.plot([c[0] - 22, c[0] - 22 + 500.0 / S], [c[1] - 22] * 2, color=ink, lw=2)
        ax.text(c[0] - 22, c[1] - 20, "0.5″", fontsize=9, weight="bold")
        flux = aperture(z, k)
        ax.text(
            0,
            -0.082,
            f"Spot aperture    {flux:+.0f} nJy",
            transform=ax.transAxes,
            fontsize=11,
            weight="bold",
        )
    # Direct comparison in calibrated detector space.
    d = bundles[0]["det"][0]
    ax = fig.add_axes([0.666, 0.467, 0.281, 0.3935])
    x = (d["gx"] - KNOT[0]) * S
    y = (d["gy"] - KNOT[1]) * S
    mask = np.hypot(x, y) < 4 * S
    cr = mask & ((d["dq"] & 4096) > 0)
    show = mask & ~cr
    ax.scatter(x[show], y[show], s=35, c="#aabcc6", label="Other pixel")
    ax.scatter(
        x[cr], y[cr], s=55, marker="x", lw=2, color=orange, label="Cosmic ray flag"
    )
    ax.add_patch(plt.Circle((0, 0), 2 * S, edgecolor=ink, lw=1, fill=False))
    ax.set(xlim=(-176, 176), ylim=(-176, 176), aspect="equal")
    ax.set_title("First 2022 exposure", loc="left", fontsize=11, weight="bold", pad=7)
    ax.set_facecolor("#f3f6f7")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.text(
        0,
        -0.082,
        "14 of 48 pixels flagged",
        color=orange,
        transform=ax.transAxes,
        fontsize=11,
        weight="bold",
    )
    fig.text(0.048, 0.393, "2023 minus 2022", fontsize=10, weight="bold")
    fig.text(0.194, 0.393, "Blue faded", fontsize=10, color=blue, weight="bold")
    fig.text(
        0.288, 0.393, "Red brightened", fontsize=10, color="#b42a2a", weight="bold"
    )
    fig.text(0.666, 0.393, "× marks a cosmic-ray flag", color=grey, fontsize=10)
    # Histogram of controls and optical radial statistic on the same two visits.
    xx = np.linspace(10.75, 25.75, 121)
    ax = fig.add_axes([0.089, 0.088, 0.385, 0.224])
    ax.axhline(0, c="#abb8bf", lw=0.95)
    ax.axvline(18.25 * S / 1000, c="#abb8bf", lw=0.95, ls="--")
    for pad, color, ls, label in [
        (0.0, orange, "-", "Original"),
        (1.5, blue, "--", "Wider mask"),
    ]:
        z = np.median(polar(images[pad][2], c, xx), axis=1) * 1000
        ax.plot(xx * S / 1000, z, lw=2.5, c=color, ls=ls, label=label)
    ax.set(
        xlabel="Distance from ring centre (arcsec)",
        ylabel="Median change (nJy / pixel)",
        xlim=(0.428, 1.02),
    )
    ax.set_title(
        "Rim signal survives masking", loc="left", fontsize=12, weight="bold", pad=9
    )
    ax.legend(frameon=False, fontsize=9, loc="upper left")
    ax2 = fig.add_axes([0.564, 0.088, 0.382, 0.224])
    bins = np.arange(-25, 56, 3)
    for index, color, label in [(4, "#849baa", "Fixed"), (5, "#9ac8dc", "+30 mas")]:
        ax2.hist(
            rows[:, index],
            bins=bins,
            color=color,
            label=label,
            edgecolor="white",
            lw=0.45,
        )
    obs = shift_proxy(*images[1.5])[-1]
    ax2.axvline(obs, c=orange, lw=2.1)
    ax2.text(
        obs + 1,
        ax2.get_ylim()[1] * 0.83,
        "Ring",
        color=orange,
        fontsize=10,
        weight="bold",
    )
    ax2.set_title(
        f"Artificial rings at {len(rows)} nearby positions",
        loc="left",
        fontsize=12,
        weight="bold",
        pad=9,
    )
    ax2.legend(frameon=False, fontsize=9, loc="upper left")
    ax2.set(
        xlabel="Equivalent radial shift (mas)", ylabel="Positions", xlim=(-25, 49)
    )
    for a in [ax, ax2]:
        for name in ["top", "right"]:
            a.spines[name].set_visible(False)
        for name in ["bottom", "left"]:
            a.spines[name].set_color("#b7c6cf")
    fig.savefig(OUT / "mask.webp", dpi=145, pil_kwargs={"quality": 90, "method": 6})
    plt.close(fig)
