"""Draws the picture from stars.csv and places.csv. Needs matplotlib and Pillow. python3 chart.py OUT.webp"""
import io, sys
sys.dont_write_bytecode = True
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
from check import step
INK, GREY, LINE, BLUE, ORANGE = "#191919", "#666666", "#d9d9d9", "#257de0", "#f47230"
plt.rcParams.update({"font.family": ["Helvetica", "Arial", "DejaVu Sans"], "font.size": 17})
ROWS = [("The pulsar B1133+16", "a moving radio star", ORANGE, [("PSR B1133+16", "itself", "NVSS", "RACS-mid", True)]),
        ("HD 100623", "stayed behind", BLUE, [("HD 100623", "main", "NVSS", "RACS-mid", True), ("HD 100623", "main", "NVSS", "RACS-low", False), ("HD 100623", "main", "Texas", "RACS-low", False)]),
        ("HD 187691", "stayed behind", BLUE, [("HD 187691", "main", "NVSS", "RACS-mid", True), ("HD 187691", "main", "NVSS", "RACS-low", False), ("HD 187691", "main", "Texas", "RACS-low", False)]),
        ("HD 21899", "open, leans to “stood still”", BLUE, [("HD 21899", "main", "SUMSS", "RACS-mid", True), ("HD 21899", "southern part", "ATPMN", "RACS-low", False)]),
        ("HD 187923", "a far galaxy with wide jets", BLUE, [("HD 187923", "main", "NVSS", "RACS-mid", False)])]
fig = plt.figure(figsize=(8, 9.4), dpi=150, facecolor="white")
ax = fig.add_axes([0.05, 0.135, 0.90, 0.685])
ax.set_xlim(-1.05, 1.5)
y, gap, bottom = 0.0, 0.34, 0
for title, words, color, points in ROWS:
    ax.text(-1.05, y, title, fontsize=18, weight="bold", color=INK, va="center", zorder=4, bbox=dict(fc="white", ec="none", pad=1.5))
    ax.annotate(words, (0.05, y), fontsize=16, color=GREY, va="center", ha="left", zorder=4, bbox=dict(fc="white", ec="none", pad=1.5))
    y -= 0.44
    for star, source, old, new, planned in points:
        r = step(star, source, old, new)
        ax.plot([r["share"] - r["share_error"], r["share"] + r["share_error"]], [y, y], color=color, lw=3, solid_capstyle="round", zorder=2)
        ax.scatter([r["share"]], [y], s=190, color=color if planned else "white", edgecolor="white" if planned else color, lw=1.5 if planned else 3, zorder=3)
        y -= gap
    y -= 0.26
bottom = y + 0.3
for x in (0, 1):
    ax.plot([x, x], [bottom, 0.42], color=INK, lw=2, ls=(0, (4, 3)), zorder=0)
ax.set_ylim(bottom, 0.95)
ax.text(0, 0.68, "stood still", ha="center", va="center", fontsize=18, weight="bold", color=INK)
ax.text(1, 0.68, "went with the star", ha="center", va="center", fontsize=18, weight="bold", color=INK)
ax.set_xticks([]); ax.set_yticks([])
for s in ax.spines.values():
    s.set_visible(False)
fig.text(0.05, 0.960, "The stars moved on. Two of the four", fontsize=22, weight="bold", color=INK, va="center")
fig.text(0.05, 0.920, "radio sources clearly didn't go along", fontsize=22, weight="bold", color=INK, va="center")
fig.text(0.05, 0.878, "How much of its star's way did each source go?", fontsize=17, color=GREY, va="center")
ax2 = fig.add_axes([0.05, 0.02, 0.90, 0.10]); ax2.set_xlim(0, 100); ax2.set_ylim(0, 10); ax2.axis("off")
ax2.scatter([1.5], [8], s=190, color=BLUE, edgecolor="white", lw=1.5); ax2.text(4.5, 8, "planned test", color=GREY, fontsize=17, va="center")
ax2.scatter([32], [8], s=170, color="white", edgecolor=BLUE, lw=3); ax2.text(35, 8, "looked at later, after the first results", color=GREY, fontsize=17, va="center")
ax2.text(0, 4.2, "The line through each dot is one error to each side.", color=GREY, fontsize=17, va="center")
ax2.text(0, 0.8, "Each dot compares an old radio list with one of 2020 or 2021.", color=GREY, fontsize=17, va="center")
buf = io.BytesIO(); fig.savefig(buf, format="png", facecolor="white"); buf.seek(0)
im = Image.open(buf).convert("RGB"); im.save(sys.argv[1], "WEBP", quality=88, method=6); print(im.size)
