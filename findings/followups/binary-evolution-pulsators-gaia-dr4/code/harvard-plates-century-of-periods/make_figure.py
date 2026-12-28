"""Draws the figure from periods.json (run periods.py first).
usage: uv run --with numpy,matplotlib,pillow python make_figure.py figure.webp"""
import json
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BL, OR, INK, GR = "#257de0", "#f47230", "#191919", "#666666"
plt.rcParams.update({"font.size": 11, "axes.edgecolor": "#bbbbbb", "axes.labelcolor": GR, "xtick.color": GR, "ytick.color": GR,
                     "text.color": INK, "axes.spines.top": False, "axes.spines.right": False, "font.family": "DejaVu Sans"})
J = json.load(open("periods.json"))
fig, axes = plt.subplots(1, 3, figsize=(12.4, 5.6), dpi=125, sharey=True)
fig.subplots_adjust(left=0.062, right=0.985, top=0.8, bottom=0.165, wspace=0.09)
for ax, star, name in zip(axes, ("v1047cas", "v0739pup", "tsex"), ("V1047 Cas", "V0739 Pup", "T Sex, for comparison")):
    o = J[star]
    ax.axhline(0, color=GR, lw=1.5, ls=(0, (6, 4)), zorder=1)
    for mean, v, e, a, b in o["blocks"] if star != "tsex" else ():
        ax.plot([a, b], [v, v], color=BL, lw=7, alpha=0.22, solid_capstyle="butt", zorder=2)
    for key, c, m in (("windows", BL, "o"), ("modern", OR, "s")):
        for mean, v, e, *_ in o[key]:
            ax.errorbar(mean, v, e, fmt=m, color=c, ms=8, mec="white", mew=1.5, elinewidth=1.6, zorder=4)
    ax.set_title(name, loc="left", fontsize=12, color=INK, weight="bold")
    ax.set_xlim(1886, 2031)
    ax.set_xticks([1900, 1925, 1950, 1975, 2000, 2025])
    ax.grid(axis="y", color="#eeeeee", lw=0.8)
    ax.set_axisbelow(True)
    ax.set_xlabel("year")
    if star != "tsex":
        slope, y0 = (0.105, 2022.8) if star == "v1047cas" else (0.121, 2022.7)
        x = np.array([y0 - 5.6 / slope, y0])
        ax.plot(x, slope * (y0 - x), color=INK, lw=1.6, zorder=1)
        ax.annotate("if the rate since 2018\nhad always held", (x[0], 5.55), xytext=(-5, 0), textcoords="offset points", fontsize=9.5, va="top", ha="right")
axes[0].set_ylim(-7.3, 5.8)
axes[0].set_ylabel("period, seconds longer than in 2018-2026")
axes[2].text(1888, 0.2, "period of 2018-2026", fontsize=9.5, color=GR)
h = [plt.Line2D([], [], marker="o", ls="", color=BL, ms=8), plt.Line2D([], [], color=BL, lw=7, alpha=0.22), plt.Line2D([], [], marker="s", ls="", color=OR, ms=8)]
axes[0].legend(h, ["Harvard plates, short windows", "Harvard plates, one long block", "ASAS-SN (ASAS-3 in 2005)"], frameon=False, loc="lower left", fontsize=9.5, handletextpad=0.6)
fig.text(0.062, 0.945, "Around 1910 each pulse took about 3.5 seconds longer in both stars; the fall since was uneven", fontsize=14.5, weight="bold", va="center")
fig.text(0.062, 0.895, "T Sex, an ordinary star measured the same way, changed by more and in the other direction", fontsize=11, color=GR, va="center")
fig.savefig(sys.argv[1], pil_kwargs=dict(quality=88, method=6) if sys.argv[1].endswith("webp") else {})
