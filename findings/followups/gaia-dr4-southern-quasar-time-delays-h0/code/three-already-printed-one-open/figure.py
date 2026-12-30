"""Draws the picture (matplotlib, Pillow): python3 figure.py OUT.webp"""
import csv
import io
import math
import os
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
rows = lambda f: list(csv.DictReader(open(os.path.join(HERE, f), newline="")))
INK, SOFT, BLUE, ORANGE, AQUA = "#191919", "#666666", "#257de0", "#f47230", "#00b894"
plt.rcParams.update({"font.family": "sans-serif", "font.size": 12, "text.color": INK, "axes.labelcolor": SOFT,
                     "xtick.color": SOFT, "ytick.color": SOFT, "axes.edgecolor": "#d0d0d0"})
five, profile = rows("delays.csv"), rows("profile.csv")
fig, axes = plt.subplots(5, 1, figsize=(10, 7.6), dpi=120, sharex=True)
for ax, r in zip(axes, five):
    P = [p for p in profile if p["name"] == r["name"]]
    x = [int(p["delay_days"]) for p in P]
    both = [[math.exp(float(p[k])) for p in P] for k in ("ln_likelihood_line", "ln_likelihood_curve")]
    y = [a / sum(both[0]) + b / sum(both[1]) for a, b in zip(*both)]   # both kinds of slow drift, same weight
    y = [v / max(y) for v in y]
    ax.fill_between(x, 0, y, color=BLUE, alpha=0.18, lw=0)
    ax.plot(x, y, color=BLUE, lw=2, label="Our own fit: how likely each delay is")
    ax.errorbar([float(r["page_days"])], [1.22], xerr=[float(r["page_error"])], fmt="o", ms=8, color=ORANGE, lw=2, label="The page")
    if r["raiteri_days"]:
        ax.errorbar([float(r["raiteri_days"])], [1.45], xerr=[float(r["raiteri_error"])], fmt="s", ms=7.5, color=AQUA, lw=2,
                    label="Raiteri and others 2026")
    ax.text(-97, 0.9, r["name"], fontsize=13, weight="bold", va="center")
    if not r["raiteri_days"]:
        ax.text(-97, 0.55, "not in Raiteri and others", fontsize=10.5, color=SOFT, va="center")
    ax.set_ylim(0, 1.62)
    ax.set_xlim(-100, 150)
    ax.set_yticks([])
    ax.grid(axis="x", color="#ececec", lw=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
axes[-1].set_xlabel("Delay of the second image behind the first (days)")
h, l = axes[0].get_legend_handles_labels()
fig.legend(h, l, loc="upper left", bbox_to_anchor=(0.02, 0.945), ncol=3, frameon=False, fontsize=11.5, columnspacing=1.8)
fig.text(0.03, 0.955, "Four of the page's delays sit where our own fit puts them, J1206-2543 sits at the edge", fontsize=13.5, weight="bold")
fig.subplots_adjust(left=0.03, right=0.98, top=0.895, bottom=0.075, hspace=0.12)
b = io.BytesIO()
fig.savefig(b, format="png")
Image.open(b).convert("RGB").save(sys.argv[1], "WEBP", quality=88, method=6)
print(os.path.getsize(sys.argv[1]) // 1000, "KB")
