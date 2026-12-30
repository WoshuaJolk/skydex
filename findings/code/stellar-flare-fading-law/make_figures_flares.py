"""Figures from flares.csv, results_flares.json and pysr_front_flares.csv. Usage: python3 make_figures_flares.py [OUT_DIR]"""

import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from flare_law import MID, RIVALS, Pipeline, curve, power
from scipy.optimize import least_squares

HERE = Path(__file__).resolve().parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE
INK, SOFT, GRID = "#191919", "#666666", "#e6e6e6"
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": INK, "axes.labelcolor": SOFT, "axes.edgecolor": "#bbbbbb", "xtick.color": SOFT, "ytick.color": SOFT, "axes.spines.top": False, "axes.spines.right": False, "axes.titlelocation": "left", "axes.titlesize": 12.5, "axes.titleweight": "bold"})
T = pd.read_csv(HERE / "flares.csv")
Y, W, STAR = T.filter(regex=r"^b\d\d$").to_numpy(float), T.fwhm_min.to_numpy(), T.star.to_numpy()
R = json.loads((HERE / "results_flares.json").read_text())
rng = np.random.default_rng(0)


def free_power(i, y=None):
    p = Pipeline(np.percentile(W[i], [17, 50, 83]))
    med = np.nanmedian(Y[i], 0)
    e = np.hypot(1.2533 * 1.4826 * np.nanmedian(abs(Y[i] - med), 0) / np.sqrt(len(i)), 0.003)

    def go(y):
        g = np.isfinite(y) & np.isfinite(e)
        return least_squares(lambda q: ((q[0] * p(lambda x: (1 + x / q[2]) ** -q[1]) - y) / e)[g], [1, 1.75, 1.667], bounds=([0.5, 0.3, 0.2], [2, 15, 30])).x[1]

    b = []
    stars = np.unique(STAR[i])
    where = {s: i[STAR[i] == s] for s in stars}
    for _ in range(60):
        b.append(go(np.nanmedian(Y[np.concatenate([where[s] for s in rng.choice(stars, len(stars))])], 0)))
    return go(med), np.percentile(b, 16), np.percentile(b, 84)


fig, (a, c) = plt.subplots(1, 2, figsize=(13, 5.2), dpi=130, gridspec_kw=dict(width_ratios=[1, 1.05], wspace=0.72))
g = np.linspace(2.7, 16, 100)
a.plot(g, power(g), color=INK, lw=2)
a.annotate("n = 1.91 √(width / 6 min)", (15.9, 1.62), ha="right", weight="bold")
for names, edges, col, mk, lab in [
    (["train", "H1", "H3"], [3, 3.6, 4.5, 5.6, 7.3, 10, 40], BLUE, "o", "TESS, 1,103 flares used to build the law"),
    (["H4"], [0, 6, 40], ORANGE, "s", "TESS, 58 flares of new stars"),
    (["Kepler", "GJ1243"], [0, 6, 40], AQUA, "D", "Kepler, 109 flares"),
]:
    m = T.set.isin(names).to_numpy()
    for k, (lo, hi) in enumerate(zip(edges[:-1], edges[1:])):
        i = np.flatnonzero(m & (W >= lo) & (W < hi))
        n, l, h = free_power(i)
        x = np.median(W[i])
        a.errorbar(x, n, [[max(0, n - l)], [max(0, h - n)]], fmt=mk, ms=9, color=col, mec="white", mew=1.5, elinewidth=2, label=lab if k == 0 else None, zorder=3)
        print(lab, lo, hi, len(i), round(x, 1), np.round([n, l, h], 2))
a.set(xlabel="width of the flare at half height (minutes)", ylabel="measured power n", title="Long flares fade more steeply", ylim=(0.9, 4), xlim=(2.4, 16.2))
a.grid(axis="y", color=GRID)
a.set_axisbelow(True)
a.legend(frameon=False, fontsize=9.5, loc="upper left")
names = ["this law (1)", *RIVALS]
sets = list(R)[:3]
order = sorted(names, key=lambda n: -np.mean([np.log(R[s]["chi2"][n] / R[s]["points"]) for s in sets]))
for j, n in enumerate(order):
    v = [R[s]["chi2"][n] / R[s]["points"] for s in sets]
    c.plot([min(v), max(v)], [j, j], color="#d0d0d0", lw=2, zorder=1)
    for x, col, mk in zip(v, (BLUE, ORANGE, AQUA), "osD"):
        c.plot(x, j, mk, ms=9, color=col, mec="white", mew=1.5)
c.set_yticks(range(len(order)), [n.replace("this law (1)", "this law (1 constant)").replace("(4)", "(4 constants)") for n in order])
for t in c.get_yticklabels():
    t.set_color(INK)
    if t.get_text().startswith("this"):
        t.set_weight("bold")
c.set_xscale("log")
c.axvline(1, color="#bbbbbb", lw=1, ls=(0, (4, 3)))
c.text(1.03, len(order) - 0.45, "noise level", color=SOFT, fontsize=9)
c.set(xlabel="misfit (chi-square per point), lower is better", title="Against every published shape", ylim=(-0.6, len(order) - 0.1))
c.set_xticks([0.5, 1, 3, 10, 30], ["0.5", "1", "3", "10", "30"])
c.minorticks_off()
c.grid(axis="x", color=GRID)
c.set_axisbelow(True)
c.spines["left"].set_visible(False)
c.tick_params(axis="y", length=0)
fig.savefig(OUT / "flare_tests.webp", bbox_inches="tight", pil_kwargs=dict(quality=88))

fig, (a, c) = plt.subplots(1, 2, figsize=(12, 4.6), dpi=130, gridspec_kw=dict(wspace=0.25))
m = T.set.isin(["train", "H1", "H3"]).to_numpy()
for (lo, hi), col, mk, lab in [((0, 4), BLUE, "o", "under 4 min"), ((8.5, 40), ORANGE, "s", "over 8.5 min")]:
    i = np.flatnonzero(m & (W >= lo) & (W < hi))
    p, y = Pipeline(np.percentile(W[i], [17, 50, 83])), np.nanmedian(Y[i], 0)
    e = 1.2533 * 1.4826 * np.nanmedian(abs(Y[i] - y), 0) / np.sqrt(len(i))
    q = p(curve(power(np.median(W[i]))))
    s = np.sum(q * y / (e**2 + 9e-6)) / np.sum(q * q / (e**2 + 9e-6))
    a.errorbar(MID * (1.02 if lo else 0.98), 100 * (y - s * q), 100 * e, fmt=mk, ms=6.5, color=col, mec="white", mew=1, elinewidth=1.5, label=f"flares {lab} wide ({len(i)})")
a.axhline(0, color=INK, lw=1.5)
a.set_xscale("log")
a.set_xticks([0.1, 0.3, 1, 3, 10], ["0.1", "0.3", "1", "3", "10"])
a.minorticks_off()
a.set(xlabel="time after the peak (flare widths)", ylabel="measured minus law (% of peak)", title="What the law leaves over", ylim=(-4.6, 3))
a.grid(axis="y", color=GRID)
a.legend(frameon=False, fontsize=10, loc="lower left")
F = pd.read_csv(HERE / "pysr_front_flares.csv")
F = F[F.search.str.startswith("height against time and width")].groupby("complexity").chi2.min().cummin()
c.plot(F.index, F.values, "-o", color=BLUE, lw=2, ms=8, mec="white", mew=1.5)
c.axhline(LAW := 277, color=ORANGE, lw=2)
c.text(1, LAW * 0.68, "this law: 277, one constant", color=INK, ha="left", va="top", weight="bold")
c.set_yscale("log")
c.annotate("first forms whose power\ngrows with flare width", (9, F[9]), (-6, 50), textcoords="offset points", color=SOFT, arrowprops=dict(arrowstyle="-", color="#bbbbbb"))
c.set(xlabel="length of the formula (PySR complexity)", ylabel="chi-square, 186 points", title="What the search found", ylim=(100, 1e6))
c.grid(axis="y", color=GRID)
fig.savefig(OUT / "flare_search.webp", bbox_inches="tight", pil_kwargs=dict(quality=88))
