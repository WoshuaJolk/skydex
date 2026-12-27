"""Draws figure.webp from nights.csv and tess.csv. usage: uv run --with numpy,matplotlib,pillow python make_figure.py [output]"""
import csv, sys, collections
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
S = [('BLG-ECL-114214', 'came and went'), ('BLG-ECL-248114', 'came and went'), ('BLG-ECL-223737', 'came and went'), ('BLG-ECL-183782', 'stopped'), ('BLG-ECL-226535', 'stopped'),
     ('BLG-ECL-280867', 'stopped'), ('BLG-ECL-141689', 'began'), ('GD-ECL-007173', 'gone or nearly gone by 2019'), ('GD-ECL-046713', 'fading')]
C = {'1': '#257de0', '2': '#f47230'}; N = collections.defaultdict(list); T = collections.defaultdict(list)
for r in csv.DictReader(open('nights.csv')): N[r['star'][5:], r['dip']].append((float(r['year']), 100 * float(r['light_lost']), 100 * float(r['error'])))
for r in csv.DictReader(open('tess.csv')):
    if float(r['error']) < .036: T[r['star'][5:], r['dip']].append((float(r['year']), 100 * float(r['depth']), 100 * float(r['error'])))
plt.rcParams.update({'font.size': 11, 'font.family': 'DejaVu Sans', 'axes.edgecolor': '#9c9c9c', 'text.color': '#191919', 'axes.labelcolor': '#666666', 'xtick.color': '#666666', 'ytick.color': '#666666'})
f, A = plt.subplots(3, 3, figsize=(13, 9.6), sharex=True)
for a, (s, w) in zip(A.ravel(), S):
    top = low = 0
    for d, m in (('1', 'o'), ('2', 's')):
        x, y, e = zip(*N[s, d]); a.errorbar(x, y, e, fmt=m, ms=5, color=C[d], mec='white', mew=.5, elinewidth=.9, zorder=3); top = max(top, max(y)); low = min(low, min(y))
        if T[s, d]: x, y, e = zip(*T[s, d]); top = max(top, max(y)); low = min(low, min(y)); a.errorbar(x, y, e, fmt='D', ms=7, color=C[d], mfc='white', mew=1.6, elinewidth=1, zorder=4)
    a.axhline(0, color='#9c9c9c', lw=.8, zorder=1); a.set_ylim(min(-.17 * top, 1.35 * low), 1.18 * top); a.set_xlim(1996, 2028); a.set_xticks([2000, 2010, 2020]); a.grid(axis='y', color='#ececec', lw=.8, zorder=0)
    a.set_title(f'{s}: {w}', loc='left', fontsize=11.5); [a.spines[k].set_visible(False) for k in ('top', 'right')]
f.supylabel('Light lost in mid-eclipse (%)', fontsize=12, color='#666666')
h = [plt.Line2D([], [], ls='', marker=m, color=c, mfc=c if m != 'D' else 'white', mew=1.4 if m == 'D' else 0, ms=7) for m, c in (('o', C['1']), ('s', C['2']), ('D', C['1']), ('D', C['2']))]
f.legend(h, ['Main eclipse, OGLE (one night each)', 'Other eclipse, OGLE', 'Main eclipse, TESS', 'Other eclipse, TESS'], ncol=4, loc='upper center', frameon=False, fontsize=11)
f.tight_layout(rect=(0.005, 0, 1, .955)); o = sys.argv[1] if len(sys.argv) > 1 else 'figure.webp'; f.savefig('tmp.png', dpi=110)
from PIL import Image; import os; Image.open('tmp.png').convert('RGB').save(o, quality=88, method=6); os.remove('tmp.png')
