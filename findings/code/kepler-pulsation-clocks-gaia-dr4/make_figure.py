"""Draws the figure from the tables beside it. usage: python make_figure.py out.webp (needs numpy, scipy, matplotlib, pillow)"""
import io, sys, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
import check
INK, SOFT, GRID, BLUE, ORANGE, PALE = '#191919', '#666666', '#e6e6e6', '#257de0', '#f47230', '#b4b4b4'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11, 'axes.edgecolor': '#bbbbbb', 'axes.labelcolor': INK, 'xtick.color': SOFT, 'ytick.color': SOFT, 'text.color': INK, 'axes.linewidth': .8})
fig, (A, B) = plt.subplots(1, 2, figsize=(11.4, 5.5), dpi=125, gridspec_kw=dict(wspace=.22, left=.07, right=.985, top=.82, bottom=.12))

# left: size of the wobble in Gaia against the clock, light partners only, raw parallaxes
T = check.table_sample(); k = (T['m2'] < .6) & (T['err'] < .15) & (T['P'] < 1500); p, q, e = T['p'][k], T['ratio'][k], (T['err']*T['ratio'])[k]; g = np.linspace(.27, 4.6, 400)
A.fill_between(g, 1+.055/g, 1+.071/g, color=BLUE, alpha=.22, lw=0, zorder=1); A.axhline(1, color=SOFT, lw=1.5, dashes=(6, 4), zorder=1)
A.errorbar(p, q, e, fmt='none', ecolor='#a9c8ee', elinewidth=1, zorder=2); A.plot(p, q, 'o', ms=7, mfc=BLUE, mec='white', mew=1.1, zorder=3)
A.set_xscale('log'); A.set_xlim(.27, 4.6); A.set_ylim(.75, 1.85); A.minorticks_off(); A.set_xticks((.3, .5, 1, 2, 4)); A.set_xticklabels(('0.3', '0.5', '1', '2', '4')); A.set_xlabel('raw Gaia DR4 parallax (milliarcseconds)'); A.set_ylabel('orbit size, Gaia / Kepler clock')
A.text(4.5, .985, 'no offset', ha='right', va='top', color=SOFT, fontsize=10); A.text(.98, .965, 'band: 0.055 to 0.071 mas\nadded to every parallax', transform=A.transAxes, ha='right', va='top', color=INK, fontsize=10)
out = [(a, b) for a, b in zip(p, q) if not (.27 < a < 4.6 and .75 < b < 1.85)]; print(k.sum(), 'stars left; outside the frame:', out)

# right: speed against how stretched the orbit is
v, d, m, low, high, light, heavy, planned, known = check.groups(); ecc, P, n = check.col(check.stars, 'clock_ecc', 'clock_period_d', 'pulsators'); rest = np.isfinite(v) & (n == 1) & (P > 150) & (P < 1500) & ~low & ~high & ~heavy
B.plot(ecc[rest], v[rest], 'o', ms=5, mfc=PALE, mec='white', mew=.9, zorder=2)
for s, c, l, x, full in ((low, BLUE, 'round, light partner', (0, .25), 1), (heavy, BLUE, 'round, heavier partner', None, 0), (light, ORANGE, 'stretched, light partner', (.3, 1), 1), (high & ~light, ORANGE, 'stretched, heavier partner', None, 0)):
    B.plot(ecc[s], v[s], 'o', ms=7 if full else 5.5, mfc=c if full else 'white', mec='white' if full else c, mew=1.1 if full else 1.4, zorder=3 if full else 2.5, label=f'{l} ({s.sum()})'); h = np.median(v[s]); print(l, s.sum(), h, v[s].min(), v[s].max())
    if full: B.plot(x, (h, h), color=INK, lw=2, zorder=4)
B.annotate(f'median {np.median(v[light]):.0f} km/s', (.93, np.median(v[light])), (.985, 72), fontsize=10, ha='right', va='center', arrowprops=dict(arrowstyle='-', color=SOFT, lw=.9, shrinkA=2, shrinkB=0), zorder=5); B.annotate(f'median {np.median(v[low]):.0f} km/s', (.25, np.median(v[low])), (.36, 190), fontsize=10, va='center', arrowprops=dict(arrowstyle='-', color=SOFT, lw=.9, shrinkA=2, shrinkB=0), zorder=5)
B.set_yscale('log'); B.set_ylim(.4, 700); B.set_xlim(-.02, 1); B.set_yticks((1, 3, 10, 30, 100, 300)); B.set_yticklabels(('1', '3', '10', '30', '100', '300')); B.minorticks_off(); B.set_xlabel('eccentricity of the orbit (0 = circle)'); B.set_ylabel('speed across the sky (km/s)', labelpad=2)
for ax, t in ((A, 'Raw parallaxes make Gaia\'s orbits too large'), (B, 'Light partners: faster in round orbits')):
    ax.set_title(t, loc='left', fontsize=12.5, fontweight='bold', pad=46); ax.grid(color=GRID, lw=.8, zorder=0); ax.set_axisbelow(True); [ax.spines[s].set_visible(False) for s in ('top', 'right')]
B.legend(loc='lower left', bbox_to_anchor=(-.02, 1), ncol=2, frameon=False, fontsize=10, handletextpad=.1, columnspacing=1); A.text(0, 1.035, f'{k.sum()} stars with a partner below 0.6 Suns\nbars leave out an extra scatter of 4 to 5%', transform=A.transAxes, color=SOFT, fontsize=10)
b = io.BytesIO(); fig.savefig(b, facecolor='white'); Image.open(b).convert('RGB').save(sys.argv[1] if len(sys.argv) > 1 else 'figure.webp', quality=88, method=6)
