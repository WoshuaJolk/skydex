"""Figure with common-scale, true-radius disks and the sequence of events."""

from verify import Model, astrom, dot, mag, M, E, L
from double import OUT, PLANETS
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle
from matplotlib.lines import Line2D
import numpy as np
import pandas as pd


def offsets(mode):
    model = Model(astrom(), mode=mode)
    t = np.array([32004.0])
    for _ in range(6):
        p, r = model.shape(t, "mutual")
        dv = (model.shape(t + 1, "mutual")[0] - model.shape(t - 1, "mutual")[0]) / 2
        t = t - dot(p, dv) / dot(dv, dv)
    # Earth at the origin, north up, east left
    a = -model.directions(t)[1][0]
    east = np.cross([0.0, 0.0, 1.0], a)
    east /= mag(east)
    north = np.cross(a, east)
    return np.array([p[0] @ east, -p[0] @ north]), np.array(
        [dv[0] @ east, -dv[0] @ north]
    )


bg = "#0b1426"
fg = "#f5fbff"
sub = "#bdd0e5"
earth = "#096779"
mercury = "#452140"
sun = "#ffcd78"
moon = "#c6d7e5"
fig = plt.figure(figsize=(10.4, 8.1), facecolor=bg)


def label(x, y, t, size=11, color=fg, bold=False, ha="left"):
    fig.text(
        x,
        y,
        t,
        fontsize=size,
        color=color,
        fontweight="bold" if bold else "normal",
        ha=ha,
        va="center",
    )


label(0.053, 0.95, "07 NOV 2039   /   SOLAR EMISSION", 11, sun, True)
label(0.947, 0.95, "GAIA DR4   33727794061085696", 11, sub, True, "right")
label(0.05, 0.884, "Earth hides part of Mercury", 29, fg, True)
label(
    0.053,
    0.824,
    "At this alignment, the line of sight meets Mercury and then Earth 337 seconds later.",
    13,
    sub,
)
for i, (mode, title, cap) in enumerate(
    [
        ("instant", "Both at one instant", "250 km gap"),
        ("normal", "Account for light travel", "2,318 km overlap"),
    ]
):
    x = 0.053 + i * 0.46
    ax = fig.add_axes([x, 0.453, 0.434, 0.293])
    xy, dv = offsets(mode)
    ax.set_xlim(-19800, 15600)
    ax.set_ylim(-11000, 7600)
    ax.set_aspect("equal")
    ax.add_patch(Rectangle((-19800, -11000), 35400, 18600, color=sun))
    ax.plot(
        *np.stack([xy - 1000 * dv, xy + 1000 * dv], axis=1),
        c=mercury,
        alpha=0.6,
        ls="--",
        lw=1.1,
        zorder=1,
    )
    ax.add_patch(
        Circle(xy, PLANETS[M][1], facecolor=mercury, edgecolor="none", zorder=2)
    )
    ax.add_patch(
        Circle((0.0, 0.0), PLANETS[E][1], facecolor=earth, edgecolor="none", zorder=3)
    )
    if i == 1:
        ax.add_patch(
            Circle(
                xy,
                PLANETS[M][1],
                facecolor="none",
                edgecolor=fg,
                ls=":",
                lw=1.4,
                zorder=4,
            )
        )
    ax.text(
        0,
        0,
        "Earth",
        ha="center",
        va="center",
        weight="bold",
        color=fg,
        fontsize=11,
        zorder=5,
    )
    ax.text(
        8590,
        -9150 if i == 0 else -7850,
        "Mercury",
        color=mercury,
        fontsize=10.6,
        weight="bold",
    )
    ax.plot([-17900, -12900], [5200, 5200], color=mercury, lw=2.3)
    ax.text(-17900, 3550, "5,000 km", color=mercury, fontsize=10)
    ax.axis("off")
    label(x, 0.774, title, 13, fg, True)
    label(x + 0.434, 0.774, cap, 12, sun, True, "right")
label(
    0.053,
    0.422,
    "Each panel shows its own closest approach. The dotted outline marks the hidden part of Mercury.",
    10.8,
    sub,
)
fig.add_artist(Line2D([0.053, 0.947], [0.391, 0.391], lw=0.8, color="#374e67"))
label(0.053, 0.345, "Three transits, then a seven-minute overlap", 17, fg, True)
dat = pd.read_csv(OUT / "focus_dr4.csv").set_index(["pair", "event"])
t0 = dat.loc[("Mercury-Earth", "mid"), "seconds"]


def event(key, contact):
    return (dat.loc[(key, contact), "seconds"] - t0) / 3600


ax = fig.add_axes([0.187, 0.115, 0.755, 0.185], facecolor=bg)
ax.set_xlim(-9.12, 3.15)
ax.set_ylim(-0.48, 3.46)
for i, (key, name, color) in enumerate(
    [
        ("Sun-Moon", L, moon),
        ("Sun-Earth", E, "#2ad0c5"),
        ("Sun-Mercury", M, "#bf8eef"),
        ("Mercury-Earth", "Occultation", sun),
    ]
):
    p = event(key, "T1")
    q = event(key, "T4")
    ax.barh(3 - i, q - p, left=p, height=0.4, color=color)
    ax.text(
        -9.38,
        3 - i,
        name,
        ha="right",
        va="center",
        fontsize=11.4,
        color=color,
        fontweight="bold",
    )
xt = event("Sun-Mercury", "T1")
yt = event("Sun-Moon", "T4")
ax.axvspan(xt, yt, alpha=0.13, color=fg)
ax.plot([xt, xt], [0.67, 3.35], color=fg, alpha=0.7, lw=0.7)
ax.plot([yt, yt], [0.67, 3.35], color=fg, alpha=0.7, lw=0.7)
ax.text(
    (xt + yt) / 2,
    0,
    "85.7 min",
    color=fg,
    fontsize=10.7,
    ha="center",
    va="center",
    weight="bold",
)
ax.text(
    0.25, 0, "7.15 min", color=sun, fontsize=11, ha="left", va="center", weight="bold"
)
ax.set_xticks(np.arange(-9, 4, 1))
ax.tick_params(axis="x", colors=sub, length=0, pad=7, labelsize=10.5)
ax.set_yticks([])
for spine in ax.spines.values():
    spine.set_visible(False)
ax.grid(axis="x", alpha=0.12)
label(
    0.053,
    0.036,
    "Hours at the stellar position relative to maximum overlap   ·   Gaia DR4 and JPL DE440s model",
    10.7,
    sub,
)
fig.savefig(OUT / "occultation.png", dpi=130)
