"""Draws the figure from curve.csv and stamps.json (run measure.py first).   python make_figure.py figure.png"""
import sys, json
import numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
C = pd.read_csv('curve.csv'); S = json.load(open('stamps.json')); BLUE, ORANGE, AQUA, INK, SOFT, GRID = '#257de0', '#f47230', '#00a888', '#191919', '#666666', '#e4e4e4'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11, 'text.color': INK, 'axes.edgecolor': GRID, 'xtick.color': SOFT, 'ytick.color': SOFT})
fig = plt.figure(figsize=(10, 9.4)); fig.text(.02, .972, 'A red dwarf that went dark in 2011 and was back by October 2016', fontsize=15, weight='bold'); fig.text(.02, .951, 'The pictures are 24 arcseconds wide, north up, east left. The red marks point at the star.', fontsize=10, color=SOFT)
for k, s in enumerate(S):
    a = fig.add_axes([.02 + k * .244, .655, .228, .228 * 10 / 9.4]); p = np.array([[int(v) for v in r.split()] for r in s['pixels']]) / 10; a.imshow(p, cmap='gray_r', origin='lower', vmin=-2, vmax=14 if 'CFHT' in s['label'] else 11, extent=[0, 24, 0, 24]); a.set_xticks([]); a.set_yticks([])
    a.plot([14.2, 16.7], [12, 12], color='#d02020', lw=1.8); a.plot([12, 12], [14.2, 16.7], color='#d02020', lw=1.8); a.set_title(s['date'] + '\n' + s['label'], fontsize=10, color=INK, linespacing=1.3)


def night(q):                                                       # mean of all images of one night (one source, all filters)
    w = 1 / q.error ** 2; return pd.Series(dict(year=q.year.mean(), share=(w * q.share).sum() / w.sum(), error=w.sum() ** -.5))


V = C[C.source.isin(['Pan-STARRS', 'CFHT', 'INT', 'PTF', 'ZTF']) & ~C.band.isin(['g', 'G', 'Halpha'])].groupby(['source', 'date']).apply(night, include_groups=False).reset_index(); Z = V[V.source == 'ZTF']; V = V[(V.source != 'ZTF') & (V.error < .08)]
Z = Z.assign(q=(Z.year * 2).round() / 2); Z = pd.DataFrame([dict(year=q.year.mean(), share=np.average(q.share, weights=1 / q.error ** 2), error=(1 / q.error ** 2).sum() ** -.5) for _, q in Z.groupby('q')])
G = C[C.source == 'Gaia'].groupby('date').apply(night, include_groups=False).reset_index(); G = G[G.error < .06]; W = C[(C.source == 'WISE') & (C.band == '3.4 micron') & C.share.notna()]
def draw(a, big):
    a.axhline(100, color='#b5b5b5', lw=1, zorder=1); a.axhline(0, color='#b5b5b5', lw=1, zorder=1)
    for q, c, m, l, s in ((V, BLUE, 'o', 'Pan-STARRS, CFHT, Isaac Newton and Palomar telescopes, red and near infrared', 7), (Z, BLUE, 'o', None, 7), (G, AQUA, '^', 'Gaia, visible light', 7), (W, ORANGE, 's', 'WISE, infrared at 3.4 micron', 7)):
        a.errorbar(q.year, 100 * q.share, yerr=100 * q.error, fmt=m, ms=s if big else 5.5, color=c, mec='white', mew=.8, elinewidth=1.2, label=l, zorder=4)
    a.set_ylim(-9, 118); a.set_yticks([0, 50, 100]); a.grid(axis='y', color=GRID, lw=1); a.set_axisbelow(True); a.tick_params(length=0); [a.spines[q].set_visible(False) for q in ('top', 'right', 'left')]


a = fig.add_axes([.06, .335, .925, .24]); draw(a, False); a.set_xlim(2003, 2027.2); a.set_xticks(range(2004, 2028, 2)); a.set_title('Light left, percent of the normal level', loc='left', fontsize=11, color=SOFT, pad=26); a.legend(loc='lower left', bbox_to_anchor=(-.012, 1.0), ncol=3, frameon=False, fontsize=9.3, handletextpad=.2, columnspacing=1.)
b = fig.add_axes([.06, .045, .925, .235]); draw(b, True); b.set_xlim(2010.5, 2017.3); b.set_xticks(range(2011, 2018)); b.set_title('The same, 2010 to 2017', loc='left', fontsize=11, color=SOFT)
b.plot([2014.125], [12.8], marker='v', ms=9, mfc='white', mec=ORANGE, mew=1.6, zorder=4); b.annotate('February 2014: not recorded by WISE, below about 13%', (2014.125, 16), (2012.35, 40), fontsize=9.5, color=SOFT, arrowprops=dict(arrowstyle='-', color='#999999', lw=.8, shrinkB=3))
b.text(2012.6, 13, 'dark on every night observed', ha='center', fontsize=9.5, color=SOFT)
fig.savefig(sys.argv[1], dpi=125, facecolor='white')
