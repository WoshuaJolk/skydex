"""Draws the figure of the entry. Usage: uv run --with numpy,pandas,scipy,astropy,matplotlib,pillow python make_figure.py out.webp"""
import sys, io, numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
import check_star as K
plt.rcParams.update({'font.size': 10.5, 'font.family': 'DejaVu Sans', 'axes.edgecolor': '#bbbbbb', 'text.color': '#191919', 'axes.labelcolor': '#444444', 'xtick.color': '#555555', 'ytick.color': '#555555'})
fig, ax = plt.subplots(1, 3, figsize=(13, 4.5), sharey=True, gridspec_kw=dict(width_ratios=[1.15, 1.2, 1.15])); year = K.year
x = K.read('eros.csv'); x = x[(x.band == 'R') & (x.mag_error < .15)]; up = x.mag.median() - x.mag; ax[0].plot(year(x.mjd), up, '.', c='#c4c4c4', ms=4, label='EROS-2 R, single nights')
q = pd.DataFrame(dict(g=np.floor(x.mjd/60), t=year(x.mjd), d=up)).groupby('g').agg(t=('t', 'mean'), d=('d', 'median'), n=('d', 'size'), s=('d', 'std')); q = q[q.n > 3]; ax[0].errorbar(q.t, q.d, 1.25*q.s/q.n**.5, fmt='D', ms=5, c='#555555', lw=1, label='60-day medians')
t = np.arange(56800., 58900., 1.)
for a in ax[1:]:
    a.plot(year(t), 2.5*np.log10(1 + K.lens(K.LENS.x, t)), '-', c='#777777', lw=1.6, zorder=1, label='Simplest lens'); a.plot(year(t), 2.5*np.log10(1 + K.pointed(K.POINT.x, t)), '--', c='#b05cc8', lw=1.4, zorder=1, label='Pointed bump, not a lens')
ax[1].errorbar(year(K.G.mjd), K.G.up, K.G.err, fmt='o', ms=5, c='#257de0', lw=1, zorder=3, label='Gaia G, one point a visit')
for b, c, m in zip('gri', ('#257de0', '#f47230', '#00a383'), 'os^'): n = K.N[b]; ax[2].errorbar(year(n.mjd), n.up, n.err, fmt=m, ms=6, c=c, mec='white', mew=.5, lw=1, zorder=3, label=f'DECam {b}, one point a night')
for a, h in zip(ax, ('EROS-2, 1996 to 2002: no such rise', 'Gaia, 2014 to 2020', 'DECam, 2018 and 2019')): a.axhline(0, c='#dddddd', lw=.8, zorder=0); a.set_title(h, fontsize=11.5, loc='left'); a.grid(alpha=.18); a.legend(frameon=False, fontsize=9.5, loc='upper left'); [a.spines[s].set_visible(False) for s in ('top', 'right')]
ax[0].set_ylim(-.14, .36); ax[0].set_ylabel('Brighter than usual (magnitudes)'); ax[1].set_xlim(2014.4, 2020.3); ax[2].set_xlim(2018, 2020); ax[2].set_xticks([2018, 2018.5, 2019, 2019.5, 2020], ['2018', '2018.5', '2019', '2019.5', '2020']); fig.tight_layout()
o = io.BytesIO(); fig.savefig(o, dpi=120, facecolor='white'); Image.open(o).convert('RGB').save(sys.argv[1], 'WEBP', quality=85, method=6)
