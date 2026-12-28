"""Draws figure.webp from the tables and results.json. Needs numpy, matplotlib, pillow. Usage: python make_figure.py OUTPUT.webp"""
import csv, json, os, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); DAY = 86400.
rows = lambda n: list(csv.DictReader(open(os.path.join(HERE, n))))
J = json.load(open(os.path.join(HERE, "results.json"))); ref = J["ephemeris"]["six rows +65.184 s"]; T0, P = ref["T0"], ref["P"]
oc = lambda t: (t - T0 - P * np.round((t - T0) / P)) * DAY
yr = lambda t: 2000 + (np.asarray(t) - 2451544.5) / 365.25
wu = lambda t: ((2453702.6073468 + np.round((t - T0) / P) * 2.218575184) - (T0 + np.round((t - T0) / P) * P)) * DAY
R = rows("hd189733_times.csv"); t = np.array([float(r["time_as_used_by_wu2026"]) for r in R]); src = np.array([r["source"] for r in R]); e = np.array([float(r["err_s"]) for r in R])
S = rows("tess_times.csv"); ts = np.array([float(r["bjd_tdb"]) for r in S]); es = np.array([float(r["err_s"]) for r in S]); sec = np.array([int(r["sector"]) for r in S])
BLUE, ORANGE, INK, MUTE, GRID, DARK = "#257de0", "#f47230", "#191919", "#666666", "#e6e6e6", "#4a4a4a"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "text.color": INK, "axes.edgecolor": "#bbbbbb", "axes.labelcolor": MUTE, "xtick.color": MUTE, "ytick.color": MUTE})
f, (a, b) = plt.subplots(2, 1, figsize=(8, 8.2), gridspec_kw=dict(height_ratios=[1.25, 1], hspace=.30, left=.105, right=.97, top=.93, bottom=.075))
m = src == "Morvan2020"; j = src == "Wu2026"; g = np.linspace(2453900, 2460700, 50)
for x in (a, b):
    x.set_facecolor("white"); x.grid(axis="y", color=GRID, lw=1); x.set_axisbelow(True); [x.spines[k].set_visible(False) for k in ("top", "right", "left")]; x.tick_params(length=0)
pt = lambda ax, x, y, s, c, l, ms=8.5: ax.errorbar(x, y, s, fmt="o", ms=ms, mfc=c, mec="white", mew=1.4, ecolor=c, elinewidth=1.4, label=l, zorder=4)
a.plot(yr(g), wu(g), color=ORANGE, lw=2, label="Ephemeris printed in 2026 (Wu et al.), fitted to the times as listed"); a.plot(yr(g), 0 * g, color=BLUE, lw=2, label="The same fit with the six times put on TDB")
pt(a, yr(t[m]), oc(t[m]), e[m], ORANGE, "Six Spitzer transits as listed"); pt(a, yr(t[m]), oc(t[m] + 65.184 / DAY), e[m], BLUE, "The same six, put on TDB (+65.184 s)")
for i, k in enumerate((41, 54, 81)):
    q = sec == k; w = es[q]**-2; y = oc(ts[q]); mm = (y * w).sum() / w.sum(); pt(a, yr(ts[q].mean()), mm, w.sum()**-.5 * max(1, (((y - mm)**2 * w).sum() / (q.sum() - 1))**.5), DARK, "TESS, mean of each sector" if i == 0 else None)
a.errorbar(yr(t[j]), oc(t[j]), e[j], fmt="D", ms=7, mfc="white", mec=DARK, mew=1.6, ecolor=DARK, label="Webb (Wu et al. 2026)", zorder=5)
a.set_xlim(2006.6, 2025.4); a.set_ylim(-95, 62); a.set_yticks([-80, -60, -40, -20, 0, 20]); a.set_xticks(range(2007, 2026, 3)); a.set_ylabel("Transit late (+) or early (−), seconds")
a.set_title("HD 189733 b: six old times that match UTC, not TDB, tilt the fit", loc="left", fontsize=12.5, fontweight="bold", color=INK, pad=12)
a.legend(loc="upper left", ncol=2, frameon=False, fontsize=8.8, handlelength=1.6, columnspacing=1.4, borderaxespad=0.1)
q = sec == 81; d0 = 2460506.5; g = np.array([2460505., 2460533.])
b.plot(g - d0, wu(g), color=ORANGE, lw=2); b.plot(g - d0, 0 * g, color=BLUE, lw=2); pt(b, ts[q] - d0, oc(ts[q]), es[q], DARK, None)
b.set_xlim(-1.5, 26.5); b.set_ylim(-22, 21); b.set_yticks([-20, -10, 0, 10, 20]); b.set_xticks([0, 5, 10, 15, 20, 25]); b.set_xticklabels(["15 July 2024", "20 July", "25 July", "30 July", "4 August", "9 August"]); b.set_ylabel("Transit late (+) or early (−), seconds")
b.text(7.2, wu(g)[0] + 2.7, "2026 ephemeris as printed", ha="center", va="bottom", fontsize=9.5); b.text(7.2, .8, "Same fit, six times put on TDB", ha="center", va="bottom", fontsize=9.5)
w = J["observed_minus_predicted_s"]; x, y = w["Wu et al. 2026, as printed"]["81"], w["Wu list, six rows +65.184 s"]["81"]
b.set_title(f"Nine later TESS transits, in neither fit: on average {abs(x[0]):.0f} ± {x[1]:.0f} s before the\nprinted ephemeris, {abs(y[0]):.0f} ± {y[1]:.0f} s before the corrected one", loc="left", fontsize=10.5, color=INK, pad=10)
f.savefig("fig.png", dpi=150)
from PIL import Image
Image.open("fig.png").convert("RGB").save(sys.argv[1], "WEBP", quality=88); os.remove("fig.png"); print(sys.argv[1], os.path.getsize(sys.argv[1]))
