#!/usr/bin/env python3
"""Draws the calendar from passes.csv. Needs matplotlib (and Pillow for .webp). Run: python3 chart.py OUT.webp"""
import csv, os, sys
from datetime import date
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, GRID, ORANGE, GRAY = "#191919", "#666666", "#e4e4e4", "#f47230", "#8a8a8a"
plt.rcParams.update({"font.family": ["Helvetica Neue", "Arial", "DejaVu Sans"], "font.size": 17})
with open(os.path.join(HERE, "passes.csv"), encoding="utf-8") as f:
    rows = [r for r in csv.DictReader(f) if "2026-12-31" < r["answer_day"] < "2040"]
rows.sort(key=lambda r: r["answer_day"])


def year(s):
    d = date.fromisoformat(s)
    return d.year + (d - date(d.year, 1, 1)).days / 365.25


fig, ax = plt.subplots(figsize=(10, 9.4), dpi=110)
fig.subplots_adjust(left=0.44, right=0.965, top=0.80, bottom=0.075)
for i, r in enumerate(rows):
    x = year(r["answer_day"])
    sure = r["class"] == "A"
    beside = r["class"] == "B1" or "outside every circle" in r["record"]
    if sure:
        ax.add_patch(plt.Rectangle((-0.80, i - 0.5), 1.80, 1, transform=ax.get_yaxis_transform(), color=ORANGE, alpha=0.10, lw=0, clip_on=False, zorder=0))
    if beside:
        ax.plot(x, i, "x", color=GRAY, ms=10, mew=2.4, zorder=3)
    else:
        ax.plot(x, i, "o", ms=14 if sure else 11, mfc=ORANGE if sure else "white", mec=ORANGE if sure else GRAY, mew=2.2, zorder=3)
    w = r["write_it_as"].replace(", ±", " ±")
    ax.text(-0.785, i, w, transform=ax.get_yaxis_transform(), va="center", ha="left", color=INK, weight="bold" if sure else "normal", fontsize=15.5)
    ax.text(-0.025, i, r["star"].replace("2MASSW ", "").replace("2MASS ", ""), transform=ax.get_yaxis_transform(), va="center", ha="right", color=INK, weight="bold" if sure else "normal", fontsize=15.5)
ax.set_ylim(len(rows) - 0.5, -0.5)
ax.set_xlim(2027, 2037.3)
ax.set_xticks(range(2027, 2038, 2))
ax.tick_params(axis="x", length=0, colors=SOFT, labelsize=16)
ax.set_yticks([])
ax.grid(axis="x", color=GRID, lw=1)
ax.set_axisbelow(True)
for s in ax.spines.values():
    s.set_visible(False)
fig.text(0.024, 0.955, "If somebody there answered at once: the days to come", color=INK, weight="bold", fontsize=21)
for y, mark, kw, text in ((0.915, "o", dict(mfc=ORANGE, mec=ORANGE, ms=12), "a record shows a dish sending while the star was in its beam"),
                          (0.878, "o", dict(mfc="white", mec=GRAY, ms=10, mew=2.2), "the star stood behind the planet, sending not shown"),
                          (0.841, "x", dict(color=GRAY, ms=9, mew=2.4), "the star stood outside the beam")):
    fig.add_artist(plt.Line2D([0.035], [y + 0.007], marker=mark, ls="", **kw))
    fig.text(0.06, y, text, color=INK, fontsize=15.5)
fig.savefig(sys.argv[1], facecolor="white", **({"pil_kwargs": {"quality": 88, "method": 6}} if sys.argv[1].endswith("webp") else {}))
