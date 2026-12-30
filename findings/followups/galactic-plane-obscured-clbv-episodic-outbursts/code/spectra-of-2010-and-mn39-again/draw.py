"""Draws the picture: MN39 at 4.6 micrometers over the years (needs matplotlib and pillow).   python3 draw.py OUT.webp"""
import csv
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

INK, GRAY, ORANGE = "#1f2430", "#7b8190", "#eb6834"
rows = [r for r in csv.DictReader(open(Path(__file__).parent / "brightness.csv")) if r["star"] == "MN39"]
page = [(float(r["year"]), float(r["mag_4.6um"])) for r in rows if "parent page" in r["source"]]
ours = [(float(r["year"]), float(r["mag_4.6um"])) for r in rows if "taken off" in r["source"]]
base = page[-1][1]
times = lambda pts: ([p[0] for p in pts], [10 ** (0.4 * (base - p[1])) for p in pts])
plt.rcParams.update({"font.family": ["Helvetica", "Arial", "DejaVu Sans"], "font.size": 21, "text.color": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK})
f, a = plt.subplots(figsize=(8, 6.6), dpi=125)
a.axhline(1, color="#d9dce3", lw=1.5, zorder=0)
x, y = times(page)
a.plot(x[1:], y[1:], "-", color=GRAY, lw=2.5, alpha=0.5)
a.plot(x, y, "o", color=GRAY, ms=11)
u, v = times(ours)
a.plot([x[-1], u[0]], [y[-1], v[0]], ":", color=ORANGE, lw=3)
a.plot(u, v, "-", color=ORANGE, lw=3)
a.plot(u, v, "o", color=ORANGE, ms=15)
a.text(2016.6, 4.75, "on the page", color="#5d6372", fontsize=24)
a.text(2025.7, 4.15, "new", color=ORANGE, fontsize=30, fontweight="bold", ha="center")
a.annotate("spectra\nof 2010", (2010.55, 2.35), (2010.55, 0.62), ha="center", va="center", fontsize=21, arrowprops=dict(arrowstyle="-", color=INK, lw=2))
a.set_xlim(2008.9, 2027.7)
a.set_ylim(0, 6.2)
a.set_xticks([2010, 2015, 2020, 2025])
a.set_yticks([0, 1, 2, 3, 4, 5, 6])
a.set_title("MN39 has brightened again", fontsize=29, fontweight="bold", loc="left", pad=48)
a.text(0, 1.035, "Infrared light, times that of February 2024", transform=a.transAxes, fontsize=21)
for s in ("top", "right"):
    a.spines[s].set_visible(False)
a.tick_params(length=0, pad=8)
f.tight_layout()
f.savefig(sys.argv[1] + ".png")
Image.open(sys.argv[1] + ".png").convert("RGB").save(sys.argv[1], quality=88, method=6)
