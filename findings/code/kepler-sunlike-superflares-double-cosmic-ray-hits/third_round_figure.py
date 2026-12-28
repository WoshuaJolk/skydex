#!/usr/bin/env python3
"""Draws third_round.webp from third_round.json and third_round_results.json. Needs numpy, matplotlib, Pillow."""
import io
import json
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

H = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(H, "third_round.json")))
R = json.load(open(os.path.join(H, "third_round_results.json")))
BG, TX, MU, GR = "#191919", "#efefef", "#9c9c9c", "#333333"
BLUE, ORANGE = "#338ced", "#e76624"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": TX, "axes.edgecolor": GR, "xtick.color": MU, "ytick.color": MU, "axes.labelcolor": MU, "axes.facecolor": BG})
fig = plt.figure(figsize=(12, 8.6), facecolor=BG)
fig.text(0.04, 0.955, "3 in 10 flares of quiet Sun-like stars come from beside the star", fontsize=18.5, weight="bold")
P = D["flare_positions"]
fig.text(0.04, 0.922, f"Where the light of {len(P)} superflares lies on the sky, measured in Kepler's own images", fontsize=11.5, color=MU)

ax = fig.add_axes([0.05, 0.10, 0.50, 0.70])
L, n = 4.4, 440
yy, xx = np.mgrid[-L:L:n * 1j, -L:L:n * 1j]
glow = np.zeros((n, n, 3))
rgb = {"star": np.array([0.20, 0.55, 0.93]), "beside": np.array([0.91, 0.40, 0.14])}
for p in P:
    s = np.hypot(p["error"], 0.10)
    g = np.exp(-0.5 * ((xx - p["east"]) ** 2 + (yy - p["north"]) ** 2) / s**2) / s
    glow += g[..., None] * rgb[p["place"]]
glow = 1 - np.exp(-glow / 7)
img = np.array([25, 25, 25]) / 255 * (1 - glow) + glow
ax.imshow(np.clip(img, 0, 1), extent=[-L, L, -L, L], origin="lower", interpolation="bilinear")
done = set()
for p in P:
    ax.plot(p["east"], p["north"], "o", ms=3.4, mfc=BLUE if p["place"] == "star" else ORANGE, mec=BG, mew=0.4)
    if "gaia_neighbour" in p:
        e, m = p["gaia_neighbour"]
        if (e, m) not in done:
            ax.plot(e, m, "o", ms=13, mfc="none", mec=TX, mew=1.1, alpha=0.9)
            done.add((e, m))
ax.add_patch(plt.Circle((0, 0), 0.6, fill=False, ec=BG, lw=1.6, ls=(0, (4, 3))))
ax.set_xlim(L, -L)
ax.set_ylim(-L, L)
ax.set_xticks([4, 2, 0, -2, -4])
ax.set_yticks([-4, -2, 0, 2, 4])
ax.set_xlabel("arcseconds east of the star", fontsize=10)
ax.set_ylabel("arcseconds north of the star", fontsize=10)
on, be = (sum(p["place"] == k for p in P) for k in ("star", "beside"))
for i, (x, c, t) in enumerate(((0.052, BLUE, f"on the star ({on})"), (0.215, ORANGE, f"beside it ({be})"))):
    fig.text(x, 0.873, "●", color=c, fontsize=12)
    fig.text(x + 0.019, 0.874, t, fontsize=11)
fig.text(0.372, 0.873, "○", color=TX, fontsize=14)
fig.text(0.391, 0.874, "fainter star seen by Gaia", fontsize=11)
fig.text(0.052, 0.842, "One Kepler pixel is 4 arcseconds wide, about half this map. Dashed: 0.6 arcseconds.", fontsize=9.5, color=MU)

fig.text(0.60, 0.873, "Flares left on the star itself", fontsize=13, weight="bold")
fig.text(0.60, 0.842, "10³⁴ to 10³⁵ erg, per star per 1,000 years, 95% ranges", fontsize=9.5, color=MU)
ax = fig.add_axes([0.62, 0.33, 0.34, 0.47])
c = R["companions, no_mark"]
ax.axvspan(c["low"], c["high"], color="#3d2c20", lw=0)
ax.axvline(c["rate"], color=ORANGE, lw=1.2, ls=(0, (4, 3)))
rows = [("Published rate (2024)", None, MU), ("No visible rotation period (often true of the Sun)", "no mark, no known period", BLUE), ("Slow rotation seen, 20 days or more", "no mark, period of 20 days or more", BLUE), ("Fast rotation, under 20 days", "no mark, fast", BLUE), ("Not fast, Gaia shows a companion", "companion mark, not fast", BLUE)]
for i, (lab, key, col) in enumerate(rows):
    y = -i
    d = R[key + " [1e34-1e35]"] if key else dict(rate=9.31, low=8.71, high=9.91)
    ax.plot([d["low"], d["high"]], [y, y], color=col, lw=3, solid_capstyle="round")
    ax.plot(d["rate"], y, "o", color=col, ms=10, mec=BG, mew=1.8)
    v = f"{d['rate']:.1f}" if d["rate"] < 10 else f"{d['rate']:.0f}"
    many = "flare" if key and d["flares"] == 1 else "flares"
    ax.text(0.022, y + 0.33, lab, fontsize=10.5, va="center")
    ax.text(170, y - 0.27, v + (f"  ({d['flares']} {many})" if key else ""), fontsize=9.5, va="center", ha="right", color=MU)
ax.set_xscale("log")
ax.set_xlim(0.02, 190)
ax.set_ylim(-4.55, 0.65)
ax.set_yticks([])
ax.set_xticks([0.1, 1, 10, 100], ["0.1", "1", "10", "100"])
ax.grid(axis="x", color=GR, lw=0.8)
ax.set_axisbelow(True)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
s1, s2 = R["seen and expected, no mark, no known period"], R["seen and expected, no mark, period of 20 days or more"]
fig.text(0.60, 0.255, "Orange band: what red dwarfs too close for Gaia to\nsee could add (8, range 4 to 17). They could make\nall flares of slow rotators, so these rates are upper\nlimits for single stars.\n" f"Stars with no visible period flare far less than that:\n{s1['seen']} flare seen where the band predicts about {s1['expected']}.", fontsize=10.5, va="top", linespacing=1.5)
b = io.BytesIO()
fig.savefig(b, dpi=100, facecolor=BG)
Image.open(b).convert("RGB").save(sys.argv[1] if len(sys.argv) > 1 else "third_round.webp", quality=86, method=6)
