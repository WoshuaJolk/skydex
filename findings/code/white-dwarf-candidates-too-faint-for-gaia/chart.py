"""chart.py OUT.webp: how bright the stars are that Sloan saw on their way, with and without a motion in Gaia. Needs matplotlib and Pillow."""
import csv
import io
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, GRID, BLUE, GRAY = "#191919", "#666666", "#e3e3e3", "#257de0", "#b9b9b9"
read = lambda name: list(csv.DictReader(open(os.path.join(HERE, name), newline="")))
bins = [r for r in read("brightness.csv") if 17 <= float(r["red_magnitude_from"]) < 22.75]
stars = read("stars.csv")
clear = [float(s["red_magnitude"]) for s in stars if "white dwarf" in s["spectrum"]]
x = [float(r["red_magnitude_from"]) + .125 for r in bins]
gaia = [int(r["motion_in_gaia_dr4"]) for r in bins]
ours = [int(r["no_motion_in_gaia"]) for r in bins]

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 25, "axes.edgecolor": SOFT, "text.color": INK,
                     "axes.labelcolor": INK, "xtick.color": SOFT, "ytick.color": SOFT})
fig, a = plt.subplots(figsize=(10.8, 10.2))
a.bar(x, gaia, .22, color=GRAY)
a.bar(x, ours, .22, bottom=[g + (2 if g and o else 0) for g, o in zip(gaia, ours)], color=BLUE)
a.vlines(clear, -20, -6, color=INK, lw=3.5)
a.set(xlim=(16.95, 22.8), ylim=(-25, 262), xticks=(17, 18, 19, 20, 21, 22), yticks=(0, 50, 100, 150, 200, 250))
a.axhline(0, color=SOFT, lw=1.5)
a.set_ylabel("Stars in each step of brightness")
a.set_xlabel("Red magnitude (fainter to the right)", labelpad=12)
a.text(17.55, 199, "Gaia knows\ntheir motion:\n%s" % format(sum(int(r["motion_in_gaia_dr4"]) for r in read("brightness.csv")), ","), ha="left", va="center", linespacing=1.25)
a.text(21.4, 199, "too faint\nfor Gaia:\n%d" % len(stars), ha="left", va="center", fontweight="bold", linespacing=1.25)
a.text(20.8, -13, "%d with a clear spectrum:" % len(clear), ha="right", va="center", fontsize=22)
for left, color in ((17.35, GRAY), (21.2, BLUE)):
    a.scatter([left], [213], s=330, marker="s", color=color, zorder=4)
a.set_title("White dwarf candidates seen moving", loc="left", fontsize=30, fontweight="bold", pad=18)
a.grid(axis="y", color=GRID, lw=1)
a.set_axisbelow(True)
for side in ("top", "right", "left", "bottom"):
    a.spines[side].set_visible(False)
a.tick_params(length=0)
fig.tight_layout()
buffer = io.BytesIO()
fig.savefig(buffer, dpi=100, facecolor="white")
Image.open(buffer).convert("RGB").save(sys.argv[1], "WEBP", quality=88, method=6)
