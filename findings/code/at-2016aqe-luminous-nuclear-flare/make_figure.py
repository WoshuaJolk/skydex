"""Draws the figure from the tables in this folder. Needs numpy, matplotlib, pillow. Usage: python make_figure.py [output.webp]"""
import csv, json, os, sys
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
INK, SOFT, GRID, BLUE, ORANGE, AQUA = '#191919', '#666666', '#e4e4e4', '#257de0', '#f47230', '#00b894'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11, 'axes.edgecolor': '#b5b5b5', 'axes.labelcolor': INK, 'xtick.color': SOFT, 'ytick.color': SOFT, 'text.color': INK})
year = lambda mjd: 2000 + (np.asarray(mjd, float) - 51544.5) / 365.25
R = list(csv.DictReader(open('gaia_epochs.csv'))); t = np.array([float(r['g_obs_time']) for r in R]) + 55197; f = np.array([float(r['g_flux']) for r in R]); N = json.load(open('numbers.json'))
v = np.concatenate([[0], np.cumsum(np.diff(t) > 3)]); T = np.array([t[v == k].mean() for k in np.unique(v)]); F = np.array([np.median(f[v == k]) for k in np.unique(v)])
fig, ax = plt.subplots(2, 1, figsize=(8.6, 8.2), gridspec_kw=dict(height_ratios=[1.25, 1], hspace=.33), facecolor='white')
for a in ax: a.grid(color=GRID, lw=.8); a.set_axisbelow(True); [a.spines[s].set_visible(False) for s in ('top', 'right')]
a = ax[0]; m = 25.6273 - 2.5*np.log10(f); a.axhline(N['quiet_G_mag'], color='#b5b5b5', lw=1.2, ls=(0, (4, 3))); a.text(2016.1, N['quiet_G_mag'] + .09, "core of the galaxy alone, median", color=SOFT, ha='left', va='top', fontsize=9.8)
a.plot(year(T[T > 57360]), 25.6273 - 2.5*np.log10(F[T > 57360]), color=BLUE, lw=1, alpha=.45); a.scatter(year(t), m, s=34, color=BLUE, edgecolor='white', lw=.7, zorder=3, label='Gaia G, every pass')
a.scatter(year(57433.39), 18.0, s=105, marker='D', facecolor='none', edgecolor=ORANGE, lw=1.9, zorder=2, label='La Silla-QUEST, 15 Feb')
a.scatter(year(57460.25), 17.57, s=95, marker='s', color=AQUA, edgecolor='white', lw=1, zorder=4, label='VST, near ultraviolet u (AB), 13 Mar')
a.set_ylim(22.3, 17.2); a.set_xlim(2014.85, 2017.65); a.set_ylabel('Magnitude'); a.set_title('The flare', loc='left', fontsize=12.5, fontweight='bold')
a.text(2016.28, 18.98, 'no Gaia pass\nfor 91 days', fontsize=9.8, color=SOFT, ha='center', va='center'); a.legend(loc='upper left', frameon=False, fontsize=9.8, handletextpad=.4, borderaxespad=.1)
b = ax[1]; H = list(csv.DictReader(open('history.csv')))
b.axvspan(2014.95, 2017.5, color='#f3f3f3', zorder=0, lw=0)
q = N['quiet_G_flux']; uJy = lambda x: x * 3631e6 * 10**(-.4*25.7189); b.plot(year(T), uJy(F - q), '-', color=BLUE, lw=1, alpha=.45); b.scatter(year(T), uJy(F - q), s=34, color=BLUE, edgecolor='white', lw=.7, zorder=3, label='Gaia G')
for s, c, l in (('Pan-STARRS', ORANGE, 'Pan-STARRS r'), ('ZTF', AQUA, 'ZTF r')):
    h = [x for x in H if x['survey'] == s and x['band'] == 'r']; x, y, e = (np.array([float(k[z]) for k in h]) for z in ('mjd', 'flux_uJy', 'err_uJy')); y = y - np.median(y)
    b.errorbar(year(x), y, e, fmt='o', ms=5.6, color=c, mec='white', mew=.6, elinewidth=1, zorder=3, label=l)
b.set_xlim(2009.3, 2026); b.set_ylim(-25, 215); b.set_ylabel('Change in light (microjansky)'); b.set_xlabel('Year'); b.set_title('Quiet before and after (grey: the span of the upper panel)', loc='left', fontsize=12.5, fontweight='bold'); b.legend(loc='upper right', frameon=False, fontsize=9.8, handletextpad=.4)
for x in ax: x.xaxis.set_major_formatter(matplotlib.ticker.FormatStrFormatter('%g'))
ax[0].set_xticks([2015, 2015.5, 2016, 2016.5, 2017, 2017.5])
o = sys.argv[1] if len(sys.argv) > 1 else 'figure.webp'; fig.savefig(o + '.png', dpi=125, bbox_inches='tight'); Image.open(o + '.png').convert('RGB').save(o, quality=88); os.remove(o + '.png'); print(o, os.path.getsize(o))
