"""Draws the figure from the tables beside this script. python make_figure.py OUT.webp"""
import os, sys
import numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
from lines import *
here = os.path.dirname(os.path.abspath(__file__)); q, H = (pd.read_csv(os.path.join(here, n)) for n in ('dropped.csv', 'kept_by_frequency.csv'))
SEVEN = [1323.6, 1328.65, 1346.55, 1375.0, 1398.0, 1402.1, 1415.2]; BLUE, ORANGE, GREY, INK, SOFT = '#257de0', '#f47230', '#9a9a9a', '#191919', '#666666'
plt.rcParams.update({'font.size': 14, 'font.family': 'DejaVu Sans', 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': SOFT, 'xtick.color': SOFT, 'ytick.color': SOFT, 'text.color': INK, 'axes.labelcolor': INK})
k = np.arange(edge(1305.8), edge(1419.2)+1); x = LO+STEP*k; o = hist(q[q.monaci == 0].freq_mhz); n, ex = window(o, k, -.2, .2), expected(o, H.chance_all.values, k)
fig, (a, b) = plt.subplots(2, 1, figsize=(11.5, 9), height_ratios=[1.25, 1]); fig.subplots_adjust(left=.075, right=.97, top=.93, bottom=.075, hspace=.42)
a.fill_between(x, n, color=BLUE, alpha=.18, lw=0); a.plot(x, n, color=BLUE, lw=1.4, label='dropped entries, candidates left out (1,491)'); a.plot(x, ex, color=GREY, lw=2, label='expected')
for c in SEVEN:
    y = n[np.abs(x-c) < .15].max(); a.text(c+(-.6 if c == 1323.6 else .6 if c == 1328.65 else 0), y+1, '%g' % c, ha='right' if c == 1323.6 else 'center', va='bottom', fontsize=13, fontweight='bold')
a.set_xlim(1305, 1420); a.set_ylim(0, 48); a.set_ylabel('Entries within 0.2 MHz'); a.set_xlabel('Catalogue frequency (MHz)'); a.legend(loc='upper left', frameon=False, fontsize=13, ncol=2, borderaxespad=0); a.set_title('DR1 entries that DR2 no longer lists', loc='left', fontsize=15, fontweight='bold')
c = hist(q[q.monaci == 1].freq_mhz); j = np.arange(edge(1404), edge(1419.2)+1); u = LO+STEP*j; m = window(c, j, -.2, .2)
b.axvspan(1415, 1415.4, color=BLUE, alpha=.18, lw=0); b.fill_between(u, m, color=ORANGE, alpha=.25, lw=0); b.plot(u, m, color=ORANGE, lw=1.8); b.axhline(60*.4/15, color=GREY, lw=2)
b.text(1415.2, 9.7, '1415.2: 7 candidates,\none of the seven frequencies', ha='left', va='top', fontsize=13); b.text(1411.6, 9.6, '1411.9: 9 candidates,\nno pile-up in the panel above', ha='right', va='top', fontsize=13); b.text(1419.4, 60*.4/15+.15, 'spread evenly', ha='right', va='bottom', fontsize=13, color=SOFT)
b.set_xlim(1404, 1419.5); b.set_ylim(0, 10); b.set_ylabel('Candidates within 0.2 MHz'); b.set_xlabel('Catalogue frequency (MHz), the range that holds all candidates'); b.set_title('The 60 missing dark-galaxy candidates', loc='left', fontsize=15, fontweight='bold')
fig.savefig(sys.argv[1]+'.png', dpi=110); Image.open(sys.argv[1]+'.png').convert('RGB').save(sys.argv[1], 'WEBP', quality=86, method=6); os.remove(sys.argv[1]+'.png')
