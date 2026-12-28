"""Draws the figure from the tables beside this file (numpy, matplotlib, pillow)."""
import csv, os, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: list(csv.DictReader(open(os.path.join(H, f)))); num = lambda R, k: np.array([float(r[k]) if r[k] else np.nan for r in R])
BLUE, ORANGE, INK, SOFT, GRID = '#257de0', '#f47230', '#191919', '#666666', '#e4e4e4'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 12, 'axes.edgecolor': '#b5b5b5', 'axes.labelcolor': SOFT, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.spines.top': False, 'axes.spines.right': False})
fig = plt.figure(figsize=(14, 9.2), facecolor='white'); gs = fig.add_gridspec(2, 3, hspace=.42, wspace=.2, left=.065, right=.985, top=.872, bottom=.08); E = rd('gaia_epochs.csv')
for i, s in enumerate([r for r in rd('stars.csv') if r['period_h']]):
    n, P, T0 = s['star'], float(s['period_h']) / 24, float(s['mid_eclipse_bjd_tdb']) - 2457000; fold = lambda t: ((t - T0) / P + .5) % 1 - .5
    a = fig.add_subplot(gs[i // 3, i % 3]); R = [e for e in E if e['star'] == n]; x = fold(num(R, 'btjd_tdb')); y = 10 ** (-.4 * num(R, 'G')); y /= np.median(y[np.abs(x) > .08])
    Q = rd(f'tess_{n}.csv'); u = fold(num(Q, 'btjd_tdb')); v = num(Q, 'flux'); sec = num(Q, 'sector'); b = ((u + .5) * 50).astype(int) % 50; xb = (np.arange(50) + .5) / 50 - .5
    m = np.array([np.average([np.median(v[(b == j) & (sec == q)]) for q in sorted(set(sec))]) for j in range(50)]); m -= np.median(m[np.abs(xb) > .1]); depth = 1 - np.median(y[np.abs(x) < .02])
    a.plot(xb, 1 + m * depth / -m.min(), color=ORANGE, lw=2.2, drawstyle='steps-mid', label='TESS, 2020 to 2026 (median light, depth scaled to Gaia)', zorder=2); a.plot(x, y, 'o', ms=5.5, color=BLUE, mec='white', mew=.6, label='Gaia, single visits, 2014 to 2020', zorder=3)
    a.set_xlim(-.5, .5); a.set_ylim(0, 2.1 if n == 'J2144-5015' else 1.7); a.grid(axis='y', color=GRID, lw=.8); a.set_axisbelow(True); a.set_title(f'{n}, every {P*24:.2f} hours', loc='left', fontsize=13, color=INK); a.set_xlabel('Cycles from mid-eclipse')
    if i % 3 == 0: a.set_ylabel('Brightness (1 = median outside eclipse)')
    if i == 0: h, l = a.get_legend_handles_labels()
fig.legend(h[::-1], l[::-1], loc='upper left', bbox_to_anchor=(.055, .954), ncol=2, frameon=False, fontsize=12.5, labelcolor=INK)
fig.text(.065, .96, 'Six eclipsing stars that may be pulling gas from a companion', fontsize=16, color=INK, weight='bold')
o = sys.argv[1] if len(sys.argv) > 1 else 'figure'; fig.savefig(o + '.png', dpi=100); Image.open(o + '.png').convert('RGB').save(o + '.webp', quality=84, method=6); print(os.path.getsize(o + '.webp') // 1024, 'KB')
