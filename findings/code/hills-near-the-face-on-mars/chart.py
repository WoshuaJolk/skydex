"""Draws the picture from second-count.csv. Needs matplotlib and Pillow. python3 chart.py OUT.webp"""
import collections, csv, io, os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
INK, GREY, LINE, BLUE, BAR = "#191919", "#666666", "#d9d9d9", "#257de0", "#b4b4b4"
plt.rcParams.update({"font.family": ["Helvetica", "Arial", "DejaVu Sans"], "font.size": 17})
rows = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "second-count.csv"))))
fig = plt.figure(figsize=(8, 9.4), dpi=150, facecolor="white")
for low, leeway, face, title in ((0.500, "205", 11, "Leeway 205 meters, fixed beforehand"), (0.120, "255", 20, "Leeway 255 meters, the authors' own")):
    n = [int(r["most_triangles"]) for r in rows if r["leeway_m"] == leeway]
    share = {k: 100 * v / len(n) for k, v in collections.Counter(n).items()}
    ax = fig.add_axes([0.06, low, 0.89, 0.265])
    ax.set_xlim(5.4, 26.7); ax.set_ylim(0, 46)
    ax.bar([k for k in share if k > 5], [v for k, v in share.items() if k > 5], width=.86, color=BAR, zorder=2)
    for k, v in share.items():
        if k > 5:
            ax.text(k, v + .9, "%.0f" % v if v >= .95 else "<1", ha="center", va="bottom", fontsize=14, color=GREY, zorder=3)
    top = share.get(face, 0) + 4.6
    ax.annotate("", xy=(face, top), xytext=(face, 42.5), arrowprops=dict(arrowstyle="-|>,head_width=.38,head_length=.6", color=BLUE, lw=3), zorder=4)
    side = 1 if face < 15 else -1
    ax.text(face + .55 * side, 41, "hills near the Face: %d" % face, ha="left" if side > 0 else "right", va="center", fontsize=17, weight="bold", color=INK)
    ax.set_xticks(range(6, 28, 2)); ax.set_xticklabels([str(k) for k in range(6, 28, 2)], color=GREY); ax.set_yticks([]); ax.tick_params(length=0, pad=5)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.axhline(0, color=LINE, lw=2, zorder=1)
    fig.text(0.06, low + 0.300, title, fontsize=18, weight="bold", color=INK, va="center")
    fig.text(0.94, low + 0.300, "{:,} groups".format(len(n)), fontsize=16, color=GREY, va="center", ha="right")
fig.text(0.06, 0.962, "Ordinary with less leeway,", fontsize=23, weight="bold", color=INK, va="center")
fig.text(0.06, 0.922, "unusual with more", fontsize=23, weight="bold", color=INK, va="center")
fig.text(0.06, 0.874, "Gray: groups of twelve natural hills, in percent", fontsize=17, color=GREY, va="center")
fig.text(0.06, 0.842, "for each number of triangles", fontsize=17, color=GREY, va="center")
fig.text(0.505, 0.062, "most triangles that fit at once", fontsize=17, color=GREY, va="center", ha="center")
fig.text(0.06, 0.024, "People picked the hills near the Face for a pattern, not the others", fontsize=15, color=GREY, va="center")
buf = io.BytesIO(); fig.savefig(buf, format="png", facecolor="white"); buf.seek(0)
im = Image.open(buf).convert("RGB"); im.save(sys.argv[1], "WEBP", quality=88, method=6); print(im.size)
