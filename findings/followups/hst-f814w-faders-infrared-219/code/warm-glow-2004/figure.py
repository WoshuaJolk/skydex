"""python3 figure.py OUT.webp   (numpy, matplotlib, Pillow): draws the picture from cuts.csv and spitzer_visits.csv."""
import csv, io, os, sys
from datetime import date
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__)); INK, GRAY, RING, BLUE, RUST = "#191919", "#5c5c5c", "#f47230", "#2a78d6", "#c2410c"
P = {}
for r in csv.DictReader(open(os.path.join(HERE, "cuts.csv"))): P.setdefault(r["picture"], (float(r["pixel_arcseconds"]), []))[1].append([float(x) for x in r["values_from_east_to_west"].split()])
last = np.array(P["spitzer_2014_to_2019"][1])
for k in P:                              # the sky between the stars differs from visit to visit: every Spitzer picture gets the level of the last one
    if k[0] == "s": P[k] = (P[k][0], np.array(P[k][1]) - np.median(np.array(P[k][1]) - last))
fig = plt.figure(figsize=(12, 8.1), facecolor="white"); S = 6.
panels = [("hubble_2003-11-20", "20 November 2003", "Hubble, red light: the outburst"), ("spitzer_2004-07", "July 2004", "Spitzer, infrared: the glow"),
          ("spitzer_2005-01", "January 2005", "Spitzer: weaker"), ("spitzer_2014_to_2019", "2014 to 2019", "Spitzer, 23 visits: gone")]
warm = np.concatenate([np.ravel(P[k][1]) for k, _, _ in panels[1:]]); lo, hi = np.percentile(warm, (3, 99.7))
for i, (k, day, what) in enumerate(panels):
    ax = fig.add_axes([.02 + i * .245, .535, .225, .3333]); step, d = P[k]; d = np.array(d); h = d.shape[1] * step / 2
    a, b = np.percentile(d, (5, 99.8)) if i == 0 else (lo, hi)
    ax.imshow(np.clip((d - a) / (b - a), 0, 1) ** .75, origin="lower", cmap="gray", extent=(h, -h, -h, h), interpolation="nearest" if i == 0 else "bicubic", vmin=0, vmax=1)
    t = np.linspace(0, 2 * np.pi, 100); ax.plot(1.3 * np.cos(t), 1.3 * np.sin(t), color=RING, lw=2.2); ax.set_xlim(S, -S); ax.set_ylim(-S, S); ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_color("#999999")
    ax.text(0, 1.115, day, transform=ax.transAxes, fontsize=16, fontweight="bold", color=INK); ax.text(0, 1.03, what, transform=ax.transAxes, fontsize=12.5, color=GRAY)
    if i == 0: ax.plot([5.5, 3.5], [-4.3, -4.3], color="white", lw=2.5); ax.text(5.5, -4.6, "2 arcseconds", color="white", ha="left", va="top", fontsize=12.5)
ax = fig.add_axes([.07, .06, .915, .375]); year = lambda d: d.year + (d - date(d.year, 1, 1)).days / 365.25
ax.axhline(0, color="#bbbbbb", lw=1); ax.axvline(2003 + 323 / 365.25, color=RING, lw=2); ax.text(2003.99, 24.4, "outburst", fontsize=13, color=INK, va="top"); ax.text(2017.45, 6.3, "particles hit\nthe camera", fontsize=12, color=GRAY, va="center")
for um, c, m, name, dx in (("4.5", BLUE, "o", "4.5 micrometers", .04), ("3.6", RUST, "s", "3.6 micrometers", -.04)):
    v = [(year(date.fromisoformat(r["date"])) + dx, float(r["light_microjansky"]), float(r["error_microjansky"])) for r in csv.DictReader(open(os.path.join(HERE, "spitzer_visits.csv"))) if r["micrometers"] == um]
    x, y, e = np.array(v).T; ax.errorbar(x, y, e, fmt=m, color=c, ms=7.5, lw=1.4, mec="white", mew=.8, label=name, zorder=3)
ax.set_xlim(2003.5, 2020.2); ax.set_ylim(-5.5, 25); ax.set_xticks(range(2004, 2021, 2)); ax.tick_params(labelsize=13, colors=GRAY, length=0); ax.yaxis.grid(True, color="#ececec"); ax.set_axisbelow(True)
for s in ax.spines.values(): s.set_visible(False)
ax.set_title("Light at the spot in Spitzer's pictures, microjansky above the mean of 2014 to 2019", loc="left", fontsize=14.5, color=INK, pad=8)
ax.legend(loc="upper right", fontsize=13, frameon=False, labelcolor=INK, handletextpad=.3)
b = io.BytesIO(); fig.savefig(b, dpi=110, format="png"); Image.open(b).convert("RGB").save(sys.argv[1], "WEBP", quality=84, method=6); print(sys.argv[1], os.path.getsize(sys.argv[1]))
