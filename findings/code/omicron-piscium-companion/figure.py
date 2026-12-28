# Draws the graph on the page. Needs numpy and matplotlib: python3 figure.py [output file]
import contextlib
import io
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

with contextlib.redirect_stdout(io.StringIO()):
    import reproduce as r

INK, SOFT, GRID, BLUE, GREY = "#1a1a19", "#5f5e59", "#e4e3de", "#2a78d6", "#8a8983"
s = r.s
v = math.hypot(s["pmra"], s["pmdec"])
ux, uy = s["pmra"] / v, s["pmdec"] / v          # direction the bright star moves in
pts = [(k, t, x * ux + y * uy, e) for k, t, x, y, e in r.track] + [("Gaia", 2017.5, 0.0, .001)]   # arcsec along it
plt.rcParams.update({"font.family": "sans-serif", "font.size": 13})
fig, ax = plt.subplots(figsize=(8, 6), dpi=150, facecolor="#fcfcfb")
ax.set_facecolor("#fcfcfb")
T = np.array([1999, 2019])
star = lambda t: v / 1000 * (t - 2017.5)
off = star(1999)
ax.plot(T, star(T) - off, color=BLUE, lw=2, zorder=2)
ax.plot(T, [0 - off] * 2, color=GREY, lw=2, ls=(0, (5, 4)), zorder=1)
for k, t, a, e in pts:
    ax.errorbar(t, a - off, yerr=e, fmt="o", ms=10, mfc=INK, mec="#fcfcfb", mew=2, ecolor=INK, elinewidth=1.6, capsize=0, zorder=4)
place = {"2MASS": (12, -16, "left"), "UKIDSS LAS DR9": (-12, 10, "right"), "Pan-STARRS1": (12, -18, "left"), "Gaia": (12, -20, "left")}
for k, t, a, e in pts:
    dx, dy, ha = place[k]
    ax.annotate({"UKIDSS LAS DR9": "UKIDSS", "Pan-STARRS1": "Pan-STARRS"}.get(k, k), (t, a - off), xytext=(dx, dy), textcoords="offset points", ha=ha, color=INK)
ax.text(2007.6, star(2006.6) - off, "path if it travels\nwith Omicron Piscium", color=SOFT, va="top")
ax.text(1999.2, -off + .04, "a distant background star would not move", color=SOFT)
ax.set_xlim(1998.5, 2020.5)
ax.set_ylim(-.1, 1.95)
ax.set_xlabel("year", color=SOFT)
ax.set_ylabel("distance moved (arcseconds)", color=SOFT)
ax.set_xticks([2000, 2005, 2010, 2015, 2020])
ax.tick_params(colors=SOFT, length=0)
ax.grid(color=GRID, lw=1)
ax.set_axisbelow(True)
for x in ax.spines.values():
    x.set_visible(False)
ax.set_title("The faint dot moves with the bright star", loc="left", color=INK, fontsize=17, pad=14)
fig.tight_layout()
fig.savefig(sys.argv[1] if len(sys.argv) > 1 else "motion.png")
