"""Draws the figure from counts_fine.csv and wrong_star_signals.csv. usage: python make_figure.py figure.png"""
import sys, numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.size': 14, 'font.family': 'DejaVu Sans', 'axes.edgecolor': '#c9c9c9', 'axes.labelcolor': '#666666', 'xtick.color': '#666666', 'ytick.color': '#666666', 'text.color': '#191919'})
BLUE, ORANGE, AQUA, GREY, INK = '#257de0', '#f47230', '#00b894', '#9c9c9c', '#191919'
q = pd.read_csv('counts_fine.csv'); w = pd.read_csv('wrong_star_signals.csv'); w = w[w.P_listed <= 2]
fig, (a, b) = plt.subplots(1, 2, figsize=(15, 6.6), dpi=110, gridspec_kw=dict(wspace=.17, left=.055, right=.985, top=.83, bottom=.125))
lo, hi = q.from_d*24, q.to_d*24; mid = np.sqrt(lo*hi); s = 100*q.neighbour/q.tested
for l, h, y in zip(lo, hi, s): a.fill_between([l*1.012, h/1.012], 0, y, color=BLUE, lw=0)
a.plot(mid, 100*q.vsx_neighbour/q.all_signals, 'o', ms=9, color=AQUA, mec='white', mew=1.5, zorder=5)
a.set_xscale('log'); a.set_xlim(.24, 48); a.set_ylim(0, 40); a.set_xticks([.5, 1, 2, 4, 7, 12, 24, 48]); a.set_xticklabels(['½', '1', '2', '4', '7', '12', '24', '48']); a.minorticks_off(); a.set_yticks([0, 10, 20, 30, 40]); a.set_yticklabels(['0', '10%', '20%', '30%', '40%'])
a.set_xlabel('Period in the catalogue (hours)'); a.grid(axis='y', color='#ececec'); a.set_axisbelow(True)
a.set_title('Share of listed rhythms that belong to a neighbour', loc='left', fontsize=16, fontweight='bold', pad=44)
a.fill_between([.265, .325], 37.2, 38.8, color=BLUE, lw=0); a.text(.36, 38, 'found in Gaia DR4 light curves (79% of the catalogue)', va='center', fontsize=13); a.plot([.294], [35.2], 'o', ms=9, color=AQUA, mec='white', mew=1.5); a.text(.36, 35.2, 'found from VSX periods alone (whole catalogue)', va='center', fontsize=13)
y = np.where(w.phase < -.25, w.phase + 1, w.phase)
for n, c in (('in step', BLUE), ('upside down', ORANGE), ('unclear', GREY)): m = (w.sense == n).values; b.plot(w.sep_arcsec[m], y[m], 'o', ms=5.5, color=c, alpha=.75, mec='white', mew=.4)
b.set_xlim(0, 128); b.set_ylim(-.25, .75); b.set_yticks([0, .25, .5]); b.set_yticklabels(['0', '¼', '½']); b.set_xticks([0, 21, 42, 63, 84, 105, 126]); b.grid(color='#ececec'); b.set_axisbelow(True)
b.set_xlabel('Distance to the neighbour (arcsec; one TESS pixel is 21)'); b.set_ylabel('Shift of the maximum (cycles)', labelpad=2)
b.set_title('The two stars keep time, or run upside down', loc='left', fontsize=16, fontweight='bold', pad=44)
b.text(126, -.11, f"In step: {(w.sense == 'in step').sum()}", ha='right', fontsize=14, color=INK); b.text(3, .41, f"Upside down: {(w.sense == 'upside down').sum()}", fontsize=14, color=INK); b.text(3, .285, f"Neither: {(w.sense == 'unclear').sum()} (grey)", fontsize=14, color=INK)
for x, t in ((a, 'TESS variability catalogue of Fetherolf et al. 2023, signals up to 2 days'), (b, 'Listed time of maximum (TESS) against that of the neighbour (Gaia)')): x.text(0, 1.045, t, transform=x.transAxes, fontsize=13, color='#666666'); [x.spines[k].set_visible(False) for k in ('top', 'right')]; x.tick_params(length=0)
fig.savefig(sys.argv[1] if len(sys.argv) > 1 else 'figure.png', facecolor='white')
