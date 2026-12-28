"""Draws the picture from big-close-asteroids.csv."""
import datetime

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from PIL import Image

BG, INK, GREY, ORANGE = "#191919", "#efefef", "#9c9c9c", "#e76624"
plt.rcParams.update({"font.family": ["Helvetica Neue", "Arial", "DejaVu Sans"], "font.size": 14})
d = pd.read_csv("big-close-asteroids.csv")
zero = datetime.datetime(1900, 1, 1)
d["year"] = [1900 + (datetime.datetime.strptime(c, "%Y-%b-%d %H:%M") - zero).days / 365.2425 for c in d.cd]
size, hot = (d.width_m / 930) ** 2 * 900, d.year.between(2027, 2030)
fig, ax = plt.subplots(figsize=(11.5, 6.6), dpi=125)
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)
ax.scatter(d.year[~hot], d.km[~hot] / 1e3, s=size[~hot], color="#6b6b6b", edgecolor=BG, lw=1.5, zorder=3)
ax.scatter(d.year[hot], d.km[hot] / 1e3, s=size[hot], color=ORANGE, edgecolor=BG, lw=1.5, zorder=4)


def note(row, text, dx, dy, ha, **style):
    ax.annotate(text, (row.year, row.km / 1e3), xytext=(dx, dy), textcoords="offset points", ha=ha, va="center", **style)


for key, text in (("1999 AN10", "1999 AN10, August 2027\nabout 800 m wide"), ("2001 WN5", "2001 WN5, June 2028\n930 m wide"),
                  ("Apophis", "Apophis, April 2029\nabout 370 m wide")):
    note(d[d.name.str.contains(key)].iloc[0], text, 24, 0, "left", color=INK, weight="bold", linespacing=1.35)
for year, text, dx, dy, ha in ((1914, "1914", 14, 0, "left"), (1918, "1918", 0, 24, "center"), (1925, "1925", 16, 0, "left"),
                               (1957, "1957", 14, 0, "left"), (2011, "2011", -14, 0, "right"), (2075, "2075", 0, -20, "center"),
                               (2135, "Bennu, 2135", 0, -22, "center"), (2140, "2140", 0, 20, "center")):
    note(d[d.cd.str.startswith(str(year))].iloc[0], text, dx, dy, ha, color=GREY, fontsize=13)
ax.set_xlim(1895, 2205)
ax.set_ylim(0, 440)
ax.set_yticks([0, 100, 200, 300, 400], ["0", "100,000", "200,000", "300,000", "400,000 km"])
ax.tick_params(colors=GREY, length=0, labelsize=13)
ax.grid(axis="y", color="#333333", lw=.8)
for s in ax.spines.values():
    s.set_visible(False)
ax.set_title("Big asteroids that come as close as the Moon, 1900 to 2200", color=INK, loc="left", fontsize=17, pad=16)
ax.text(1895, -56, "Known asteroids about as wide as Apophis or wider. Larger dots are wider asteroids. Height is distance from the Earth.",
        color=GREY, fontsize=12.5)
fig.subplots_adjust(.105, .135, .97, .89)
fig.savefig("run.png", facecolor=BG)
Image.open("run.png").convert("RGB").save("run.webp", quality=88)
