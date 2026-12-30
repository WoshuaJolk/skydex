"""Draws the picture (numpy, matplotlib, Pillow): python3 figure.py OUT.webp"""
import csv
import io
import os
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
rows = lambda f: list(csv.DictReader(open(os.path.join(HERE, f), newline="")))
INK, SOFT, GREY, BLUE, ORANGE = "#191919", "#666666", "#c4c4c4", "#257de0", "#f47230"
plt.rcParams.update({"font.family": "sans-serif", "font.size": 13, "text.color": INK, "axes.labelcolor": SOFT,
                     "xtick.color": SOFT, "ytick.color": SOFT, "axes.edgecolor": "#d0d0d0"})

P = rows("pairs.csv")
below = sum(float(p["gain"]) < 0 for p in P)
false = [p for p in P if p["passes"] == "yes"]
rest = [p for p in P if p["passes"] != "yes" and float(p["gain"]) >= 0]
eleven = rows("delays.csv")

fig, ax = plt.subplots(figsize=(10, 6.2), dpi=120)
ax.scatter([float(p["delay_days"]) for p in rest], [float(p["gain"]) for p in rest], s=9, color=GREY, lw=0, zorder=2,
           label="Random pairs that fail a rule")
ax.scatter([float(p["delay_days"]) for p in false], [float(p["gain"]) for p in false], s=85, color=BLUE, marker="s",
           edgecolor="white", lw=1.2, zorder=4, label="Random pairs that pass (%d of 4,000)" % len(false))
ax.scatter([float(r["printed_days"]) for r in eleven], [float(r["printed_gain"]) for r in eleven], s=95, color=ORANGE,
           edgecolor="white", lw=1.2, zorder=5, label="The page's eleven")
place = {"D01": (11, -4, "left"), "D02": (-11, -4, "right"), "D03": (10, 3, "left"), "D04": (0, 11, "center"),
         "D05": (-10, -4, "right"), "D06": (-9, 5, "right"), "D07": (11, -4, "left"), "D08": (9, -9, "left"),
         "D09": (11, -4, "left"), "D10": (0, -20, "center"), "D11": (0, 11, "center")}
for r in eleven:
    x, y, side = place[r["id"]]
    ax.annotate(r["id"], (float(r["printed_days"]), float(r["printed_gain"])), xytext=(x, y),
                textcoords="offset points", ha=side, fontsize=11, zorder=6)
ax.axhline(9.5, color=SOFT, lw=1, ls=(0, (4, 3)), zorder=3)
ax.text(-538, 8.75, "the page's limit: 9.5 or more", fontsize=11, color=SOFT, ha="left", zorder=3)
ax.set_xlim(-545, 545)
ax.set_ylim(0, 17.5)
ax.set_yticks(range(0, 16, 5))
ax.set_xlabel("Best delay between the two light curves (days)")
ax.set_ylabel("Better than two unrelated curves by (ln likelihood)")
ax.grid(axis="y", color="#ececec", lw=0.8)
ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.075, 0.915), ncol=3, frameon=False,
           fontsize=11, handletextpad=0.3, columnspacing=1.4)
fig.text(0.082, 0.945, "Hardly any pair of two different quasars reaches the page's limit", fontsize=14.5, weight="bold")
fig.subplots_adjust(left=0.085, right=0.975, top=0.85, bottom=0.11)
b = io.BytesIO()
fig.savefig(b, format="png")
Image.open(b).convert("RGB").save(sys.argv[1], "WEBP", quality=88, method=6)
print("random pairs below zero, not drawn:", below, "|", os.path.getsize(sys.argv[1]) // 1000, "KB")
