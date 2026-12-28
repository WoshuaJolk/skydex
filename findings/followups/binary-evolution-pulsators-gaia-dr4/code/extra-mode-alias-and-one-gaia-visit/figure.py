"""Draws the figure from the attached tables: python figure.py OUTPUT.png    # numpy, scipy, matplotlib"""
import sys

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from analysis import P1, PORB, WIDTH, sine, trig, velocities, windows

BLUE, ORANGE, INK, MUTED, GRID = "#257de0", "#f47230", "#0b0b0b", "#52514e", "#e1e0d9"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "text.color": INK, "axes.labelcolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED, "axes.edgecolor": GRID, "axes.spines.top": False, "axes.spines.right": False})
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.6), dpi=130, gridspec_kw=dict(width_ratios=[1, 1.1], wspace=0.22))

names = {"first_1d": "First harmonic,\n1 d pieces (parent's)", "template_3cyc": "Template,\n3 cycles", "first_1.5d": "First harmonic,\n1.5 d pieces", "first_4cyc": "First harmonic,\n4 cycles", "template_4cyc": "Template,\n4 cycles"}
for i, n in enumerate(names):
    for tag, c, m, d in (("kept", ORANGE, "o", -0.13), ("removed", BLUE, "s", 0.13)):
        v, e, _ = sine(windows(n, tag), None, False, WIDTH[n])
        a.errorbar(v, i + d, xerr=e, fmt=m, ms=8, color=c, mec="white", mew=1, lw=2, label=f"Extra signal {tag}" if i == 0 else None)
a.set_yticks(range(len(names)), names.values())
a.invert_yaxis()
a.set_xlim(26, 52)
a.grid(axis="x", color=GRID, lw=0.8)
a.set_axisbelow(True)
a.set_xlabel("Pulse delay at 20.235 d, semi-amplitude (s)")
a.legend(frameon=False, loc="lower right", bbox_to_anchor=(1.0, 0.0), fontsize=9)
a.set_title("The methods agree once the extra signal is removed", loc="left", fontsize=11, color=INK)

dr4, new = velocities()
t, v = dr4
i = np.argmin(v)
k = np.arange(len(v)) != i
A = np.column_stack([np.ones(len(t))] + [q for h in (1, 2) for q in trig(2 * np.pi * h * t / P1)] + trig(2 * np.pi * t / PORB))
c = np.linalg.lstsq(A[k], v[k], rcond=None)[0]
puls = A[:, :5] @ c[:5]
ph0 = np.arctan2(c[-1], c[-2]) / 2 / np.pi
ph = (t / PORB - ph0) % 1
g = np.linspace(0, 2, 300)
b.plot(g, np.hypot(*c[-2:]) * np.cos(2 * np.pi * g), color=MUTED, lw=2)
for s in (0, 1):
    b.plot(ph[k] + s, (v - puls)[k], "o", ms=8, color=BLUE, mec="white", mew=1, label="Gaia DR4 velocities, pulsation removed" if s == 0 else None)
    b.plot(ph[i] + s, (v - puls)[i], "o", ms=9, color=ORANGE, mec="white", mew=1, label="One visit, day -375.34" if s == 0 else None)
    w = new[1, np.argmin(abs(new[0] - t[i]))] - puls[i]
    b.plot(ph[i] + s, w, "o", ms=9, mfc="none", mec=ORANGE, mew=2, label="Same visit, Wolk's remeasured spectrum" if s == 0 else None)
b.set_xlabel("Orbital phase (P = 20.235 d)")
b.set_ylabel("Velocity (km/s)")
b.set_ylim(-250, 215)
b.grid(axis="y", color=GRID, lw=0.8)
b.set_axisbelow(True)
b.legend(frameon=False, loc="upper right", fontsize=9)
b.set_title("One visit causes most of the velocity scatter", loc="left", fontsize=11, color=INK)
fig.savefig(sys.argv[1], bbox_inches="tight", facecolor="white")
