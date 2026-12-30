"""Draws the figure from the tables in this folder. Run: uv run --with numpy,pandas,matplotlib,pillow python make_figure.py"""
import os, numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from compare import expected, nearest, show
BLUE, ORANGE, GREY, INK, SOFT = '#257de0', '#f47230', '#8a8a8a', '#191919', '#666666'
plt.rcParams.update({'font.size': 12, 'axes.edgecolor': '#bbbbbb', 'axes.labelcolor': INK, 'xtick.color': SOFT, 'ytick.color': SOFT,
                     'axes.spines.top': False, 'axes.spines.right': False, 'text.color': INK, 'font.family': 'DejaVu Sans'})
O = pd.concat([pd.read_csv('ordinary_stars_1.csv'), pd.read_csv('ordinary_stars_2.csv')], ignore_index=True); T = pd.read_csv('two_beat_stars.csv'); T = T[T.used == 1].copy()
C, T['less'], Z = nearest(T, O), T.lead_deg - expected(T, O), pd.read_csv('ztf.csv')
fig, (a, b) = plt.subplots(1, 2, figsize=(12, 5.4), gridspec_kw=dict(wspace=.24, left=.07, right=.985, top=.92, bottom=.135))

t, c, bins = T[T.lead_err < 2.5], C[C.lead_err < 2.5], np.arange(-8, 13, 1.)
for x, col, ls, n in ((c.lead_deg, GREY, '--', 'one beat (matched)'), (t.lead_deg, BLUE, '-', 'two close beats')):
    h = np.histogram(x, bins)[0] / len(x) * 100; a.stairs(h, bins, color=col, lw=2.4, ls=ls, label=f'{n}, {len(x)} stars')
a.axvline(0, ymax=.8, color='#bbbbbb', lw=1, zorder=0); a.set_xlim(-7, 11); a.set_ylim(0, 34); a.legend(frameon=False, loc='upper left', fontsize=11)
a.set_xlabel('Lead of blue over red light, main beat (degrees; 360 = one cycle)'); a.set_ylabel('Share of stars (%)'); a.set_title('Gaia DR4, best-measured stars', loc='left', fontsize=12.5)

b.axhline(0, color=GREY, lw=1.6, ls='--', zorder=1); b.text(1.0, .06, 'similar stars with one beat', color=SOFT, ha='right', va='bottom', fontsize=11)
q = T.size2_mag / T.size_mag; k = (T.lead_err < 6)
for lo, hi in ((0, .1), (.1, .2), (.2, .3), (.3, .45), (.45, .6), (.6, 1.05)):
    j = (q >= lo) & (q < hi); m, s, n = show(T.less[j], T.lead_err[j]); b.errorbar(q[j].median(), m, s, fmt='o', ms=9, color=BLUE, mec='white', mew=1, capsize=0, lw=2, zorder=3, label='Gaia, BP and RP' if lo == 0 else None)
z = Z[(Z.list == 'new') & (Z.lead_err < 8)]; o = z[z.kind == 'ordinary']; m0, s0, _ = show(o.lead_deg, o.lead_err, 1.5); z = z[z.kind == 'second beat']
for lo, hi in ((.2, .3), (.3, .45), (.45, 1.05)):
    j = (z.size_ratio >= lo) & (z.size_ratio < hi); m, s, n = show(z.lead_deg[j], z.lead_err[j], 1.5); b.errorbar(z.size_ratio[j].median() + .022, m - m0, np.hypot(s, s0), fmt='s', ms=9, color=ORANGE, mec='white', mew=1, capsize=0, lw=2, zorder=3, label='ZTF, g and r (new test)' if lo == .2 else None)
b.set_xlim(0, 1.02); b.set_ylim(-3.1, .45); b.legend(frameon=False, loc='lower left', fontsize=11); b.grid(axis='y', color='#eeeeee', lw=.8)
b.set_xlabel('Size of the second beat relative to the main beat'); b.set_ylabel('Lead minus that of one-beat stars (degrees)'); b.set_title('The stronger the second beat, the smaller the lead', loc='left', fontsize=12.5)
fig.savefig('figure.png', dpi=130)
from PIL import Image
Image.open('figure.png').convert('RGB').save('figure.webp', 'WEBP', quality=88, method=6); os.remove('figure.png'); print('figure.webp', os.path.getsize('figure.webp') // 1000, 'KB')
