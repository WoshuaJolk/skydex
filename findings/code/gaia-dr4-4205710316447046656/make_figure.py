"""Draws the figure from the tables in this folder:  uv run --with numpy,pandas,matplotlib,pillow python make_figure.py figure.webp"""
import numpy as np, pandas as pd, os, sys, io, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)) + '/'; R = lambda f: pd.read_csv(H + f); yr = lambda m: 2000 + (np.asarray(m) - 51544.5)/365.25; mag = lambda f: 23.9 - 2.5*np.log10(f)
INK, MUTE, GRID = '#191919', '#666666', '#e4e4e4'; BLUE, GREEN, ORANGE, GREY = '#257de0', '#00b894', '#f47230', '#a9a8a2'
plt.rcParams.update({'font.size': 12.5, 'axes.edgecolor': '#c3c2b7', 'axes.labelcolor': MUTE, 'xtick.color': MUTE, 'ytick.color': MUTE, 'axes.spines.top': False, 'axes.spines.right': False, 'text.color': INK, 'font.family': 'DejaVu Sans'})
fig, (a, b) = plt.subplots(2, 1, figsize=(10, 9.4), height_ratios=[3, 1.05], sharex=True); fig.patch.set_facecolor('white')
g, p, z, w = R('gaia_visits.csv'), R('panstarrs.csv'), R('ztf_images.csv'), R('unwise_periods.csv')
s, n = g[g.who == 'star'], g[g.who == 'neighbour']; gy = lambda q: yr(q.jd - 2400000.5)
a.plot(gy(n), n.G - .75, 'o', ms=3.5, c=GREY, mew=0); q = z[z.band == 'r']; a.plot(yr(q.mjd), mag(q.neighbour_ujy) - .75, 'o', ms=2.2, c=GREY, mew=0, alpha=.7)
a.plot(gy(s), s.G, 'o', ms=5, c=BLUE, mew=0)
for f, c in (('r', ORANGE), ('g', GREEN)):
    q = p[(p.who == 'star') & (p.band == f)]; a.plot(yr(q.mjd), q.mag, 's', ms=5.5, c=c, mec='white', mew=.5); q = z[z.band == f]; a.plot(yr(q.mjd), mag(q.star_ujy.where(q.star_ujy > 0)), 'o', ms=2.6, c=c, mew=0, alpha=.38); y = yr(q.mjd).astype(int)
    for t in range(2018, 2027): k = q[y == t]; a.plot(np.median(yr(k.mjd)), mag(k.star_ujy.median()), 'D', ms=9, c=c, mec='white', mew=1.4, zorder=5)
a.axvline(2018.66, c=MUTE, lw=1, ls=(0, (4, 3))); a.text(2018.55, 20.95, 'August 2018', ha='right', color=MUTE); a.set_ylim(21.35, 16.95); a.grid(axis='y', c=GRID, lw=.8); a.set_axisbelow(True); a.set_ylabel('magnitude (fainter downwards)')
for x, y, t, c in ((2010.3, 17.08, 'neighbour 3.3 arcsec away, shifted up by 0.75', GREY), (2015.0, 17.86, 'Gaia G', BLUE), (2010.3, 17.83, 'red light (r)', ORANGE), (2010.3, 18.92, 'green light (g)', GREEN)): a.plot(x, y, 'o', ms=8, c=c, mew=0); a.text(x + .2, y, t, va='center')
a.text(2014.75, 19.85, 'squares: Pan-STARRS\nsmall dots: ZTF, one per picture\ndiamonds: ZTF, median of a year', color=MUTE, va='center', ha='center', fontsize=11.5)
v = w[w.band == 'W1'].reset_index(drop=True); x = [2018.5, 2019.5, 2020.5, 2022.8]; b.axhline(0, c='#c3c2b7', lw=1); b.fill_between([2014, 2027], -3.9, 3.9, color='#eeede8', lw=0)
b.plot([2014.2, 2018.0], [0, 0], c=INK, lw=4, solid_capstyle='butt'); b.errorbar(x, v.pair_change_percent, yerr=v.star_to_star_scatter_percent, xerr=[.4, .4, .4, 1.55], fmt='D', ms=8, c=INK, mec='white', mew=1.2, lw=1.8)
b.text(2010.1, -4, '3.4 micron (WISE):\nthe star and its neighbour\ntogether, against 2014-17', va='top'); b.text(2027, 4.6, 'grey: scatter of 90 comparison stars', color=MUTE, fontsize=11.5, va='bottom', ha='right'); b.plot([2021.25, 2024.35], [-4, -4], c=INK, lw=1.6, ls=(0, (2, 1.5))); b.text(2024.5, -4.6, 'ordinary dust\nwould take this', fontsize=11.5, va='top'); b.set_ylim(-46, 14); b.set_ylabel('change (%)', labelpad=2); b.grid(axis='y', c=GRID, lw=.8); b.set_axisbelow(True); b.set_xlim(2009.9, 2027.1); b.set_xticks(range(2010, 2027, 2))
plt.tight_layout(); B = io.BytesIO(); fig.savefig(B, dpi=140, facecolor='white'); Image.open(B).convert('RGB').save(sys.argv[1] if len(sys.argv) > 1 else 'figure.webp', quality=82, method=6)
