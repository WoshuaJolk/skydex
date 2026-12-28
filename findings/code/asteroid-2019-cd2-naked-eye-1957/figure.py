"""Draws the picture: every known pass inside the Moon's distance by an asteroid of about 90 m or wider, 1900 to 2200."""
import matplotlib
matplotlib.use("Agg")
import datetime
import matplotlib.pyplot as plt, pandas as pd
from PIL import Image
BG, INK, GREY, BLUE, ORANGE = "#191919", "#efefef", "#9c9c9c", "#338ced", "#e76624"
plt.rcParams.update({"font.family": ["Helvetica Neue", "Arial", "DejaVu Sans"], "font.size": 14})
d = pd.read_csv("close_large.csv")
d["year"] = [1900 + (datetime.datetime.strptime(c, "%Y-%b-%d %H:%M") - datetime.datetime(1900, 1, 1)).days / 365.2425 for c in d.cd]
fig, ax = plt.subplots(figsize=(11.5, 6.6), dpi=125)
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)
hot = d.fullname.str.contains("2019 CD2|Apophis")
ax.scatter(d.year[~hot], d.km[~hot] / 1e3, s=42, color=GREY, edgecolor=BG, lw=1, zorder=3)
ax.axhline(42.164, color=BLUE, lw=1.6, zorder=2)
ax.text(1902, 47, "TV satellites", color=INK, fontsize=13, va="bottom")
for key, label, dx, dy in (("2019 CD2", "2019 CD2, 1 February 1957\n75,000 km, unnoticed", 14, 4), ("Apophis", "Apophis, 13 April 2029\n38,000 km", 14, -20)):
    r = d[d.fullname.str.contains(key)].sort_values("km").iloc[0]
    ax.scatter([r.year], [r.km / 1e3], s=130, color=ORANGE, edgecolor=BG, lw=1.5, zorder=5)
    ax.annotate(label, (r.year, r.km / 1e3), xytext=(dx, dy), textcoords="offset points", color=INK, va="center", linespacing=1.35)
ax.set_xlim(1898, 2202)
ax.set_ylim(0, 400)
ax.set_yticks([0, 100, 200, 300, 400], ["0", "100,000", "200,000", "300,000", "400,000 km"])
ax.tick_params(colors=GREY, length=0, labelsize=13)
ax.grid(axis="y", color="#333333", lw=.8)
for s in ax.spines.values():
    s.set_visible(False)
ax.set_title("Closest known flybys by asteroids about 90 metres or wider", color=INK, loc="left", fontsize=17, pad=16)
ax.text(1898, -52, "Distance from the Earth's centre. The Moon is at about 384,000 km.", color=GREY, fontsize=12.5)
fig.subplots_adjust(.105, .13, .97, .89)
fig.savefig("passes.png", facecolor=BG)
Image.open("passes.png").convert("RGB").save("passes.webp", quality=88)
print(len(d), "passes drawn")
