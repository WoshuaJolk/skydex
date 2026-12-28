"""Draws figure.webp from offsets_by_declination.csv. usage: python make_figure.py OUT.webp"""
import sys, csv, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11, 'text.color': '#191919', 'axes.edgecolor': '#bbbbbb', 'xtick.color': '#666666', 'ytick.color': '#666666', 'axes.labelcolor': '#191919'})
D = list(csv.DictReader(open('offsets_by_declination.csv'))); H = list(csv.reader(open('offsets_by_declination.csv')))
x = np.array([(float(r['dec_from'])+float(r['dec_to']))/2 for r in D]); v = lambda i: np.array([float(r[i]) if r[i] else np.nan for r in H[1:]])
fig, ax = plt.subplots(2, 1, figsize=(10, 7.4), sharex=True, facecolor='white', height_ratios=[1.35, 1]); fig.subplots_adjust(left=.075, right=.985, top=.95, bottom=.075, hspace=.2)
a = ax[0]; a.axhline(-7.24, color='#666666', lw=1.4, ls=(0, (4, 3))); a.text(67.6, -7.9, 'one fixed shift (Wentao Li)', color='#666666', fontsize=10, va='top', ha='right')
a.errorbar(x, v(5), v(6), color='#257de0', marker='o', ms=7.5, lw=2, label='galaxies (DESI, SDSS)', mec='white', mew=1)
a.errorbar(x-.7, v(10), v(11), color='#257de0', marker='D', mfc='white', ms=6.5, lw=0, elinewidth=1.4, label='ALFALFA radio positions', mew=1.4)
a.set_title('North (+) or south (-) of the FASHI DR2 position', fontsize=11.5, loc='left', pad=6); a.legend(frameon=False, fontsize=10.5, loc='upper left'); a.set_ylim(-27, 21)
b = ax[1]; b.axhline(7.85, color='#666666', lw=1.4, ls=(0, (4, 3))); b.text(67.6, 8.4, 'one fixed shift (Wentao Li)', color='#666666', fontsize=10, va='bottom', ha='right')
b.errorbar(x, v(3), v(4), color='#f47230', marker='o', ms=7.5, lw=2, label='galaxies', mec='white', mew=1)
b.errorbar(x-.7, v(8), v(9), color='#f47230', marker='D', mfc='white', ms=6.5, lw=0, elinewidth=1.4, label='ALFALFA', mew=1.4)
b.set_title('East (+) or west (-)', fontsize=11.5, loc='left', pad=6); b.set_ylim(-4, 23); b.set_xlabel('Declination (degrees)')
for q in ax:
    q.axhline(0, color='#999999', lw=1); q.set_ylabel('Median offset (arcsec)'); q.set_xlim(-16, 68); q.grid(axis='y', color='#eeeeee'); q.set_axisbelow(True)
    for s in ('top', 'right'): q.spines[s].set_visible(False)
fig.savefig(sys.argv[1], dpi=110, pil_kwargs={'quality': 88, 'method': 6})
