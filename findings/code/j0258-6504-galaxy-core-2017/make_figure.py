"""make_figure.py: draws figure.webp from series.csv (needs numpy, matplotlib, pillow)"""
import csv, io, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
BLUE, ORANGE, AQUA, INK, INK2, GRID = '#257de0', '#f47230', '#00b894', '#191919', '#666666', '#e7e7e7'
plt.rcParams.update({'font.size': 10.5, 'font.family': 'DejaVu Sans', 'axes.edgecolor': '#c2c2c2', 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.grid': True, 'grid.color': GRID, 'grid.linewidth': .7, 'axes.axisbelow': True})
R = {}
for r in csv.DictReader(open('series.csv')): R.setdefault(r['series'], []).append((float(r['x']), float(r['y']), float(r['error'] or 'nan'), r['span']))
xy = lambda k: np.array([v[:3] for v in R[k]]).T; dot = dict(ms=7, mec='white', mew=1)
fig, ax = plt.subplots(4, 1, figsize=(8.6, 12.2), facecolor='white', gridspec_kw=dict(height_ratios=[1.05, 1, 1.05, 1.15], hspace=.5, left=.105, right=.965, top=.965, bottom=.05))
title = lambda a, s: a.set_title(s, loc='left', color=INK, fontsize=11.5, pad=9)
x, y, _ = xy('gaia_G'); a = ax[0]; a.plot(x, y, 'o', color=BLUE, **dot); a.invert_yaxis(); a.set_ylabel('Gaia G (magnitude)'); title(a, "The galaxy's core in Gaia, pass by pass"); a.annotate('17 Dec 2017', (x[y.argmin()], y.min()), xytext=(10, -2), textcoords='offset points', color=INK); a.annotate('Gaia DR4 ends here', (x.max(), y[x.argmax()]), xytext=(10, -4), textcoords='offset points', color=INK2)
b = ax[1]; b.axhline(0, color='#c2c2c2', lw=1)
for v in R['H_alpha_1e14']: lo, hi = map(float, v[3].split(' to ')); b.errorbar([v[0]], [v[1]], yerr=[v[2]], xerr=[[v[0]-lo], [hi-v[0]]], fmt='o', color=BLUE, elinewidth=1.4, **dot)
b.set_ylabel('10$^{-14}$ erg s$^{-1}$ cm$^{-2}$'); b.set_ylim(-.4, 9.3); title(b, 'Its red hydrogen line in Gaia\'s small spectra (bars across: dates averaged)')
c = ax[2]
for k, col, lab in (('W1', ORANGE, '3.4 µm (W1)'), ('W2', AQUA, '4.6 µm (W2)')): x, y, e = xy(k); c.errorbar(x, y, yerr=e, fmt='o-', color=col, lw=2, elinewidth=1.2, label=lab, **dot); c.text(x[-1]+.12, y[-1], k, color=INK, va='center')
c.invert_yaxis(); c.set_ylabel('magnitude'); c.legend(frameon=False, loc='upper left', labelcolor=INK); title(c, 'Its infrared light (NEOWISE, two seasons a year)')
for q in ax[:3]: q.set_xlim(2014.2, 2025.1); q.set_xticks(range(2015, 2026)); q.xaxis.set_major_formatter('{x:.0f}')
d = ax[3]
for k, col, lab in (('spectrum_before', ORANGE, 'before July 2017'), ('spectrum_peak', BLUE, 'October 2017 to May 2018'), ('spectrum_end', AQUA, 'July to December 2019')): x, y, _ = xy(k); d.plot(x, y, 'o-', color=col, lw=2, ms=4.5, mec='white', mew=.6, label=lab)
d.axvline(696.5, color=INK2, lw=1, ls=(0, (4, 3)), zorder=0); d.text(700, d.get_ylim()[1]*.965, 'H-alpha at redshift 0.061', color=INK, va='top'); d.set_ylim(0, None); d.set_xlim(645, 860); d.set_xlabel('wavelength (nanometres)'); d.set_ylabel('10$^{-16}$ erg s$^{-1}$ cm$^{-2}$ Å$^{-1}$'); d.legend(frameon=False, loc='upper right', labelcolor=INK); title(d, "Gaia's red spectra of the core, middle value of the passes")
m = io.BytesIO(); fig.savefig(m, dpi=118); Image.open(m).convert('RGB').save(sys.argv[1] if len(sys.argv) > 1 else 'figure.webp', quality=86, method=6)
