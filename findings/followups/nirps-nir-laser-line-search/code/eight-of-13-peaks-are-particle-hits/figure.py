"""Draws the picture from pictures.csv.   python3 figure.py OUT.png   (numpy, matplotlib)"""
import csv, sys
import numpy as np
import matplotlib
matplotlib.use("agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": "#1f2328"})
BLUE = LinearSegmentedColormap.from_list("b", ["#ffffff", "#cfe0f3", "#7fb0de", "#2a6db5", "#123f73"])
PANELS = [("sky GJ 581", "Night-sky line, strong\n(GJ 581)"), ("sky Proxima Centauri", "The same line, weaker\n(Proxima)"),
          ("sky Barnard's Star", "The same line, about as\nweak as the peaks (Barnard)"), ("made-up", "Made-up laser line as weak\nas the peaks (Proxima)"),
          ("10365.51", "Peak: Barnard\n10365.51 Å"), ("12609.76", "Peak: Barnard\n12609.76 Å"), ("16534.98", "Peak: Barnard\n16534.98 Å"),
          ("12186.46", "Peak: GJ 581\n12186.46 Å"), ("16597.25", "Peak: GJ 581\n16597.25 Å"), ("10718.94", "Peak: Proxima\n10718.94 Å"),
          ("11978.01", "Peak: Proxima\n11978.01 Å"), ("16453.05", "Peak: Proxima\n16453.05 Å")]
data = {}
for r in csv.DictReader(open("pictures.csv")):
    data.setdefault(r["picture"], []).append([float(r[k]) for k in ("row", "light", "strip")])
fig, axes = plt.subplots(3, 4, figsize=(9, 6))
for a, (name, title) in zip(axes.flat, PANELS):
    v = np.array(data[name]).reshape(-1, 27, 3)
    row, light, strip = v[:, 0, 0], v[:, :, 1], np.flatnonzero(v[0, :, 2])
    top = np.sort(light[abs(row) <= 5].ravel())[-3]                       # third brightest pixel = darkest blue
    a.imshow(np.clip(light / top, 0, 1), cmap=BLUE, origin="lower", interpolation="nearest",
             extent=(-.5, 26.5, row[0] - .5, row[-1] + .5))
    for edge in (strip[0] - .5, strip[-1] + .5):
        a.axvline(edge, color="#6b7480", lw=1, ls=(0, (4, 3)))
    real = not name[0].isdigit()
    a.set_title(title, fontsize=10.5, loc="left", color="#8a3d12" if real else "#1f2328")
    a.set_xticks([]), a.set_yticks([])
    for s in a.spines.values():
        s.set_color("#c98f6b" if real else "#a8b0b9")
fig.subplots_adjust(left=.01, right=.99, top=.925, bottom=.01, hspace=.3, wspace=.06)
fig.savefig(sys.argv[1], dpi=130)
