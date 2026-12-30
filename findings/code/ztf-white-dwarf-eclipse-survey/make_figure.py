"""make_figure.py: draws figure.webp from the tables beside it (needs matplotlib, numpy, Pillow). Usage: python3 make_figure.py [output.webp]"""
import csv, sys, os, math
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
INK, SEC, GRID, BASE, BLUE = "#191919", "#666666", "#e7e7e7", "#c2c2c2", "#257de0"
SEQ = LinearSegmentedColormap.from_list("b", ["#eaf3fe", "#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac"])
plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Helvetica Neue", "Arial", "DejaVu Sans"], "font.size": 9.5, "text.color": INK, "axes.labelcolor": SEC, "xtick.color": SEC, "ytick.color": SEC, "axes.edgecolor": BASE})
P = [(float(r["period_h"]), float(r["length_min"]), float(r["depth_g_mag"]), r["brightness_G"], int(r["found"])) for r in rd("planted_eclipses.csv")]
def ci(k, n, z=1.96):                                       # Wilson 95% interval
    p = k / n; d = 1 + z * z / n; c = (p + z * z / 2 / n) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / 4 / n / n) / d; return c - h, c + h
fig = plt.figure(figsize=(5.0, 9.0), dpi=200, facecolor="white")
# A recovery by depth and length
ax = fig.add_axes([0.235, 0.705, 0.735, 0.2]); De = [0.1, 0.3, 0.7, 1.5, 3.0001]; Le = [2, 4.5, 7, 15, 22, 65.1]; M = np.zeros((4, 5)); C = np.zeros((4, 5), int)
for i in range(4):
    for j in range(5):
        k = [x[4] for x in P if De[i] <= x[2] < De[i + 1] and Le[j] - 0.01 <= x[1] < Le[j + 1]]; M[i, j] = np.mean(k); C[i, j] = len(k)
ax.pcolormesh(np.arange(6), np.arange(5), M, cmap=SEQ, vmin=0, vmax=0.9, edgecolors="white", linewidth=2)
for i in range(4):
    for j in range(5): ax.text(j + 0.5, i + 0.5, f"{100 * M[i, j]:.0f}%", ha="center", va="center", color="white" if M[i, j] > 0.64 else INK, fontsize=10.5)
ax.set_xticks(np.arange(5) + 0.5, ["2 to 4.5", "4.5 to 7", "7 to 15", "15 to 22", "22 to 65"]); ax.set_yticks(np.arange(4) + 0.5, ["0.1 to 0.3", "0.3 to 0.7", "0.7 to 1.5", "1.5 to 3"])
ax.set_xlabel("Length of the eclipse (minutes)", labelpad=3); ax.set_ylabel("Depth (mag, green)", labelpad=4); ax.tick_params(length=0)
for s in ax.spines.values(): s.set_visible(False)
fig.text(0.03, 0.973, "How many planted eclipses the search finds", fontsize=11.5, weight="bold"); fig.text(0.03, 0.949, "3,200 artificial eclipses in real ZTF light curves.", color=SEC, fontsize=9)
fig.text(0.03, 0.929, "The limit uses the three deeper rows: 51% found.", color=SEC, fontsize=9)
# B by period, C by brightness (0.3 to 3 mag only)
Q = [x for x in P if x[2] >= 0.3]
def dots(ax, groups, labels, xlabel):
    for i, g in enumerate(groups):
        k, n = sum(g), len(g); lo, hi = ci(k, n); ax.plot([i, i], [100 * lo, 100 * hi], color=BLUE, lw=2, solid_capstyle="round"); ax.plot(i, 100 * k / n, "o", ms=7, color=BLUE, mec="white", mew=1); ax.text(i, 100 * hi + 3, f"{100 * k / n:.0f}%", ha="center", va="bottom", fontsize=9, color=INK)
    ax.set_xticks(range(len(groups)), labels, fontsize=8.6); ax.set_ylim(0, 100); ax.set_xlim(-0.5, len(groups) - 0.5); ax.set_yticks([0, 25, 50, 75, 100]); ax.grid(axis="y", color=GRID, lw=0.8); ax.set_axisbelow(True); ax.tick_params(length=0); ax.set_xlabel(xlabel, labelpad=3)
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
E1 = [1, 2, 4, 8, 16, 24.01]; a = fig.add_axes([0.105, 0.455, 0.425, 0.155]); dots(a, [[x[4] for x in Q if E1[i] <= x[0] < E1[i + 1]] for i in range(5)], ["1-2", "2-4", "4-8", "8-16", "16-24"], "Period (hours)")
a.set_yticklabels(["0", "25", "50", "75", "100%"], fontsize=8.6)
B = ["below 18.5", "18.5 to 19", "19 to 19.5", "19.5 to 20"]; b = fig.add_axes([0.575, 0.455, 0.4, 0.155]); dots(b, [[x[4] for x in Q if x[3] == t] for t in B], ["<18.5", "18.5-19", "19-19.5", "19.5-20"], "Gaia magnitude (fainter to the right)"); b.set_yticklabels([])
fig.text(0.03, 0.63, "Best for short periods and bright stars", fontsize=11.5, weight="bold")
# D the main list
R = [r for r in rd("listed_stars.csv") if r["list"] == "main"]; cnt = lambda s: sum(r["status"] == s for r in R)
S = [("Known eclipsing systems", "known eclipser"), ("Known variables of other kinds", "known variable of another kind"), ("Detector artefacts", "detector artefact"), ("Periodic, no eclipse", "periodic, no eclipse"), ("Fade for weeks", "fades for weeks"), ("Unresolved, no clear eclipse", "unresolved")]
assert sum(cnt(k) for _, k in S) == len(R) == 211
c = fig.add_axes([0.5, 0.075, 0.42, 0.255]); y = np.arange(len(S))[::-1]; v = [cnt(k) for _, k in S]
c.barh(y, v, height=0.62, color=[BLUE] * 5 + ["#c2c2c2"]); c.set_yticks(y, [n for n, _ in S], fontsize=9, color=INK); c.set_xlim(0, 108); c.set_xticks([]); c.tick_params(length=0)
for i, k in zip(y, v): c.text(k + 2, i, str(k), va="center", fontsize=10, color=INK)
for s in ("top", "right", "bottom"): c.spines[s].set_visible(False)
fig.text(0.03, 0.378, "What the 211 stars on the main list are", fontsize=11.5, weight="bold"); fig.text(0.03, 0.354, "The new system, WDJ083605.04+225818.10, is on the second list.", color=SEC, fontsize=9)
fig.text(0.03, 0.022, "Bars on the dots: 95% intervals. Data: ZTF, Gaia, ATLAS.", color=SEC, fontsize=8.6)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, "figure.webp"); tmp = out + ".png"; fig.savefig(tmp, dpi=200); im = Image.open(tmp).convert("RGB"); im.save(out, "WEBP", quality=88, method=6); os.replace(tmp, os.path.splitext(out)[0] + ".png")
print(out, im.size, os.path.getsize(out)); print(np.round(100 * M).astype(int)[::-1]); print(C[::-1])
