"""chart.py OUT.webp: the most heat of 27 C that could hide in each star system, by distance. Needs matplotlib and Pillow."""
import csv, io, math, os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, NullLocator
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, GRID, BLUE, ORANGE, GRAY = "#191919", "#666666", "#e3e3e3", "#257de0", "#f47230", "#8a8a8a"
LY = 3.26156
rows = [r for r in csv.DictReader(open(os.path.join(HERE, "systems.csv"))) if r["kelvin"] == "300" and r["limit_million"]]


def verdict(r):
    if float(r["expected_limit_million"]) >= 500:
        return "no"
    if float(r["limit_million"]) >= 1000:
        return "open"
    return "no" if r["foretold_too_high"] else "out"


plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 20})
fig, ax = plt.subplots(figsize=(10.8, 11))
ax.set_yscale("log")
ax.set_xlim(2.6, 34.4)
ax.set_ylim(7e5, 4e10)
ax.grid(axis="y", color=GRID, lw=1.2)
ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
for s in ("left", "bottom"):
    ax.spines[s].set_color(GRAY)
xy = lambda v: ([float(r["parsecs"]) * LY for r in rows if verdict(r) == v], [float(r["limit_million"]) * 1e6 for r in rows if verdict(r) == v])
ax.axhline(1e9, color=INK, lw=2, ls=(0, (5, 3)), zorder=1)
ax.plot(*xy("no"), "o", ms=11, mfc="white", mec=GRAY, mew=2, label="can't be judged (52, one without light)")
ax.plot(*xy("out"), "o", ms=11.5, mfc=BLUE, mec="white", mew=1.6, label="1,000 million excluded (213)")
ax.plot(*xy("open"), "D", ms=13, mfc=ORANGE, mec="white", mew=1.6, label="not excluded, too much warm light (5)")
for star, text, dx, dy, ha, line in (("alf Cen A", "Alpha Centauri", 12, 10, "left", 0), ("Barnard's Star", "Barnard's Star", -44, -100, "left", 1), ("alf CMa A", "Sirius", 0, 14, "center", 0),
                                     ("GJ 570 A", "GJ 570", -62, 16, "right", 1), ("alf Lyr", "Vega", 0, 13, "center", 0)):
    r = next(r for r in rows if r["worst_star"] == star)
    ax.annotate(text, (float(r["parsecs"]) * LY, float(r["limit_million"]) * 1e6), xytext=(dx, dy), textcoords="offset points", ha=ha, color=INK, fontsize=19,
                arrowprops=dict(arrowstyle="-", color=INK, lw=1.3, shrinkA=2, shrinkB=7) if line else None)
r = min(rows, key=lambda r: float(r["limit_million"]))
ax.annotate("a white dwarf", (float(r["parsecs"]) * LY, float(r["limit_million"]) * 1e6), xytext=(14, -6), textcoords="offset points", color=INK, fontsize=19)
ax.set_xlabel("Distance in light-years", color=INK, fontsize=22)
ax.set_title("Most heat of 27 °C that could hide there,\nin times humanity's use of energy", loc="left", x=-0.2, pad=112, color=INK, fontsize=24)
ax.tick_params(colors=SOFT, labelsize=20)
ax.yaxis.set_minor_locator(NullLocator())
names = {6: "1 million", 7: "10 million", 8: "100 million", 9: "1,000 million", 10: "10,000\nmillion"}
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, p: names.get(round(math.log10(v)), "")))
h, l = ax.get_legend_handles_labels()
ax.legend([h[i] for i in (1, 2, 0)], [l[i] for i in (1, 2, 0)], loc="lower left", bbox_to_anchor=(-0.215, 1.0), ncols=1, frameon=False, labelcolor=INK, fontsize=20, handletextpad=0.3, labelspacing=0.35)
fig.tight_layout()
b = io.BytesIO()
fig.savefig(b, dpi=100, format="png", facecolor="white")
Image.open(b).convert("RGB").save(sys.argv[1], "WEBP", quality=88, method=6)
print("drawn", len(rows), {v: len(xy(v)[0]) for v in ("out", "open", "no")})
