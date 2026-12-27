"""Draw the two figures in the note from the CSV files.

Usage: python 4_figures.py
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from common import DATA, FIGS, GAIA0

INK, BLUE, RED, GREY = "#1f2933", "#2a5d8f", "#b4442c", "#8a939c"
plt.rcParams.update({"font.family": ["Helvetica", "Arial", "DejaVu Sans"], "font.size": 10, "axes.edgecolor": GREY,
                     "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
                     "axes.spines.top": False, "axes.spines.right": False})
read = lambda n: pd.read_csv(os.path.join(DATA, n))


def figure1():
    lc, ecl = read("lightcurve_30min.csv"), read("eclipses.csv")
    fig, ax = plt.subplots(1, 4, figsize=(12, 3.9), sharey=True, constrained_layout=True,
                           gridspec_kw={"width_ratios": [1, 1, 2, 1]})
    for a, s, title in zip(ax, (3, 30, 97, 105), ("Sep–Oct 2018", "Sep–Oct 2020", "Sep–Nov 2025", "Jun–Jul 2026")):
        d = lc[lc.sector == s]
        t, c = d.btjd.values, d.relative_flux.values * 100
        t0, stray = np.floor(t.min()), d.stray_to_star.values > 6
        a.axhline(100, color="#c9d0d6", lw=.8, zorder=0)
        a.plot((t - t0)[stray], c[stray], ".", color="#c3cad0", ms=3)
        a.plot((t - t0)[~stray], c[~stray], ".", color=BLUE, ms=3)
        a.set_title(f"Sector {s}\n{title}", loc="left", fontsize=10.5, color=INK)
        a.set_xlabel(f"Days since BTJD {t0:.0f}")
        a.set_ylim(56, 104)
        for _, e in ecl[ecl.sector == s].iterrows():
            low = np.nanmin(c[np.abs(t - e.mid_btjd) < .1])
            a.annotate(e.eclipse if s == 105 else e.eclipse[0].upper(), (e.mid_btjd - t0, low), (0, -5),
                       textcoords="offset points", ha="center", va="top", fontsize=9, color=RED)
    ax[0].set_ylabel("Brightness (% of normal)")
    fig.savefig(os.path.join(FIGS, "figure1.png"), dpi=200)


def figure2():
    d, P = read("gaia_dr4_velocities.csv"), 17.084
    t, v, e = d.bjd.values - GAIA0, d.rv_km_s.values, np.hypot(d.rv_error_km_s.values, 2)
    A = lambda x: np.c_[np.ones(len(x)), np.sin(2 * np.pi * x / P), np.cos(2 * np.pi * x / P)]
    b = np.linalg.lstsq(A(t) / e[:, None], v / e, rcond=None)[0]
    g = np.linspace(0, 1, 300)
    fig, a = plt.subplots(figsize=(6.4, 3.9), constrained_layout=True)
    a.plot(g, A(g * P) @ b, color=GREY, lw=1.4)
    a.errorbar((t / P) % 1, v, e, fmt="o", color=BLUE, ms=4.5, lw=1)
    a.set(xlabel="Orbital phase (17.084-day period)", ylabel="Radial velocity (km/s)", xlim=(0, 1))
    fig.savefig(os.path.join(FIGS, "figure2.png"), dpi=200)


if __name__ == "__main__":
    figure1()
    figure2()
