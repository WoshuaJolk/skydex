"""chart.py OUT.webp: the light of the two stars over one orbit, with the moment of DESI's exposure. Needs numpy, matplotlib and Pillow."""
import csv, io, math, os, sys
from datetime import datetime
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, GRID, BLUE, PALE, ORANGE, RED = "#191919", "#666666", "#e3e3e3", "#257de0", "#a9cdf5", "#f47230", "#d9493a"
CYCLE = {"J1150+5218": 146.4983, "J1734+1347": 101.3631}      # minutes, from all light together (check.py)
TOP, BOTTOM, EGG = 23, -26, -17.6
rows = list(csv.DictReader(open(os.path.join(HERE, "light-two-stars.csv"))))
seven = {r["star"]: r for r in csv.DictReader(open(os.path.join(HERE, "seven.csv")))}


def clock():
    """borrows day_at_sun from check.py without running the rest of it"""
    src, box = open(os.path.join(HERE, "check.py")).read(), {"math": math, "datetime": datetime}
    exec(src[src.index("def day_at_sun"):src.index("def solve")], box)
    return box["day_at_sun"]


def waves(x):
    """a level, one wave per orbit and two waves per orbit"""
    return np.array([np.ones(len(x))] + [g(2 * np.pi * h * x) for h in (1, 2) for g in (np.cos, np.sin)]).T


plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 22})
fig, axes = plt.subplots(2, 1, figsize=(10.8, 14))
for ax, (name, cycle) in zip(axes, CYCLE.items()):
    r = seven[name]
    q = [p for p in rows if p["star"] == name and p["camera"] in ("Gaia", "ZTF r")]
    t, y, e = (np.array([float(p[k]) for p in q]) for k in ("day", "light_percent", "error_percent"))
    orbit = 2 * cycle / 1440
    x = (t - (clock()(r["desi_start_utc"], float(r["exposure_s"]), float(r["ra_deg"]), float(r["dec_deg"])) - 2457000)) / orbit
    w = 1 / np.hypot(e, 0.5)
    c = np.linalg.lstsq(waves(x) * w[:, None], y * w, rcond=None)[0]
    begin = (math.atan2(c[4], c[3]) / (4 * math.pi) + 0.25) % 0.5 + 0.5      # a moment when we see the star from its end; DESI looked in the half orbit after it
    p = (x - begin) % 1
    ax.plot(p, y, "o", ms=4.5, mfc=PALE, mec="none", alpha=0.55, zorder=2)
    n = 24
    for k in range(n):
        i = (p >= k / n) & (p < (k + 1) / n)
        v = w[i] ** 2
        m = (v * y[i]).sum() / v.sum()
        s = math.sqrt((v * (y[i] - m) ** 2).sum() / v.sum() / (i.sum() - 1))
        ax.errorbar((k + 0.5) / n, m, s, fmt="o", ms=12.5, mfc=BLUE, mec="white", mew=1.6, ecolor=BLUE, elinewidth=2.6, zorder=5)
    g = np.linspace(0, 1, 801)
    ax.plot(g, waves(g + begin) @ c, color=INK, lw=2.6, zorder=4)
    d, half = -begin % 1, float(r["exposure_s"]) / 60 / (2 * cycle) / 2
    ax.fill_between([d - half, d + half], -13.2, TOP, color=ORANGE, lw=0, zorder=1)
    ax.text(d + half + 0.014, TOP * 0.985, "DESI measures\n%d km/s, away from us" % int(float(r["speed_measured_kms"]) + 0.5), color=INK, fontsize=22, va="top", linespacing=1.15,
            bbox=dict(facecolor="white", edgecolor="none", pad=2, alpha=0.8), zorder=6)
    for u, wide, word in ((0.25, 1, "from the side"), (0.5, 0, "from its end"), (0.75, 1, "from the side")):
        ax.add_patch(Ellipse((u, EGG), 0.078 if wide else 0.05, 4.0, facecolor=RED, edgecolor="none", zorder=6))
        ax.text(u, EGG - 5.4, word, color=INK, fontsize=20, ha="center", va="center", zorder=6)
    ax.axhspan(BOTTOM, -13.8, color="white", zorder=3)
    ax.set_xlim(0, 1)
    ax.set_ylim(BOTTOM, TOP)
    ax.set_yticks([-10, 0, 10])
    ax.set_yticklabels(["−10%", "average", "+10%"])
    hours = 24 * orbit
    ax.set_xticks([h / hours for h in range(int(hours) + 1)])
    ax.set_xticklabels(["%d h" % h if h else "0" for h in range(int(hours) + 1)])
    ax.grid(axis="y", color=GRID, lw=1.2)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#8a8a8a")
    ax.spines["bottom"].set_zorder(7)
    ax.tick_params(colors=SOFT, labelsize=22, length=0)
    ax.set_title("Light of %s, one orbit of %.1f hours" % (name, hours), loc="left", x=-0.15, color=INK, fontsize=27, pad=16)
    print(name, "orbit %.3f h, DESI %.3f of a cycle from the brightest moment" % (hours, 2 * (d - 0.25)), "points", len(p), "outside the picture", int(((y > TOP) | (y < -13.8)).sum()))
fig.tight_layout(h_pad=2.4)
b = io.BytesIO()
fig.savefig(b, dpi=100, format="png", facecolor="white")
Image.open(b).convert("RGB").save(sys.argv[1], "WEBP", quality=86, method=6)
print("drawn", os.path.getsize(sys.argv[1]), "bytes")
