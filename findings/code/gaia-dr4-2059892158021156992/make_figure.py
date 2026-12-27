"""Draws the figure from the tables in this folder:  uv run --with numpy,pandas,matplotlib,pillow python make_figure.py figure.webp"""
import numpy as np, pandas as pd, os, sys, io, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)) + '/'; R = lambda f: pd.read_csv(H + f)
INK, MUTE, GRID, BLUE, ORANGE = '#191919', '#666666', '#e4e4e4', '#257de0', '#f47230'
plt.rcParams.update({'font.size': 12.5, 'axes.edgecolor': '#c3c2b7', 'axes.labelcolor': MUTE, 'xtick.color': MUTE, 'ytick.color': MUTE, 'axes.spines.top': False, 'axes.spines.right': False, 'text.color': INK, 'font.family': 'DejaVu Sans'})
fig = plt.figure(figsize=(10, 9.6)); fig.patch.set_facecolor('white')
a = fig.add_axes([.1, .66, .875, .325]); b = fig.add_axes([.1, .285, .875, .345], sharex=a)
g = R('gaia_visits.csv'); q = np.median(g.G[g.days_since_2010 < 2570]); g['visit'] = (g.days_since_2010.diff() > 1.5).cumsum(); v = g.groupby('visit').agg(d=('days_since_2010', 'mean'), G=('G', 'median'))
pc = lambda m: 100*(10**(-.4*(m - q)) - 1); a.axhline(0, c='#c3c2b7', lw=1); a.plot(2010 + v.d/365.25, pc(v.G), 'o-', ms=6, lw=1, c=BLUE, mec='white', mew=.7)
a.set_ylim(-16.5, 3.5); a.set_ylabel('change (%)'); a.text(2010.1, 1.2, 'Visible light (Gaia G)', fontweight='bold', va='bottom'); a.text(2018.1, -14.2, 'faintest from May\nto October 2017', color=MUTE, fontsize=11.5, va='center', ha='left'); a.set_yticks([0, -5, -10, -15]); a.text(2019.08, 1.3, 'grey: the dip', color=MUTE, fontsize=11.5, va='bottom', ha='left')
N = 10**(.4*(22.5 - 14.447))/100; w = R('infrared_visits.csv'); w = w[w.band == 'W1']; y = R('infrared_yearly.csv'); y = y[y.band == 'w1']
b.axhline(0, c='#c3c2b7', lw=1); b.errorbar(w.year, w.a_added/N, yerr=w.a_err/N, fmt='o', ms=7, c=ORANGE, mec='white', mew=.8, lw=1.4, zorder=3)
b.errorbar([2010.6, 2017.55, 2018.55, 2019.55, 2020.55, 2022.75], y.added_flux/N, xerr=[.3, .28, .28, .28, .28, 1.6], fmt='D', ms=6.5, c=INK, mec='white', mew=.8, lw=1.8, zorder=4)
b.set_ylim(-14, 78); b.set_ylabel('added light (% of the normal star)'); b.text(2010.1, 70, 'Infrared light, 3.4 micron (WISE)', fontweight='bold', va='bottom')
b.plot(2010.25, 61, 'o', ms=7, c=ORANGE); b.text(2010.5, 61, 'half-year visits, single exposures', va='center', color=MUTE); b.plot(2010.25, 52.5, 'D', ms=6.5, c=INK); b.text(2010.5, 52.5, 'unWISE images, one or more years', va='center', color=MUTE)
for x in (a, b): x.axvspan(2017.06, 2018.95, color='#eeede8', lw=0, zorder=0); x.grid(axis='y', c=GRID, lw=.8); x.set_axisbelow(True)
a.set_xlim(2009.9, 2025); a.set_xticks(range(2010, 2026, 2)); a.tick_params(labelbottom=False)
s = R('infrared_stamps.csv'); s = s[s.band == 'w1']; P = ['2010', '2017', '2018', '2019', '2020', '2021-24']
fig.text(.1, .222, '3.4 micron images minus the mean of 2014-16. Circle: the star. Black: remains of two bright neighbours', color=MUTE, fontsize=11.5, va='bottom')
for i, p in enumerate(P):
    x = fig.add_axes([.1 + i*.1475, .035, .1375, .1432*10/9.6*.96]); k = s[s.years == p].pivot(index='dy_pix', columns='dx_pix', values='difference').values; x.imshow(k, origin='lower', cmap='Greys', vmin=-40, vmax=130, extent=[-11.5, 11.5, -11.5, 11.5], interpolation='nearest')
    t = np.linspace(0, 2*np.pi, 100); x.plot(-.458 + 3.6*np.cos(t), .188 + 3.6*np.sin(t), c=ORANGE, lw=1.6); x.set_xticks([]); x.set_yticks([]); x.set_title(p, fontsize=12, pad=3, color=INK)
    for sp in x.spines.values(): sp.set_visible(True); sp.set_color('#c3c2b7')
fig.text(.1, .008, 'North up, east left, 63 arcsec wide', color=MUTE, fontsize=11)
B = io.BytesIO(); fig.savefig(B, dpi=140, facecolor='white'); Image.open(B).convert('RGB').save(sys.argv[1] if len(sys.argv) > 1 else 'figure.webp', quality=82, method=6)
