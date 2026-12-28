"""Draws the figure from results.json (run clock.py first). Usage: python3 make_figure.py OUTPUT.webp  (needs numpy, matplotlib, pillow)"""
import json, os, sys, numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.json"))); INK, SUB, GRID = "#191919", "#666666", "#e4e4e4"
plt.rcParams.update({"font.size": 12, "text.color": INK, "axes.labelcolor": INK, "xtick.color": SUB, "ytick.color": SUB, "axes.edgecolor": "#bbbbbb", "axes.spines.top": False, "axes.spines.right": False, "font.family": "DejaVu Sans"})
fig, a = plt.subplots(figsize=(10, 6.4), dpi=130); fig.subplots_adjust(left=.095, right=.985, top=.9, bottom=.1); c = R["curve"]; t, v, s = (np.array(c[k]) for k in ("year", "late_s", "sd"))
a.axhline(0, color=SUB, lw=1.5, ls="--"); a.fill_between(t, v - s, v + s, color="#d9d9d9", lw=0); a.plot(t, v, color=INK, lw=2, label="changing clock, fitted to Gaia and ZTF only (band: one sigma)")
for n, col, m, ms in (("Gaia", "#f47230", "s", 9), ("ZTF", "#00b894", "D", 9), ("TESS", "#257de0", "o", 11)):
    q = [r for r in R["seasons"] if r[0] == n]; a.errorbar([r[1] for r in q], [r[2] for r in q], [r[3] for r in q], fmt=m, ms=ms, color=col, mec="white", mew=1.2, elinewidth=2, zorder=6 if n == "TESS" else 5, label=n + (" (not used in the fit)" if n == "TESS" else ""))
a.text(2014.75, 14, "best steady clock", color=SUB, fontsize=11, va="bottom"); a.set(xlim=(2014.6, 2026.5), ylim=(-600, 400), xticks=range(2015, 2027), xlabel="Year", ylabel="Pulse arrives late (seconds)"); a.grid(axis="y", color=GRID); a.set_axisbelow(True)
a.set_title("24.35-minute pulses of Gaia DR4 5751661843066024576 against a steady clock", loc="left", fontsize=13, fontweight="bold"); H, L = a.get_legend_handles_labels(); a.legend(H, L, frameon=False, loc="lower center", fontsize=11, bbox_to_anchor=(.47, 0)); fig.savefig(sys.argv[1], pil_kwargs=dict(quality=84, method=6)); print(os.path.getsize(sys.argv[1]), "bytes")
