"""Draws the picture of this follow-up. Needs matplotlib and pillow. python3 draw.py OUT.webp
Top: WISE's half-yearly visits from the page's own tables, and SPHEREx's days from days.csv. Bottom: the days of summer 2025."""
import csv
import io
import sys
from datetime import datetime, timedelta
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as md
import matplotlib.pyplot as plt
from PIL import Image

HERE = Path(__file__).resolve().parent
PAGE = HERE.parents[3] / "code" / "gaia-dr3-5998117099570465152-recurrent-infrared-outbursts"
QUIET = 12.30                                 # the star in February and March 2026 on WISE's scale, see check.py
INK, SOFT, GRAY, PALE = "#23231f", "#5a5a54", "#8a8a84", "#c4c4be"
COLORS = (("3.00-3.80", "#6da7ec", "s", "3.0 to 3.8 µm"), ("3.82-4.42", "#2a78d6", "o", "3.8 to 4.4 µm"), ("4.42-5.00", "#0d366b", "D", "4.4 to 5.0 µm"))
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 20, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": PALE,
                     "text.color": INK, "axes.labelcolor": INK, "xtick.color": SOFT, "ytick.color": SOFT, "axes.titleweight": "bold", "axes.titlesize": 22})


def table(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def day(mjd):
    return datetime(1858, 11, 17) + timedelta(days=float(mjd))


light = lambda mag: 10 ** (-0.4 * (float(mag) - QUIET))
rows = table(HERE / "days.csv")
star = lambda band, a, z: [(day(float(r["day_mjd"]) + 0.5), float(r["light_over_quiet"]), float(r["error"])) for r in rows
                           if r["star"] == "star" and r["band_um"] == band and a <= int(r["day_mjd"]) <= z]
fig, (top, low) = plt.subplots(2, 1, figsize=(10, 11.4), gridspec_kw={"hspace": 0.42, "height_ratios": [1, 1.2]})

old = [(day(r["mjd"]), light(r["mag"])) for r in table(PAGE / "wise_2010.csv") if r["band"] == "2"]
new = [(day(r["mjd"]), light(r["w2"])) for r in table(PAGE / "neowise_visits.csv") if r["star"] == "target"]
for part in (old, new):
    top.plot(*zip(*part), "-", color=PALE, lw=2, zorder=1)
    top.plot(*zip(*part), "o", color=GRAY, ms=11, mec="white", mew=1.5, zorder=3)
q = star("4.42-5.00", 60000, 62000)
top.plot([z[0] for z in q], [z[1] for z in q], "D", color="#0d366b", ms=10, mec="white", mew=1.2, zorder=4)
top.axhline(1, color=PALE, lw=1.5, zorder=0)
top.set(ylim=(0.7, 2.85), yticks=[1, 2], xlim=(datetime(2009, 7, 1), datetime(2029, 1, 1)), title="Its bright phases since 2010")
top.set_yticklabels(["1×", "2×"])
top.xaxis.set_major_locator(md.YearLocator(5))
top.xaxis.set_major_formatter(md.DateFormatter("%Y"))
top.text(datetime(2010, 9, 1), 2.55, "WISE,\ntwice a year", color=SOFT, ha="left", va="center")
top.text(datetime(2025, 1, 1), 2.02, "SPHEREx", color=INK, ha="left", va="center")

quiet = [(day(float(r["day_mjd"]) + 0.5), float(r["light_over_quiet"])) for r in rows
         if r["star"][0] == "C" and int(r["day_mjd"]) < 60930 and int(r["pictures"]) >= 2]
low.plot(*zip(*quiet), ".", color=PALE, ms=9, zorder=1)
for band, color, mark, name in COLORS:
    q = star(band, 60880, 60930)
    low.errorbar([z[0] for z in q], [z[1] for z in q], yerr=[z[2] for z in q], fmt=mark, color=color, ms=12, mec="white", mew=1.3, elinewidth=2, zorder=3, label=name)
low.axhline(1, color=PALE, lw=1.5, zorder=0)
low.set(ylim=(0.7, 1.95), yticks=[1, 1.5], xlim=(datetime(2025, 7, 27), datetime(2025, 9, 7)), title="Summer 2025: gone within weeks")
low.set_yticklabels(["1×", "1.5×"])
low.xaxis.set_major_locator(md.DayLocator(bymonthday=(1, 15)))
low.xaxis.set_major_formatter(md.DateFormatter("%b %-d"))
low.legend(frameon=False, loc="upper right", handletextpad=0.2, borderaxespad=0, title="SPHEREx, by color", alignment="left")
low.text(datetime(2025, 9, 6), 0.76, "gray: 13 steady stars", color=SOFT, ha="right")
for ax in (top, low):
    ax.set_title(ax.get_title(), loc="left", pad=14)
    ax.title.set_text("")
    ax.tick_params(length=0, pad=8)
fig.text(0.5, 0.005, "Infrared light, as a multiple of the quiet star", ha="center", color=SOFT)

buffer = io.BytesIO()
fig.savefig(buffer, dpi=100, bbox_inches="tight", facecolor="white", format="png")
picture = Image.open(buffer).convert("RGB")
picture = picture.resize((1000, round(picture.height * 1000 / picture.width)), Image.LANCZOS)
picture.save(sys.argv[1], "WEBP", quality=88, method=6)
print(picture.size)
