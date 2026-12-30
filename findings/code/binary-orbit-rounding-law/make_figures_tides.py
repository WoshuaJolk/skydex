"""Figures from the attached tables. Usage: python3 make_figures_tides.py [OUT_DIR]"""

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
import numpy as np
import pandas as pd
from tide_law import FORMS, FROZEN, reach

HERE = Path(__file__).resolve().parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE
INK, SOFT, GRID = "#191919", "#666666", "#e6e6e6"
BLUE, ORANGE, AQUA, GRAY = "#257de0", "#f47230", "#00b894", "#8b93a1"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": INK, "axes.labelcolor": SOFT, "axes.edgecolor": "#bbbbbb", "xtick.color": SOFT, "ytick.color": SOFT, "axes.spines.top": False, "axes.spines.right": False, "axes.titlelocation": "left", "axes.titlesize": 12.5, "axes.titleweight": "bold"})
S = pd.read_csv(HERE / "training_sample.csv")


def ticks(ax, v, axis="x"):
    getattr(ax, f"set_{axis}ticks")(v, [f"{x:g}" for x in v])
    getattr(ax, f"{axis}axis").set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax.tick_params(which="minor", length=0)


fig, (a, c) = plt.subplots(1, 2, figsize=(12, 4.8), dpi=130, sharey=True, gridspec_kw=dict(wspace=0.08))
for (lo, hi, lab), col, mk in zip([(0.7, 1.8, "0.7–1.8 Suns"), (3.2, 8.5, "3–8.5 Suns"), (28, 60, "28–60 Suns")], (BLUE, ORANGE, AQUA), "osD"):
    q = S[(S.radius >= lo) & (S.radius < hi)]
    for ax, v in ((a, q.separation), (c, q.separation / reach(q.radius))):
        k = np.floor(np.log(v) / 0.22)
        g = q.eccentricity.groupby(k).agg(["median", "size", lambda x: x.quantile(0.25), lambda x: x.quantile(0.75)])
        g = g[g["size"] >= 25]
        x = np.exp((g.index + 0.5) * 0.22)
        ax.fill_between(x, g.iloc[:, 2], g.iloc[:, 3], color=col, alpha=0.13, lw=0)
        ax.plot(x, g["median"], "-" + mk, color=col, lw=2, ms=7, mec="white", mew=1.2, label=lab)
a.set(xscale="log", xlabel="separation (radii of the Sun)", ylabel="eccentricity of the orbit", title="Each kind of star has its own limit", ylim=(0, 0.6))
c.set(xscale="log", xlabel="separation / (0.10 au + 4.3 star radii)", title="Divided by the law, the limits line up")
c.axvline(1, color=INK, lw=1.5, ls=(0, (4, 3)))
ticks(a, [10, 30, 100, 300, 1000])
ticks(c, [0.1, 0.3, 1, 3, 10])
a.legend(frameon=False, title="radius of the star", alignment="left", loc="upper left")
for ax in (a, c):
    ax.grid(axis="y", color=GRID)
    ax.set_axisbelow(True)
fig.savefig(OUT / "collapse.webp", bbox_inches="tight", pil_kwargs=dict(quality=88))

fig, (a, c) = plt.subplots(1, 2, figsize=(12, 4.8), dpi=130, gridspec_kw=dict(wspace=0.25))
U = pd.read_csv(HERE / "test_steps.csv")
T = U[U.set == "Gaia, stars left out"]
for k, lab, col, mk in [("k (R + R0)", "this law", BLUE, "o"), ("A R^b", "power of the radius (2 constants)", ORANGE, "s"), ("k R (tides alone, fixed a/R)", "tides alone, fixed a/R", GRAY, "D")]:
    v = T.step / FORMS[k][0](T.radius, T.mass, T.teff, FROZEN[k])
    a.errorbar(T.radius, v, v * T.step_error, fmt="-" + mk, color=col, lw=1.6, ms=8, mec="white", mew=1.3, elinewidth=1.6, label=lab)
P = U[U.set.isin(["APOGEE", "SB9"])]
for n, mk in (("APOGEE", "^"), ("SB9", "v")):
    q = P[P.set == n]
    a.plot(q.radius, q.step / reach(q.radius), mk, ms=7, mfc="none", mec=AQUA, mew=1.6, label=f"this law, {n} orbits")
a.axhline(1, color=INK, lw=1.5)
a.set(xscale="log", yscale="log", xlabel="radius of the star (Suns)", ylabel="measured limit / predicted", title="Stars not used to find it", ylim=(0.2, 2.9))
ticks(a, [1, 3, 10, 30, 100])
ticks(a, [0.25, 0.4, 0.6, 1, 1.6, 2.5], "y")
a.grid(axis="y", color=GRID)
a.legend(frameon=False, fontsize=9.5, loc="lower left")
F = pd.read_csv(HERE / "pysr_front_tides.csv").groupby("complexity").rms_dex.min().cummin()
c.plot(F.index, F, "-o", color=BLUE, lw=2, ms=8, mec="white", mew=1.5)
c.annotate("k (R + R0)", (5, F[5]), (0, -22), textcoords="offset points", weight="bold", ha="center")
c.set(xlabel="length of the formula (PySR complexity)", ylabel="rms error (dex)", title="What the search found", ylim=(0, 0.4))
c.grid(axis="y", color=GRID)
fig.savefig(OUT / "tests.webp", bbox_inches="tight", pil_kwargs=dict(quality=88))
