#!/usr/bin/env python3
"""Draw the diagnostic figure of the follow-up from the CSV files that audit.py writes (needs numpy and matplotlib)."""
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[1] / "assets" / "photon-audit" / "audit.webp"
BLUE, RED, GREY, DARK = "#1F5FA8", "#C8401F", "#6B6B6B", "#222222"
load = lambda name: list(csv.DictReader(open(HERE / name)))
num = lambda rows, col: np.array([float(r[col]) for r in rows])


def draw():
    plt.rcParams.update({"font.family": "sans-serif", "font.size": 8, "axes.titlesize": 9, "axes.labelsize": 8.5, "xtick.labelsize": 7.5,
                         "ytick.labelsize": 7.5, "axes.spines.top": False, "axes.spines.right": False, "axes.titlelocation": "left",
                         "lines.linewidth": 1.2, "savefig.dpi": 160})
    fig, axes = plt.subplots(2, 2, figsize=(8.0, 5.8), layout="constrained")
    a, b, c, d = axes.flat

    f = load("flare.csv")
    t = (num(f, "mjd_tt") - 60407.68066) * 24 * 60          # zero is 16:19 UTC
    for s, off in ((t < 60, 0), (t > 60, 0)):
        a.plot(t[s], num(f, "rate_0p5_10_kev")[s], color=BLUE)
        a.plot(t[s], np.maximum(num(f, "rate_12_15_kev")[s], 0.03), color=RED, ls="--")
    a.set(yscale="log", ylim=(0.02, 4e4), xlabel="Minutes after 16:19 UTC, 7 April 2024", ylabel="Counts per second", title="The 7 April event is a particle flare")
    a.set_yticks([0.1, 1, 10, 100, 1000, 10000], ["0.1", "1", "10", "100", "1k", "10k"])
    a.text(100, 9000, "0.5-10 keV", color=BLUE, ha="center")
    a.text(100, 0.9, "12-15 keV, where the\nstar gives almost nothing", color=RED, ha="center", va="center")

    s = load("scan_half_b.csv")
    b.plot(num(s, "orbital_period_s") / 3600, num(s, "highest_excess_power"), color=BLUE, lw=0.9)
    b.set(xscale="log", xlim=(0.4, 17), ylim=(50, 235), xlabel="Trial orbital period (hours)", ylabel="Summed power above noise", title="Half the data, searched blind, finds the orbit")
    b.set_xticks([0.5, 1, 2, 5, 10], ["0.5", "1", "2", "5", "10"])
    b.minorticks_off()
    b.annotate("2.708 h", (2.708, 210), (4.3, 218), color=DARK, va="center", arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8))

    r = load("amplitude.csv")
    star = [q for q in r if q["group"].startswith("Star")]
    flare = [q for q in r if not q["group"].startswith("Star")]
    c.errorbar(num(star, "rate_per_s"), num(star, "pulsed_rate_per_s"), num(star, "error_per_s"), fmt="o", ms=4, color=BLUE, elinewidth=1)
    c.errorbar(num(flare, "rate_per_s"), num(flare, "pulsed_rate_per_s"), num(flare, "error_per_s"), fmt="D", ms=5.5, color=RED, elinewidth=1.3)
    x = np.array([0, 280])
    c.plot(x, 0.0279 * x, color=GREY, lw=0.9, ls="--", zorder=0)
    c.set(xlim=(0, 285), ylim=(-0.9, 8), xlabel="Count rate (per second)", ylabel="Pulsed counts per second", title="The pulse follows the star, not the flare")
    c.text(150, 5.3, "2.79 % of the rate", color=GREY, ha="right")
    c.text(262, 2.0, "flare data the\nfinding kept", color=RED, ha="center", va="bottom")
    c.text(95, 1.4, "star, flares\nremoved", color=BLUE, va="center")

    o = load("doppler.csv")
    for g, color, m in (("NICER, 2024", BLUE, "o"), ("RXTE, 2005", RED, "s")):
        q = [v for v in o if v["group"] == g]
        d.errorbar(num(q, "orbit"), num(q, "offset_mhz"), num(q, "error_mhz"), fmt=m, ms=4, color=color, elinewidth=1, label=g, mfc=color if m == "o" else "white")
    x = np.linspace(0, 1, 200)
    d.plot(x, -13.396 * np.cos(2 * np.pi * x), color=GREY, lw=0.9, zorder=0, label="Fitted orbit")
    d.set(xlim=(-0.03, 1.03), ylim=(-19, 24), xlabel="Place in the orbit (turns)", ylabel="Frequency minus 443.0618 Hz (mHz)", title="Two telescopes, 18 years apart, one orbit")
    d.legend(frameon=False, loc="upper left", ncols=3, columnspacing=1.0, handletextpad=0.4, fontsize=7.5)
    for ax, letter in zip(axes.flat, "abcd"):
        ax.text(-0.02, 1.09, letter, transform=ax.transAxes, fontsize=11, fontweight="bold", ha="right", va="bottom")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, pil_kwargs={"lossless": True})
    return fig


if __name__ == "__main__":
    draw()
    print("wrote", OUT.name)
