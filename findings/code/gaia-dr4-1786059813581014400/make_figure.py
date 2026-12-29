"""Draws the figure from the tables in this folder: uv run --with numpy,scipy,astropy,matplotlib,pillow python make_figure.py OUT.webp"""
import sys, io, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt; from PIL import Image
from lensfit import *
INK, GREY, BLUE, ORANGE, LINE = "#191919", "#666666", "#257de0", "#f47230", "#8a8a8a"
plt.rcParams.update({"font.size": 13, "font.family": "DejaVu Sans", "text.color": INK, "axes.labelcolor": GREY, "xtick.color": GREY, "ytick.color": GREY, "axes.edgecolor": "#c8c8c8", "axes.spines.top": False, "axes.spines.right": False})
yr = lambda d: 2010 + np.asarray(d) / 365.25; g = np.arange(1700., 3650., 1.); sg = sun(g); rz = RATIO["z"][0]
a, b, c = fit(lens, "lens", 5, use=False)[0], fit(lens, "lens", 3, use=False)[0], fit(two, "two", 7, use=False, tries=12000, top=60)[0]
curves = [("one lens, seen from the moving Earth", lens(a), lens(a, *sg, g), INK, "-", 2), ("two lensed stars, Earth's motion left out", two(c), two(c, g), LINE, (0, (1.2, 1.6)), 2), ("one lens, Earth's motion left out", lens(b), lens(b, *sg, g), LINE, (0, (5, 2.5)), 1.6)]
fig, ax = plt.subplots(2, 1, figsize=(10.5, 9.2)); fig.subplots_adjust(left=.085, right=.985, top=.955, bottom=.065, hspace=.27)
ax[0].errorbar(yr(T), num(G, "g"), 1.0857 * E / F, fmt="o", ms=6, color=BLUE, mec="white", mew=.5, elinewidth=.8, zorder=3, label="Gaia G, each passage")
for lab, S, C, col, ls, lw in curves:
    q, h = fluxes(S[:N]); ax[0].plot(yr(g), QUIET - 2.5 * np.log10(q + h * C), color=col, ls=ls, lw=lw, label=lab, zorder=2 if ls != "-" else 2.5)
    ax[1].plot(yr(g), 2.5 * np.log10(1 + min(rz * h / q, 1) * C), color=col, ls=ls, lw=lw, zorder=2)
ax[0].set_ylim(19.36, 17.88); ax[0].set_xlim(2014.7, 2020.05); ax[0].set_ylabel("G magnitude"); ax[0].legend(frameon=False, fontsize=12, loc="upper left", handlelength=2.6); ax[0].set_title("The whole Gaia light curve", loc="left", fontsize=14)
v = np.r_[0, np.cumsum(np.diff(T) > 3)]; q = fluxes(lens(a)[:N])[0]
P = np.array([(np.average(T[v == i], weights=E[v == i] ** -2), np.average(F[v == i], weights=E[v == i] ** -2) / q, (E[v == i] ** -2).sum() ** -.5) for i in np.unique(v)]).T
ax[1].errorbar(yr(P[0]), 2.5 * np.log10(1 + rz * (P[1] - 1)), 1.0857 * rz * P[2] / P[1], fmt="o", ms=8, color=BLUE, mec="white", mew=.5, elinewidth=1, zorder=3, label="Gaia visits, turned from G to z")
ax[1].errorbar(yr(TD[:1]), -DV[:1], DE[:1], fmt="s", ms=9, color=ORANGE, mec="white", mew=.5, elinewidth=1.4, capsize=3, zorder=4, label="DECam z image of 15 August 2016")
ax[1].set_xlim(2016.2, 2017.08); ax[1].set_ylim(-.01, .27); ax[1].set_xticks([2016.25, 2016.5, 2016.75, 2017.0], ["April 2016", "July 2016", "October 2016", "January 2017"]); ax[1].set_ylabel("brighter than quiet, z band (mag)"); ax[1].legend(frameon=False, fontsize=12, loc="upper left"); ax[1].set_title("The first, low maximum (lines fitted to Gaia alone)", loc="left", fontsize=14)
buf = io.BytesIO(); fig.savefig(buf, dpi=130, facecolor="white"); Image.open(buf).convert("RGB").save(sys.argv[1], "WEBP", quality=86, method=6)
