"""Draws the picture from photons.csv: where each X-ray photon fell. Needs numpy, matplotlib and Pillow:   python3 figure.py OUT.webp"""
import csv, io, math, os, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); STAR, QUASAR = (77.377744, -20.910059), (77.379992, -20.916356)
P = [(r["look"], float(r["ra_deg"]), float(r["dec_deg"])) for r in csv.DictReader(open(os.path.join(HERE, "photons.csv"))) if r["look"][0] != "X" or int(r["energy_eV"]) <= 2000]
xy = lambda a, d: ((a - STAR[0]) * math.cos(math.radians(STAR[1])) * 3600, (d - STAR[1]) * 3600)
LOOKS = [("ROSAT, August 1990", ["ROSAT 1990-08"], "star shining, 397 seconds"), ("XMM-Newton, 2009 and 2015", ["XMM 2009-09-14", "XMM 2015-03-16"], "star shining, 14 seconds"),
         ("XMM-Newton, February 2018", ["XMM 2018-02-17"], "star dark, only 5 seconds"), ("eROSITA, March 2020", ["eROSITA 2020-03"], "star dark, 165 seconds")]
ink, soft, blue, red = "#1f1f1e", "#5f5e5a", "#2a78d6", "#c4452f"
plt.rcParams.update({"font.family": "sans-serif", "font.size": 13}); f, A = plt.subplots(2, 2, figsize=(9, 10.6), facecolor="white")
for a, (title, looks, text) in zip(A.flat, LOOKS):
    z = np.array([xy(b, c) for l, b, c in P if l in looks]).reshape(-1, 2); z = z[(abs(z) < 60).all(1)]; n = int((np.hypot(*z.T) < 30).sum())
    a.add_patch(plt.Circle((0, 0), 30, fill=False, ec="#a9a8a2", lw=1.3)); a.scatter(z[:, 0], z[:, 1], s=85, c=blue, ec="white", lw=1.2, zorder=3)
    a.plot(0, 0, marker="*", ms=20, mfc="none", mec=ink, mew=1.6, zorder=4); a.plot(*xy(*QUASAR), marker="D", ms=11, mfc="none", mec=red, mew=1.8, zorder=4)
    a.set(xlim=(60, -60), ylim=(-60, 60), aspect="equal", xticks=[-50, 0, 50], yticks=[-50, 0, 50]); a.set_xticklabels(["50 W", "0", "50 E"]); a.set_yticklabels(["50 S", "0", "50 N"])
    a.tick_params(colors=soft, length=0, labelsize=11)
    for s in a.spines.values(): s.set_color("#dddcd6")
    a.set_title(title, fontsize=15, color=ink, loc="left", pad=42, fontweight="bold"); a.text(0, 1.03, f"{text}\n{n or 'no'} photon{'s' if n != 1 else ''} in the circle", transform=a.transAxes, fontsize=12.5, color=soft, linespacing=1.3)
h = [plt.Line2D([], [], ls="", marker="o", ms=9, mfc=blue, mec="white", label="one X-ray photon"), plt.Line2D([], [], ls="", marker="*", ms=17, mfc="none", mec=ink, mew=1.5, label="the star that went dark"),
     plt.Line2D([], [], ls="", marker="D", ms=9, mfc="none", mec=red, mew=1.7, label="the likely quasar"), plt.Line2D([], [], ls="", marker="o", ms=14, mfc="none", mec="#a9a8a2", label="30 arcseconds around the star")]
f.text(.07, .012, "Scale in arcseconds, north up, east left", fontsize=11, color=soft); f.legend(handles=h, loc="lower center", bbox_to_anchor=(.5, .028), ncol=2, frameon=False, fontsize=13, labelcolor=ink); f.subplots_adjust(left=.07, right=.985, top=.91, bottom=.115, wspace=.17, hspace=.36)
b = io.BytesIO(); f.savefig(b, dpi=150); Image.open(b).convert("RGB").save(sys.argv[1], quality=88, method=6)
