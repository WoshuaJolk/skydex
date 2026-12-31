"""Draws the picture of the entry from nights.csv and sky_by_year.csv (matplotlib, pillow): python3 chart.py OUT.webp"""
import csv
import os
import sys
from datetime import date

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
BLUE, GRAY, INK, MUTED, GRID = "#257de0", "#8a8a8a", "#191919", "#5c5c5c", "#dddddd"
plt.rcParams.update({"font.size": 23, "font.family": "DejaVu Sans", "text.color": INK, "axes.labelcolor": INK,
                     "xtick.color": MUTED, "ytick.color": MUTED, "axes.edgecolor": "#aaaaaa"})


def rows(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def year(day):
    d = date.fromisoformat(day)
    return d.year + (d - date(d.year, 1, 1)).days / 365.25


fig, (top, low) = plt.subplots(2, 1, figsize=(9.6, 13), sharex=True)
for ax in (top, low):
    ax.set_xlim(2017.85, 2023.1)
    ax.set_ylim(-3.2, 21.5)
    ax.set_yticks([0, 5, 10, 15, 20])
    ax.set_xticks([2018.5, 2019.5, 2020.5, 2021.5, 2022.5], ["2018", "2019", "2020", "2021", "2022"])
    ax.tick_params(length=0)
    ax.grid(axis="y", color=GRID, lw=1)
    ax.axvline(2021, color="#999999", lw=1.5, ls=(0, (4, 4)))
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)

n = [r for r in rows("nights.csv") if r["seconds_before_middle"] and r["night"] < "2023"]
top.scatter([year(r["night"]) for r in n], [float(r["seconds_before_middle"]) for r in n], s=130, color=BLUE, edgecolor="white", lw=1.2, zorder=3)
top.set_title("By ZTF's list of exposures\n(one dot: one night)", loc="left", fontsize=24, pad=14)
top.text(2018.0, 16.3, "start of exposure", color=MUTED, fontsize=21)
top.text(2021.12, 1.3, "middle of exposure", color=MUTED, fontsize=21)

names = {"T05": -0.16, "T08": -0.08, "G96": 0.0, "F51": 0.08, "F52": 0.16}
sky = rows("sky_by_year.csv")
for r in sky:
    x = int(r["year"]) + 0.5
    if r["code"] == "I41":
        low.errorbar(x, float(r["seconds_early"]), yerr=2 * float(r["error"]), fmt="o", ms=15, color=BLUE, mec="white", mew=1.2, elinewidth=3, zorder=4)
    else:
        low.scatter(x + names[r["code"]], float(r["seconds_early"]), s=55, color=GRAY, lw=0, zorder=3)
low.set_title("By the asteroids on the sky", loc="left", fontsize=24, pad=14)
low.text(2018.05, 18.4, "ZTF", color=INK, fontsize=23, weight="bold")
low.text(2018.05, -2.6, "five other telescopes", color=MUTED, fontsize=21)
fig.supylabel("Seconds by which the listed time is too early", fontsize=23, x=0.015)
fig.subplots_adjust(left=0.13, right=0.985, top=0.93, bottom=0.045, hspace=0.24)

out = sys.argv[1] if len(sys.argv) > 1 else "chart.webp"
fig.savefig(out + ".png", dpi=100, facecolor="white")
Image.open(out + ".png").convert("RGB").save(out, quality=88, method=6)
os.remove(out + ".png")
