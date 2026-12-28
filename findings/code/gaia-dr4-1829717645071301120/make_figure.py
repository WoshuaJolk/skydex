"""Draws the figure from the tables in this folder (run check.py first: it writes rhythm.csv, shift_by_brightness.csv and two_source_fits.csv).
uv run --with numpy,pandas,matplotlib,pillow python make_figure.py"""
import io, numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
INK, SOFT, GRID, BLUE, ORANGE, AQUA = '#191919', '#666666', '#e6e6e6', '#257de0', '#f47230', '#00917a'
plt.rcParams.update({'font.size': 11, 'axes.edgecolor': SOFT, 'axes.labelcolor': INK, 'xtick.color': SOFT, 'ytick.color': SOFT, 'text.color': INK, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.titlesize': 11.5, 'axes.titlelocation': 'left'})
year = lambda m: 2000 + (np.asarray(m) - 51544.5) / 365.25; mag = lambda f: 23.9 - 2.5 * np.log10(f)
N = pd.read_csv('ztf_nights.csv'); N = N[N.source == 'star']; V = pd.read_csv('gaia_visits.csv'); V = V[V.source == 'star']; W = pd.read_csv('wise.csv'); W = W[W.year > 2013]
f = plt.figure(figsize=(11, 11.4)); G = f.add_gridspec(3, 2, height_ratios=[1.15, .75, 1.35], hspace=.36, wspace=.24)
a = f.add_subplot(G[0, :])
for b, c in (('r', ORANGE), ('g', BLUE)): q = N[N.band == b]; a.plot(year(q.mjd), mag(q.flux_uJy), '.', ms=5, c=c, mew=0, label=f'ZTF {b} (' + dict(r='red', g='green')[b] + ' light)')
a.plot(year(V.mjd), V.G, 'D', ms=4.5, c=INK, mew=0, label='Gaia G'); a.axhline(20.26, c=SOFT, lw=1.2, ls='--'); a.text(2014.05, 20.72, 'floor: g = r = 20.3', color=INK); a.set_ylim(21.1, 16.6); a.set_xlim(2014, 2026); a.set_ylabel('magnitude'); a.legend(ncol=3, frameon=False, loc='upper right', markerscale=1.6, bbox_to_anchor=(1, 1.03)); a.grid(axis='y', color=GRID, lw=.7); a.set_axisbelow(True); a.set_title('The star fades again and again, but never below the same floor')
b = f.add_subplot(G[1, :], sharex=a); b.errorbar(W.year, W.W2, W.e2, fmt='o-', ms=6, lw=1.6, c=AQUA); b.set_ylim(14, 11.9); b.set_ylabel('4.6-micron\nmagnitude'); b.grid(axis='y', color=GRID, lw=.7); b.set_axisbelow(True); b.set_title('Infrared (WISE, NEOWISE): brighter when the visible light is fainter')
c = f.add_subplot(G[2, 0]); S = pd.read_csv('shift_by_brightness.csv'); F = pd.read_csv('two_source_fits.csv')
th = np.radians(F.direction_deg); c.plot(F.separation_mas * np.sin(th), F.separation_mas * np.cos(th), 's', ms=8, c=BLUE, alpha=.45, mew=0)
c.errorbar(S.east_mas, S.north_mas, xerr=S.east_err, yerr=S.north_err, fmt='o-', ms=8, lw=1.4, c=INK, ecolor=SOFT)
for k, r in S.iterrows():
    if k in (0, 3, 4, 5): c.annotate(f'G {r.G_median:.1f}', (r.east_mas, r.north_mas), xytext=(9, 4), textcoords='offset points', ha='left')
c.annotate('blue source\n(16 fits)', (-62, -92), xytext=(-8, -92), textcoords='data', color=INK, ha='center', arrowprops=dict(arrowstyle='-', color=SOFT, lw=.8))
c.set_xlim(35, -110); c.set_ylim(-120, 12); c.set_aspect('equal', adjustable='box'); c.grid(color=GRID, lw=.7); c.set_axisbelow(True); c.set_xlabel('east (thousandths of an arcsecond)'); c.set_ylabel('north'); c.set_title('Gaia: the light centre moves as the star fades')
d = f.add_subplot(G[2, 1]); R = pd.read_csv('rhythm.csv'); q = R[R.band == 'g']; ph = (q.mjd.values / 8.52) % 1; z = q.red_star_mag_minus_trend.values; e = np.linspace(0, 1, 11); m = [np.median(z[(ph >= u) & (ph < v)]) for u, v in zip(e, e[1:])]
for s in (0, 1): d.plot(ph + s, z, '.', ms=6, c='#a8a8a8', mew=0, label=None if s else 'one night'); d.plot((e[:-1] + e[1:]) / 2 + s, m, 'o-', ms=7, lw=1.8, c=BLUE, label=None if s else 'middle value')
d.set_ylim(2.1, -2.75); d.set_xlim(0, 2); d.legend(frameon=False, ncol=2, loc='upper right', markerscale=1.3); d.grid(axis='y', color=GRID, lw=.7); d.set_axisbelow(True); d.set_xlabel('cycles of 8.52 days'); d.set_ylabel('magnitudes, slow changes removed'); d.set_title('ZTF g, floor subtracted: the 8.52-day rhythm')
buf = io.BytesIO(); f.savefig(buf, dpi=120, bbox_inches='tight', facecolor='white'); im = Image.open(buf).convert('RGB'); im.save('figure.webp', quality=82, method=6); print(im.size)
