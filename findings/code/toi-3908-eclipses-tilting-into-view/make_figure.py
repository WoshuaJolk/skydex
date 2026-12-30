"""Draws the figure from the tables in this folder. Usage: python3 make_figure.py OUT.webp   (numpy, scipy, matplotlib, pillow)"""
import io, math, os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
import eclipse_model as M, forecast, second_survey as S

INK, SOFT, GRID, ORANGE = "#191919", "#5c5c5c", "#e4e4e4", "#d9591c"
SEASONS = [((16,), "2019", "#9a9a9a"), ((23,), "2020", "#86b6ef"), ((49, 50), "2022", "#3987e5"), ((76, 77), "2024", "#104281")]
ATLAS = [((2016, 2022), "2016 to 2021", "#9a9a9a"), ((2022, 2024), "2022 and 2023", "#3987e5"), ((2024, 2027), "2024 to 2026", "#104281")]
plt.rcParams.update({"font.size": 13, "font.family": "DejaVu Sans", "text.color": INK, "axes.labelcolor": INK, "xtick.color": SOFT, "ytick.color": SOFT, "axes.edgecolor": "#b5b5b5", "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": .8})
p = forecast.chain(1.18).x; begun, mid, end = (forecast.dates(p, 1.18)[k] for k in (1, 0, 2))
fig = plt.figure(figsize=(12.4, 9.6), dpi=130); g = fig.add_gridspec(2, 2, left=.075, right=.985, top=.945, bottom=.075, hspace=.33, wspace=.17, height_ratios=(1, 1))


def dress(ax, title):
    ax.set_title(title, loc="left", fontsize=15, fontweight="bold", pad=8); ax.grid(axis="y", color=GRID, lw=.8); ax.set_axisbelow(True)


ax = fig.add_subplot(g[0, 0]); dress(ax, "TESS"); X = np.linspace(-2.6, 2.6, 300)
for secs, lab, col in SEASONS:
    x, y, e = [], [], []
    for s in secs:
        a, b, c, cad = M.DATA[s]; dt = p[4 + M.SECS.index(s)]; m = M.curve(a - dt, cad, math.sin(math.radians(p[2] + p[3] * (M.YEAR[s] - 2022))), p[0], p[1], forecast.PER, 1.18); w = 1 / c ** 2; x.append(a - dt); y.append(b - ((b - m) * w).sum() / w.sum()); e.append(c)
    x, y, e = map(np.concatenate, (x, y, e)); step = .25; q = []
    for a in np.arange(-2.625, 2.6, step):
        k = (x >= a) & (x < a + step)
        if k.sum() > 1:
            w = 1 / e[k] ** 2; v = (y[k] * w).sum() / w.sum(); q.append((a + step / 2, v, max(w.sum() ** -.5, (y[k].std() / k.sum() ** .5))))
    q = np.array(q).T; ax.errorbar(*q, fmt="o", ms=4.6, color=col, elinewidth=1, label=lab)
    ax.plot(X, M.curve(X, np.full(300, .1), math.sin(math.radians(p[2] + p[3] * (np.mean([M.YEAR[s] for s in secs]) - 2022))), p[0], p[1], forecast.PER, 1.18), color=col, lw=1.8)
ax.set_xlim(-2.7, 2.7); ax.set_ylim(-6.6, 1.2); ax.set_xlabel("hours from mid-dip"); ax.set_ylabel("light (percent)"); ax.legend(frameon=False, loc="lower left", handletextpad=.2)
ax = fig.add_subplot(g[0, 1]); dress(ax, "ATLAS, at the times that TESS predicts")
for (a, b), lab, col in ATLAS:
    r = S.atlas("TOI-3908", a, b, resamples=2); h, y = r["h"], r["light"] - 100; q = []; step = .5
    for c in np.arange(-3.25, 3.2, step):
        k = (h >= c) & (h < c + step)
        if k.sum() > 3:
            q.append((c + step / 2, np.mean(y[k]), y[k].std() / k.sum() ** .5))
    ax.errorbar(*np.array(q).T, fmt="o-", ms=5.5, lw=1.8, color=col, elinewidth=1.2, label=lab)
ax.set_xlim(-2.7, 2.7); ax.set_ylim(-6.6, 1.2); ax.set_xlabel("hours from mid-dip"); ax.legend(frameon=False, loc="lower left", handlelength=1.2)
ax = fig.add_subplot(g[1, :]); dress(ax, "Depth of the dips and what comes next"); T = np.linspace(2014, 2039, 900); Y = forecast.depth(p, 1.18, T); now = 2026.98
ax.plot(T[T <= now], Y[T <= now], color="#104281", lw=2.2); ax.plot(T[T >= now], Y[T >= now], color="#104281", lw=2.2, ls=(0, (4, 3)))
D = [r for r in S.table("dips.csv") if r["star"] == "TOI-3908"]; ax.errorbar([float(r["year"]) for r in D], [float(r["depth_ppm"]) / 1e4 for r in D], [float(r["depth_error"]) / 1e4 for r in D], fmt="o", ms=8, color="#104281", label="TESS", zorder=4)
Q = [S.atlas("TOI-3908", a, b, resamples=400) for a, b in ((2016, 2020), (2020, 2022), (2022, 2023), (2023, 2024), (2024, 2025), (2025, 2026), (2026, 2027))]; ax.errorbar([r["year"] for r in Q], [r["depth"] for r in Q], [r["error"] for r in Q], fmt="s", ms=7.5, color=ORANGE, elinewidth=1.4, label="ATLAS", zorder=3)
G = S.gaia("TOI-3908", "g", 1.5); ax.errorbar([G["years"].mean()], [G["depth"]], [G["error"]], fmt="D", ms=7, color=SOFT, mfc="white", mew=1.6, elinewidth=1.4, label="Gaia", zorder=3)
ax.axvline(now, color=SOFT, lw=1, ls=":"); ax.text(now + .15, .25, "today", color=SOFT, fontsize=12)
ax.annotate(f"deepest about {mid:.0f}", (mid, forecast.depth(p, 1.18, mid)), (mid + .9, 8.55), color=INK, fontsize=13, va="center"); ax.annotate("forecast for a steady tilt", (2032.2, forecast.depth(p, 1.18, 2032.2)), (2032.6, 4.6), color=INK, fontsize=13)
ax.set_xlim(2014, 2039); ax.set_ylim(-.35, 9.2); ax.set_xlabel("year"); ax.set_ylabel("depth (percent)"); ax.legend(frameon=False, loc="upper left")
buf = io.BytesIO(); fig.savefig(buf, format="png", facecolor="white"); im = Image.open(buf).convert("RGB"); im = im.resize((1500, round(im.height * 1500 / im.width)), Image.LANCZOS); im.save(sys.argv[1], quality=80, method=6); print(im.size, os.path.getsize(sys.argv[1]))
