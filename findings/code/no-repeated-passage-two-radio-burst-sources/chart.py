"""Draws the picture from matches.csv. Needs matplotlib and Pillow. python3 chart.py OUT.webp"""
import csv, io, os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
INK, GREY, LINE, BLUE, ORANGE, DOT = "#191919", "#666666", "#d9d9d9", "#257de0", "#f47230", "#9a9a9a"
plt.rcParams.update({"font.family": ["Helvetica", "Arial", "DejaVu Sans"], "font.size": 17})
rows = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "matches.csv"))))
get = lambda s, k: sorted(float(r["score"]) for r in rows if r["source"] == s and r["kind"] == k)
fig = plt.figure(figsize=(8, 9.4), dpi=150, facecolor="white")
ax = fig.add_axes([0.05, 0.125, 0.90, 0.735])
ax.set_xlim(-1.2, 34); ax.set_ylim(-0.3, 10.3)
spread = lambda i: ((i * 0.6180339887) % 1 - 0.5) * 0.62          # up-and-down scatter only keeps the dots apart


def strip(y, values, color):
    ax.scatter(values, [y + spread(i) for i in range(len(values))], s=62, color=color, alpha=.75, lw=.8, edgecolor="white", zorder=2)


for base, name, title in ((5.45, "FRB 20121102A", "FRB 20121102A: 1,652 flashes"), (0, "FRB 20201124A", "FRB 20201124A: 881 flashes")):
    real, mixed, hid = get(name, "real")[0], get(name, "shuffled"), get(name, "hidden")
    for x in (0, 10, 20, 30):
        ax.plot([x, x], [base - 0.25, base + 4.1], color=INK if x == 10 else LINE, lw=2 if x == 10 else 1, ls=(0, (4, 3)) if x == 10 else "-", zorder=0)
    say = lambda y, words: ax.text(10.8, y, words, color=INK, va="center", fontsize=17, zorder=1, bbox=dict(fc="white", ec="none", pad=2))
    ax.text(-1.2, base + 4.5, title, fontsize=18, weight="bold", color=INK, va="center")
    ax.text(10.3, base + 3.82, "“came back” from here on →", color=GREY, fontsize=16, va="center", bbox=dict(fc="white", ec="none", pad=2), zorder=1)
    ax.scatter([real], [base + 2.95], s=330, color=BLUE, edgecolor="white", lw=2, zorder=3)
    say(base + 2.95, "the real list" + (": no four came back" if real == 0 else ""))
    strip(base + 1.95, mixed, DOT)
    zero = sum(v == 0 for v in mixed)
    say(base + 1.95, "100 shuffled lists" + (" (%d at 0)" % zero if zero else ""))
    say(base + 0.95, "rows we hid: ten flashes come back")
    strip(base + 0.2, hid, ORANGE)
ax.set_xticks([0, 10, 20, 30]); ax.set_xticklabels(["0", "10", "20", "30"], color=GREY); ax.set_yticks([]); ax.tick_params(length=0, pad=4)
for s in ax.spines.values():
    s.set_visible(False)
fig.text(0.05, 0.960, "No row of flashes came back. Rows", fontsize=22, weight="bold", color=INK, va="center")
fig.text(0.05, 0.920, "that we hid on purpose stand out", fontsize=22, weight="bold", color=INK, va="center")
fig.text(0.05, 0.878, "Best match in each list", fontsize=17, color=GREY, va="center")
fig.text(0.05, 0.062, "Score of the match. One point more is ten times less", fontsize=17, color=GREY, va="center")
fig.text(0.05, 0.031, "likely by chance: 10 points are 1 in 10,000 million", fontsize=17, color=GREY, va="center")
buf = io.BytesIO(); fig.savefig(buf, format="png", facecolor="white"); buf.seek(0)
im = Image.open(buf).convert("RGB"); im.save(sys.argv[1], "WEBP", quality=88, method=6); print(im.size)
