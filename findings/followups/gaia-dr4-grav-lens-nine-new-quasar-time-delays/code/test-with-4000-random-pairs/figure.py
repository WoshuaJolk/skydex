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

lens = {r["gaia_lens"]: r["class"] for r in rows("curves.csv")}
P = [p for p in rows("pairs.csv") if "unclassified pair" not in (lens[p["first_lens"]], lens[p["second_lens"]])]
below = sum(float(p["gain"]) < 0 for p in P)
false = [p for p in P if p["rules_passed"] == "6"]
rest = [p for p in P if p["rules_passed"] != "6" and float(p["gain"]) >= 0]
nine = rows("nine.csv")

fig, ax = plt.subplots(figsize=(10, 6.2), dpi=120)
ax.scatter([float(p["shift_days"]) for p in rest], [float(p["gain"]) for p in rest], s=9, color=GREY, lw=0, zorder=2,
           label="Random pairs that fail a rule")
ax.scatter([float(p["shift_days"]) for p in false], [float(p["gain"]) for p in false], s=85, color=BLUE, marker="s",
           edgecolor="white", lw=1.2, zorder=4, clip_on=False, label="Random pairs that pass all six rules (%d of 2,936)" % len(false))
ax.scatter([float(r["rebuilt_days"]) for r in nine], [float(r["rebuilt_gain"]) for r in nine], s=95, color=ORANGE,
           edgecolor="white", lw=1.2, zorder=5, label="The page's nine")
place = {"J1033-8249": (0, 11, "center"), "J0907+6224": (0, 11, "center"), "J1550+0221": (10, -14, "left"),
         "SDSS J1322+1052": (10, -4, "left"), "DES J0245-0556": (-2, -20, "left"), "J0140-1152": (-10, -5, "right"),
         "WGA J0146-1133": (-10, 5, "right"), "SDSS J1406+6126": (0, 11, "center"), "KiDS J2307-3039": (-2, 10, "left")}
for r in nine:
    x, y, side = place[r["name"]]
    ax.annotate(r["name"].split()[-1], (float(r["rebuilt_days"]), float(r["rebuilt_gain"])), xytext=(x, y),
                textcoords="offset points", ha=side, fontsize=11, zorder=6)
ax.axhline(8, color=SOFT, lw=1, ls=(0, (4, 3)), zorder=3)
ax.text(-445, 8.25, "first rule: 8 or more", fontsize=11, color=SOFT, ha="left",
        bbox=dict(facecolor="white", edgecolor="none", pad=1.5), zorder=3)
ax.set_xlim(-455, 455)
ax.set_ylim(0, 20)
ax.set_yticks(range(0, 21, 5))
ax.set_xlabel("Best shift between the two light curves (days)")
ax.set_ylabel("Better than two unrelated curves by (ln likelihood)")
ax.grid(axis="y", color="#ececec", lw=0.8)
ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(0.075, 0.915), ncol=3, frameon=False,
           fontsize=11, handletextpad=0.3, columnspacing=1.4)
fig.text(0.082, 0.945, "Curves of two different quasars seldom pass, and mostly with long shifts", fontsize=14.5, weight="bold")
fig.subplots_adjust(left=0.085, right=0.975, top=0.85, bottom=0.11)
b = io.BytesIO()
fig.savefig(b, format="png")
Image.open(b).convert("RGB").save(sys.argv[1], "WEBP", quality=88, method=6)
print("random pairs below zero, not drawn:", below, "| above 20:", sum(float(p["gain"]) > 20 for p in rest),
      "|", os.path.getsize(sys.argv[1]) // 1000, "KB")
