"""figure.py: the three results in one picture, from the tables here and one of Hubble's pictures.

python3 figure.py FOLDER OUTPUT.webp     FOLDER/hst/cut holds MAST's cutouts of program 16104. Needs numpy, astropy, matplotlib, Pillow.
"""
import csv, glob, io, os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from astropy.io import fits
from astropy.wcs import WCS
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
rows = lambda name: list(csv.DictReader(open(f"{HERE}/{name}")))
BLUE, ORANGE, INK, SOFT = "#2a78d6", "#eb6834", "#1f2430", "#5b6270"
plt.rcParams.update({"font.size": 10.5, "font.family": ["Helvetica", "DejaVu Sans"], "axes.edgecolor": "#c9ced6", "axes.labelcolor": INK, "xtick.color": SOFT, "ytick.color": SOFT, "text.color": INK})
f, (a, b, c) = plt.subplots(1, 3, figsize=(12, 4.3), gridspec_kw=dict(width_ratios=[1.15, 1, 0.92]))
year = lambda t: int(t[:4]) + (int(t[5:7]) - 0.5) / 12

L = [(year(r["day"]), 100 * float(r["at_most_of_june_2025"])) for r in rows("rosat.csv")] + [(year(r["date"]), 100 * float(r["at_most_of_june_2025"])) for r in rows("swift.csv")]
a.scatter(*zip(*L), marker="v", s=44, color=BLUE, edgecolor="white", linewidth=0.8, zorder=3)
a.scatter([2025.45], [100], s=85, color=ORANGE, edgecolor="white", linewidth=0.8, zorder=4)
a.axhline(100, color="#d9dde3", lw=1, zorder=1)
a.set_yscale("log"); a.set_ylim(3, 400); a.set_yticks([5, 10, 30, 100, 300]); a.set_yticklabels(["5", "10", "30", "100", "300"]); a.minorticks_off()
a.set_xlim(1990, 2028); a.set_xticks([1992, 2000, 2008, 2016, 2025])
a.text(2025, 125, "June 2025", ha="right", va="bottom", fontsize=10); a.text(1994, 9, "ROSAT", fontsize=10, color=SOFT); a.text(2012.9, 6, "Swift", ha="right", fontsize=10, color=SOFT)
a.set_ylabel("X-ray light, June 2025 = 100"); a.set_title("1. Dark before\n(triangles: it was fainter than this)", fontsize=11, loc="left")

q = [[float(v) for v in r.values()] for r in rows("pieces.csv")]
t, _, late, err = np.array(q).T
h = t / 3600
b.errorbar(h, late, err, fmt="o", color=BLUE, ms=6, lw=1.4, mec="white", mew=0.8, zorder=3)
w = 1 / err
M = np.vander(h, 3); p = np.linalg.lstsq(M * w[:, None], late * w, rcond=None)[0]
g = np.linspace(-12.5, 12.5, 100); b.plot(g, np.polyval(p, g), color=ORANGE, lw=2, zorder=2)
M1 = np.vander(h, 2); p1 = np.linalg.lstsq(M1 * w[:, None], late * w, rcond=None)[0]; b.plot(g, np.polyval(p1, g), color=SOFT, lw=1.3, ls=(0, (4, 3)), zorder=1)
b.set_ylim(-1.7, 2.6); b.set_xlim(-13.5, 13.5)
b.text(0, 2.05, "period gets shorter", ha="center", fontsize=10); b.text(-13, 0.95, "steady period", fontsize=10, color=SOFT)
b.set_xlabel("hours from the middle of the recording"); b.set_ylabel("pulse late by (seconds)"); b.set_title("2. The pulse quickens\n(12 and 13 June 2025)", fontsize=11, loc="left")

d = [x for x in fits.open(glob.glob(f"{sys.argv[1]}/hst/cut/*f475w.fits")[0]) if x.data is not None and x.data.ndim == 2][0]
z = WCS(d.header); s = z.proj_plane_pixel_scales()[0].to_value("arcsec")
x, y = z.wcs_world2pix([[150.76147, -26.14304]], 0)[0]; k = int(2.2 / s)
i, j = int(round(x)), int(round(y)); v = d.data[j - k : j + k + 1, i - k : i + k + 1]
box = [(-k - 0.5 + i - x) * s, (k + 0.5 + i - x) * s, (-k - 0.5 + j - y) * s, (k + 0.5 + j - y) * s]
lo, hi = np.nanpercentile(v, [10, 99.6])
c.imshow(np.arcsinh(np.clip((v - lo) / (hi - lo), -0.05, 3) * 6), origin="lower", cmap="gray_r", extent=box, interpolation="nearest")
for r, st in ((0.6, "-"), (0.9, (0, (4, 3)))):
    c.add_patch(plt.Circle((0, 0), r, fill=False, color=BLUE, lw=2, ls=st))
c.annotate("hot star", (-0.17, -0.2), (-1.75, -1.55), fontsize=10.5, arrowprops=dict(arrowstyle="-", color=ORANGE, lw=2), bbox=dict(fc="white", ec="none", pad=2))
c.plot([0.9, 1.9], [-1.8, -1.8], color=INK, lw=2.5); c.text(1.4, -1.72, "1 arcsecond", ha="center", va="bottom", fontsize=9.5, bbox=dict(fc="white", ec="none", pad=1.5))
c.set_xlim(-2.1, 2.1); c.set_ylim(-2.1, 2.1); c.set_xticks([]); c.set_yticks([])
c.set_title("3. A hot star at its place\n(blue circles: where the X-rays come from)", fontsize=11, loc="left")
for n in (a, b):
    n.spines[["top", "right"]].set_visible(False); n.tick_params(length=3)
f.tight_layout(w_pad=2)
m = io.BytesIO(); f.savefig(m, dpi=130); Image.open(m).convert("RGB").save(sys.argv[2], quality=86, method=6)
