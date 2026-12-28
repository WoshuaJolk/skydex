"""Draws the picture: the ring seen from above the North Pole, on axes that do not turn with the Earth."""
import csv

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

from belt import A, RING, low, near, rho, sec, utc

BG, INK, GREY, BLUE, ORANGE = "#191919", "#efefef", "#9c9c9c", "#338ced", "#e76624"
plt.rcParams.update({"font.family": ["Helvetica Neue", "Arial", "DejaVu Sans"], "font.size": 14})
TURN = np.radians(82)


def rot(x, y):
    return x * np.cos(TURN) - y * np.sin(TURN), x * np.sin(TURN) + y * np.cos(TURN)


def ring(lons):
    lons = np.radians(lons)
    return rot(RING / 1e3 * np.cos(lons), RING / 1e3 * np.sin(lons))


w = 2 * np.pi / 86164.0905 * (sec - sec[near])
X, Y = rot((A[:, 0] * np.cos(w) - A[:, 1] * np.sin(w)) / 1e3, (A[:, 0] * np.sin(w) + A[:, 1] * np.cos(w)) / 1e3)
sats = [(float(r["longitude_east_dec_2026"]), float(r["inclination_deg"]), float(r["closest_km_if_on_ring"]))
        for r in csv.DictReader(open("satellites.csv"))]
close = [s[0] for s in sats if s[1] < 0.2 and s[2] < 6640]

fig, ax = plt.subplots(figsize=(11.5, 7.2), dpi=125)
fig.patch.set_facecolor(BG)
ax.set_aspect("equal")
ax.axis("off")
th = np.linspace(0, 2 * np.pi, 400)
ax.fill(6.378 * np.cos(th), 6.378 * np.sin(th), color="#1757ac", zorder=3)
ax.text(0, 0, "Earth", color=INK, ha="center", va="center", fontsize=13, zorder=4)
ax.plot(RING / 1e3 * np.cos(th), RING / 1e3 * np.sin(th), color="#474747", lw=1.2, zorder=1)
ax.scatter(*ring([s[0] for s in sats if s[1] < 1]), s=10, color=GREY, zorder=2)
ax.scatter(*ring(close), s=34, color=BLUE, zorder=5)
ax.plot(X[::20], Y[::20], color=ORANGE, lw=2.6, zorder=4)
for i, label, off in ((near, "6,600 km from the ring", (-52, -2)), (low, "closest to Earth", (-14, -4))):
    ax.scatter([X[i]], [Y[i]], s=95, color=ORANGE, edgecolor=BG, lw=1.5, zorder=6)
    ax.annotate(f"{utc(i)[11:]} UTC\n{label}", (X[i], Y[i]), xytext=off, textcoords="offset points", color=INK,
                ha="right", va="center", linespacing=1.3, weight="bold" if i == near else "normal")
cross = np.where(np.diff(np.sign(rho - RING)))[0]
for i, off in ((cross[0], (40, 14)), (cross[-1], (18, 8))):
    ax.annotate(f"passes {round(A[i, 2], -2):,.0f} km above the ring", (X[i], Y[i]), xytext=off,
                textcoords="offset points", color=GREY, va="center", fontsize=12.5)
ax.text(-64, -44, "Seen from above the North Pole", color=GREY, fontsize=12.5)
ax.set_xlim(-66, 84)
ax.set_ylim(-46, 58)
keys = [plt.Line2D([], [], color=ORANGE, lw=2.6), plt.Line2D([], [], marker="o", ls="", ms=7, color=BLUE),
        plt.Line2D([], [], marker="o", ls="", ms=4, color=GREY)]
ax.legend(keys, ["Path of Apophis, 13 April 2029", "Nearest steady satellites (7 to 9° East)",
                 "Other TV, weather and data satellites"], loc="upper right", bbox_to_anchor=(1, .86),
          frameon=False, labelcolor=INK, fontsize=13)
fig.subplots_adjust(0, 0, 1, 1)
fig.savefig("path.png", facecolor=BG)
Image.open("path.png").convert("RGB").save("path.webp", quality=88)
print("blue dots:", close)
