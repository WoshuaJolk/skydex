"""Draws the figure from the tables in this folder. usage: python make_figure.py OUT.webp   (needs numpy, matplotlib, pillow)"""
import csv, io, os, sys
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, GRID, LINE = '#191919', '#666666', '#e7e7e7', '#c9c9c9'
BLUE, ORANGE, AQUA, GREY = '#257de0', '#f47230', '#00b894', '#9c9c9c'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9.5, 'text.color': INK, 'axes.edgecolor': LINE, 'axes.labelcolor': SOFT,
                     'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.spines.top': False, 'axes.spines.right': False})


def table(name):
    with open(os.path.join(HERE, name)) as h: return list(csv.DictReader(l for l in h if not l.startswith('#')))


def col(rows, *names): return [np.array([float(r[n]) for r in rows]) for n in names]


fig = plt.figure(figsize=(10, 8.2), dpi=150)
G = fig.add_gridspec(2, 2, height_ratios=[1.05, 1], hspace=.42, wspace=.2, left=.075, right=.985, top=.875, bottom=.07)

# 1: the strength at each place
a = fig.add_subplot(G[0, :]); S = table('single_lines.csv')
for place, colour, name in (('line', BLUE, 'at the lines of nitrogen'), ('between', GREY, 'midway between them (control)')):
    x, y, e = col([r for r in S if r['place'] == place], 'shift_cm-1', 'percent', 'error')
    a.vlines(x, 0, y, color=colour, lw=2, alpha=.45, zorder=2)
    a.errorbar(x, y, e, fmt='o', ms=7, color=colour, lw=1.3, mec='white', mew=1.1, label=name, zorder=3)
a.axhline(0, color=LINE, lw=1); a.vlines(0, -.034, .06, color=LINE, lw=1); a.set_xlim(-101, 101); a.set_ylim(-.034, .082)
a.set_xlabel('shift of the copy from the original colour (cm$^{-1}$)'); a.set_ylabel('strength (percent of the light)')
a.text(-99, .073, 'molecule sped up, light redder', color=SOFT, va='center'); a.text(99, .073, 'molecule slowed down, light bluer', color=SOFT, va='center', ha='right')
a.legend(frameon=False, loc='upper center', labelcolor=SOFT, bbox_to_anchor=(.5, 1.0)); a.set_title('Copies of the solar spectrum in Titan\'s light, all 44 strengths fitted together (ESPRESSO)', loc='left', fontsize=10)

# 2: the spacing
a = fig.add_subplot(G[1, 0]); S = table('spacing_scan.csv')
x, t, u, j = col(S, 'spacing_cm-1', 'titan_espresso', 'titan_uves_2005', 'juno')
a.vlines(7.958, -14, 285, color=LINE, lw=1, zorder=0)
for y, colour, name in ((j, GREY, 'Juno, no air (ESPRESSO)'), (u, ORANGE, 'Titan, UVES 2005'), (t, BLUE, 'Titan, ESPRESSO 2021 + 2024')): a.plot(x, y, color=colour, lw=2, label=name)
h, l = a.get_legend_handles_labels(); a.legend(h[::-1], l[::-1], frameon=False, loc='upper left', labelcolor=SOFT, fontsize=8.8, bbox_to_anchor=(-.01, 1.0))
a.text(8.2, 215, 'nitrogen in the\nlaboratory: 7.96', color=SOFT, va='top', fontsize=8.8)
a.set_xlim(x[0], x[-1]); a.set_ylim(-14, 365); a.set_xlabel('assumed spacing of the lines (cm$^{-1}$)'); a.set_ylabel('improvement of the fit (chi-square)'); a.set_title('Which spacing fits?', loc='left', fontsize=10)

# 3: against wavelength
a = fig.add_subplot(G[1, 1]); W = table('by_wavelength.csv')
for inst, colour, mark, name in (('ESPRESSO', BLUE, 'o', 'ESPRESSO'), ('UVES January 2005', ORANGE, 's', 'UVES 2005')):
    lo, hi, y, e = col([r for r in W if r['instrument'] == inst], 'from_nm', 'to_nm', 'percent', 'error')
    a.errorbar((lo+hi)/2, y, e, fmt=mark, ms=7, color=colour, lw=1.6, mec='white', mew=1.1, label=name, zorder=3)
lo, hi, p, ep, q, eq = col(table('by_wavelength_fit_c.csv'), 'from_nm', 'to_nm', 'percent_2024', 'error_2024', 'percent_2021', 'error_2021')
w, v = ep**-2, eq**-2
a.errorbar((lo+hi)/2, (w*p+v*q)/(w+v), (w+v)**-.5, fmt='D', ms=6, color=AQUA, lw=1.6, mec='white', mew=1.1, label='ESPRESSO, blind check', zorder=2)
a.axhline(0, color=LINE, lw=1); a.set_xlim(396, 574); a.set_ylim(-.05, 1.3); a.set_xlabel('wavelength (nm)'); a.set_ylabel('light in all copies (percent)')
a.legend(frameon=False, loc='upper left', labelcolor=SOFT, fontsize=8.8, bbox_to_anchor=(-.01, 1.0)); a.set_title('Strength by wavelength', loc='left', fontsize=10)

for a in fig.axes: a.grid(axis='y', color=GRID, lw=.7); a.set_axisbelow(True); a.tick_params(length=0)
fig.text(.075, .955, "Nitrogen's lines in the sunlight that Titan reflects", fontsize=14, weight='bold')
fig.text(.075, .925, 'A nitrogen molecule that changes its spin moves the light by one of a set of fixed steps. Error bars are formal errors.', color=SOFT)
b = io.BytesIO(); fig.savefig(b, format='png', facecolor='white'); Image.open(b).convert('RGB').save(sys.argv[1], quality=88, method=6)
