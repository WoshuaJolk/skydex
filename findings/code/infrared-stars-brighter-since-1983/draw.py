"""Draws the picture of this entry from nine.csv. Needs matplotlib and pillow. python3 draw.py OUT.webp"""
import csv
import io
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

HERE = Path(__file__).resolve().parent
INK, SOFT, PALE, LINE = "#23231f", "#5a5a54", "#d9d9d3", "#b9b9b2"
OLD, MID, NEW = "#8a8a82", "#eb6834", "#2a78d6"
WHAT = {"V1280 Scorpii": "nova of 2007", "V838 Monocerotis": "two stars merged, 2002", "V445 Puppis": "helium nova, 2000", "FG Sagittae": "burnt-out star, lit again",
        "Sakurai's star": "burnt-out star, lit again", "V2494 Cygni": "young star, long outburst", "WISE J180956.27-330500.2": "giant wrapped in dust", "V583 Cassiopeiae": "giant that makes soot",
        "DZ Crucis": "nova of 2003"}
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 21, "axes.edgecolor": PALE, "text.color": INK, "axes.labelcolor": INK, "xtick.color": SOFT})
with open(HERE / "nine.csv", newline="") as f:
    rows = list(csv.DictReader(f))
number = lambda text: float(text) if text else None
today = lambda r: number(r["akari9"]) or number(r["wise12"])
rows.sort(key=today)

fig, ax = plt.subplots(figsize=(11, 11.5))
for y, r in enumerate(rows):
    if r["iras_list_1983"]:
        old, limit = float(r["iras_list_1983"]), False
    elif r["iras_limit_1983"]:
        old, limit = float(r["iras_limit_1983"]), True
    else:
        old, limit = max(float(r["map_1983"]), 0) + 3 * float(r["map_error"]), True
    mid, faint = number(r["msx_picture_1996"]), not r["msx_list_1996"]
    if mid is not None and faint:
        mid += 3 * float(r["picture_error"])
    left = min(v for v in (old, mid) if v is not None)
    ax.plot([left, today(r)], [y, y], color=LINE, lw=3, zorder=1, solid_capstyle="round")
    for v, color, low, mark in ((old, OLD, limit, "o"), (mid, MID, faint, "s")):
        if v is None:
            continue
        ax.plot([v], [y], mark, ms=15, color=color if not low else "white", mec=color, mew=3, zorder=3)
        if low:
            ax.annotate("", xy=(v * 0.62, y), xytext=(v * 0.89, y), arrowprops=dict(arrowstyle="-|>", color=color, lw=2.6, mutation_scale=20, shrinkA=0, shrinkB=0), zorder=2)
    ax.plot([today(r)], [y], "D", ms=16, color=NEW, mec="white", mew=1.2, zorder=4)
    name = "WISE J1810-3305" if r["star"].startswith("WISE") else r["star"]
    ax.text(0.036, y + 0.02, name, ha="right", va="bottom", fontsize=21, fontweight="bold")
    ax.text(0.036, y - 0.06, WHAT[r["star"]], ha="right", va="top", fontsize=17.5, color=SOFT)
ax.set_xscale("log")
ax.set(xlim=(0.042, 45), ylim=(-0.6, len(rows) - 0.4), yticks=[])
ax.set_xticks([0.1, 1, 10])
ax.set_xticklabels(["0.1", "1", "10"])
ax.minorticks_off()
ax.grid(axis="x", color=PALE, lw=1.2)
ax.set_axisbelow(True)
ax.tick_params(length=0, pad=8)
for side in ("top", "right", "left"):
    ax.spines[side].set_visible(False)
ax.set_xlabel("Infrared brightness in janskys", labelpad=10)
show = [ax.plot([], [], m, ms=15, color=c, mec=c, mew=3, ls="none")[0] for m, c in (("o", OLD), ("s", MID), ("D", NEW))]
low = ax.plot([], [], "o", ms=15, color="white", mec=OLD, mew=3, ls="none")[0]
fig.legend(show + [low], ["1983", "1996", "2006/07", "not seen, at most this"], loc="upper left", bbox_to_anchor=(-0.27, 0.975), ncol=4, frameon=False, handletextpad=0.1, columnspacing=1.1)
fig.text(-0.25, 0.985, "Nine stars that lit up in the infrared", fontsize=27, fontweight="bold", va="bottom")

buffer = io.BytesIO()
fig.savefig(buffer, dpi=100, bbox_inches="tight", facecolor="white", format="png")
picture = Image.open(buffer).convert("RGB")
picture = picture.resize((1100, round(picture.height * 1100 / picture.width)), Image.LANCZOS)
picture.save(sys.argv[1], "WEBP", quality=88, method=6)
print(picture.size)
