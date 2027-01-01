"""Draws the picture from pairs.csv (needs matplotlib and pillow):  python3 chart.py OUT.webp"""
import csv, os, sys
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); P = [r for r in csv.DictReader(open(HERE + "/pairs.csv")) if not r["group"].startswith("weaker")]
key = lambda r: float(r["joining_costs"]); G = [("Five candidates, in none of the places we asked", sorted([r for r in P if r["group"] == "candidate"], key=key, reverse=True)), ("Six that others had before us", sorted([r for r in P if r["group"] == "known before"], key=key, reverse=True)), ("Off the list, by our rule for old pictures", [r for r in P if r["group"].startswith("off")])]
INK, SOFT, BLUE, ORANGE, BAND = "#1f2d29", "#50605b", "#1b6fc2", "#c85a20", "#dde8f4"; plt.rcParams["font.family"] = ["Helvetica Neue", "Arial", "DejaVu Sans"]
fig = plt.figure(figsize=(9, 11.2), dpi=100, facecolor="#fbfdfa"); ax = fig.add_axes([.47, .135, .455, .725]); ax.set_facecolor("#fbfdfa"); y = 0; ticks = []
for title, rows in G:
    ax.text(-22.95, y - .05, title, fontsize=19, fontweight="bold", color=INK, va="center", bbox=dict(fc="#fbfdfa", ec="none", pad=2), zorder=4); y += 1
    for r in rows:
        c, usual = key(r), 16.8 if r["joining_free"] == "6" else 13.3; odd = c > usual   # 99 of 100 true pairs cost less than this
        ax.barh(y, usual, height=.56, color=BAND, zorder=1); ax.plot([c], [y], "o", ms=13, color=ORANGE if odd else BLUE, mec="#fbfdfa", mew=2, zorder=3)
        ax.text(-22.95, y, "%s + %s" % (r["first"], r["second"]), fontsize=17, color=INK, va="center"); ax.text(c + 1.1 if c < 12 or odd else c - 1.1, y, "%.1f" % c, fontsize=16, color=INK, va="center", ha="left" if c < 12 or odd else "right", fontweight="bold" if odd else "normal"); y += 1
    y += .45
ax.set_xlim(0, 24); ax.set_ylim(y - .5, -.6); ax.set_yticks([]); ax.set_xticks([0, 5, 10, 15, 20]); ax.tick_params(axis="x", labelsize=16, colors=SOFT, length=0); [s.set_visible(False) for s in ax.spines.values()]; ax.grid(axis="x", color="#e3ece7", lw=1, zorder=0); ax.set_axisbelow(True)
fig.text(.035, .953, "What does it cost to give two names one orbit?", fontsize=22, fontweight="bold", color=INK); fig.text(.035, .907, "Extra misses of the common orbit, squared, in errors. Little is good.", fontsize=17, color=SOFT)
fig.text(.035, .068, "Light bar: 99 of 100 true pairs lie on it.", fontsize=17, color=SOFT); fig.text(.035, .031, "Orange: outside. Other places still speak for 2016 FY59.", fontsize=17, color=SOFT)
png = sys.argv[1] + ".png"; fig.savefig(png); Image.open(png).convert("RGB").save(sys.argv[1], quality=88, method=6); os.remove(png); print(os.path.getsize(sys.argv[1]), "bytes")
