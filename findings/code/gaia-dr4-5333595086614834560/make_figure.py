"""Draws the figure from the tables in this folder (run measure.py first): python make_figure.py OUT.webp"""
import sys, io
import numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
T = 5333595086614834560; LEVEL = 18.98   # blue magnitude of the level of 2014-15
S = pd.read_csv('harvard_signals.csv'); P = pd.read_csv('harvard_plates.csv'); M = S[P.plate].values.astype(float).T/10; B = S.blue.values; F = S.gaia_dr4.values != T; j = int(np.flatnonzero(~F)[0]); yr = P.year.values
near = F & (abs(B - 16) < .25); good = np.array([(m[near & np.isfinite(m)] > 3).mean() for m in M]) >= .85


def limit(m):  # faintest blue magnitude at which 80% of the field stars are still seen on the plate
    for x in np.arange(15.6, 18.1, .1):
        k = F & np.isfinite(m) & (abs(B - x) < .2)
        if (m[k] > 3).mean() < .8: return x - .1
    return 18.0


def blue(i): k = np.flatnonzero(F & (M[i] > 1.5)); k = k[np.argsort(abs(np.log(M[i, k]/M[i, j])))[:25]]; m = np.median(B[k]); return m, max(.1, 1.4826*np.median(abs(B[k] - m)))


ink, ink2, C1, C2, C3 = '#191919', '#666666', '#257de0', '#f47230', '#00a888'
plt.rcParams.update({'font.size': 10.5, 'axes.edgecolor': '#c2c2c2', 'text.color': ink, 'axes.labelcolor': ink2, 'xtick.color': ink2, 'ytick.color': ink2, 'font.family': 'DejaVu Sans'})
f, ax = plt.subplots(1, 2, figsize=(11, 4.7), sharey=True, gridspec_kw=dict(width_ratios=[1.75, 1], wspace=.04)); a, b = ax
w = P.plate.tolist().index('a06715'); c = blue(w)   # 1904: a weak trace at the limit of the plate
a.errorbar(yr[w], LEVEL - c[0], yerr=c[1], fmt='o', ms=6.5, color=C1, lw=1, mfc='white', mew=1.2, zorder=4); a.text(yr[w] + 1.6, LEVEL - c[0], 'weak trace, 1904', fontsize=9, color=ink2, va='center')
seen = [i for i in np.flatnonzero(yr < 1927) if M[i, j] > 4 and i != w]; v = np.array([blue(i) for i in seen]); a.errorbar(yr[seen], LEVEL - v[:, 0], yerr=v[:, 1], fmt='o', ms=6.5, color=C1, lw=1, mec='white', mew=.6, label='Harvard plates, star seen', zorder=4)
no = [i for i in np.flatnonzero(good & (yr > 1904.9)) if M[i, j] <= 3 and not 1924 < yr[i] < 1927]; a.scatter(yr[no], [LEVEL - limit(M[i]) for i in no], marker='v', s=30, facecolors='white', edgecolors=C1, linewidths=.9, label='Harvard plates, not seen: star was below this', zorder=3)
a.plot([1931.3, 1951.05], [LEVEL - 17.6]*2, color=C1, lw=2.4, solid_capstyle='butt', zorder=3)
for x in (1935, 1941, 1947): a.annotate('', (x, .62), (x, LEVEL - 17.6), arrowprops=dict(arrowstyle='-|>', color=C1, lw=1.4), zorder=3)
a.text(1941.2, .5, 'the 81 plates together:\nbelow this line', ha='center', va='top', fontsize=9.5, color=ink)
O = pd.read_csv('all_dates_one_scale.csv'); o = O[O.year < 2010]; a.errorbar(o.year, o.brighter_by, yerr=[np.maximum(o.brighter_by - o.at_least, 0), np.maximum(o.at_most - o.brighter_by, 0)], fmt='s', ms=6.5, color=C2, lw=1.2, mec='white', mew=.6, label='Schmidt plates 1978-98, CCDs 1998-2006', zorder=4)
G = pd.read_csv('gaia.csv'); G = G[G.which == 'star']; b.plot(G.year, 17.80 - G.G, 'o', ms=4.5, color=ink, mec='white', mew=.4, label='Gaia (G)', zorder=4); d = O[O.year > 2010]; b.plot(d.year, d.brighter_by, 'D', ms=6.5, color=C3, mec='white', mew=.6, label='DECam (I)', zorder=5)
for x in ax: x.grid(axis='y', color='#e7e7e7', lw=.8); x.set_axisbelow(True); x.axhline(0, color='#8a8a8a', lw=1, ls=(0, (4, 3)), zorder=1); [x.spines[s].set_visible(False) for s in ('top', 'right')]; x.tick_params(length=0)
a.set_ylim(-.75, 4.35); a.set_xlim(1893, 2009.5); b.set_xlim(2011.6, 2026.6); a.set_ylabel('magnitudes brighter than in 2014-15'); a.text(1894, .06, 'level of 2014-15', fontsize=9, color=ink2, va='bottom'); b.set_xticks(range(2012, 2027, 2)); b.spines['left'].set_visible(False)
a.legend(loc='upper left', fontsize=9.3, frameon=False, borderaxespad=.1, handletextpad=.5, labelspacing=.35); b.legend(loc='upper right', fontsize=9.3, frameon=False, borderaxespad=.1, handletextpad=.3)
q = io.BytesIO(); f.savefig(q, dpi=130, bbox_inches='tight', facecolor='white'); Image.open(q).convert('RGB').save(sys.argv[1], 'WEBP', quality=88, method=6)
print('drawn;', len(seen), 'plates with the star, one with a weak trace,', len(no), 'without')
