"""Draws the figure and the three radio pictures from the tables in this folder.
uv run --with numpy,pandas,scipy,matplotlib,pillow python make_figure.py OUTPUT_FOLDER"""
import sys, os, io
import numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
from scipy.ndimage import zoom
from PIL import Image
OUT = os.path.abspath(sys.argv[1]); os.chdir(os.path.dirname(os.path.abspath(__file__)))
from check_numbers import earth, smooth_level
INK, SOFT, GRID, GREY, BLUE, ORANGE = '#191919', '#666666', '#e6e6e6', '#b4b4b4', '#257de0', '#f47230'
plt.rcParams.update({'font.size': 13, 'axes.edgecolor': '#b0b0b0', 'axes.labelcolor': SOFT, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.grid': True, 'grid.color': GRID, 'grid.linewidth': .8, 'axes.axisbelow': True, 'text.color': INK})
fig = plt.figure(figsize=(11, 10.4)); gs = fig.add_gridspec(2, 2, height_ratios=[1, 1], hspace=.33, wspace=.24, left=.08, right=.975, top=.955, bottom=.07)

a = fig.add_subplot(gs[0, 0])                                # 1. the two positions
g = pd.read_csv('gaia_rows.csv').set_index('release').loc['DR4']
f = [l for l in open('rfc_line.txt') if l.startswith('RFC')][0][24:].split()
ra, de = 15 * (int(f[0]) + int(f[1]) / 60 + float(f[2]) / 3600), int(f[3]) + int(f[4]) / 60 + float(f[5]) / 3600; c = np.cos(np.radians(de)); ex, ey, r, ep = float(f[6]) * c, float(f[7]), float(f[8]), float(f[-1])
E = earth(ep); al, d = np.radians(g.ra), np.radians(g.dec); pe = E[0] * np.sin(al) - E[1] * np.cos(al); pn = (E[0] * np.cos(al) + E[1] * np.sin(al)) * np.sin(d) - E[2] * np.cos(d)
sx = (g.ra - ra) * 3.6e6 * c + g.pmra * (ep - g.ref_epoch) + g.parallax * pe; sy = (g.dec - de) * 3.6e6 + g.pmdec * (ep - g.ref_epoch) + g.parallax * pn
w, v = np.linalg.eigh([[ex**2, r * ex * ey], [r * ex * ey, ey**2]])
for k, al_ in ((2.4477, .16), (1.5096, .32)): a.add_patch(Ellipse((0, 0), 2 * k * w[1]**.5, 2 * k * w[0]**.5, angle=np.degrees(np.arctan2(v[1, 1], v[0, 1])), color=ORANGE, alpha=al_, lw=0))
a.plot(0, 0, '+', c=INK, ms=12, mew=1.6); a.plot(sx, sy, 'o', c=BLUE, ms=12, mec='w', mew=1.5)
a.annotate('the star\n(Gaia, moved\nto the same date)', (sx, sy), (17.5, -9), va='center', ha='left', arrowprops=dict(arrowstyle='-', color=SOFT, shrinkB=7)); a.annotate('radio source, with the regions\nthat hold it in 68% and 95%', (-3, 3.5), (3, 13.5), va='center', ha='center', arrowprops=dict(arrowstyle='-', color=SOFT))
a.set_xlim(19, -19); a.set_ylim(-19, 19); a.set_aspect('equal'); a.set_xlabel('east (thousandths of an arcsecond)'); a.set_ylabel('north (thousandths of an arcsecond)'); a.set_title('The radio source lies on the star', loc='left', fontsize=14, color=INK)

b = fig.add_subplot(gs[0, 1])                                # 2. radio brightness
V = pd.read_csv('vlass_fluxes.csv'); y = pd.to_datetime(V.date); V['t'] = y.dt.year + (y.dt.day_of_year - 1) / 365.25
low = V.groupby('source').flux_mJy.min()
for n, q in V.groupby('source'):
    if n != 'star' and low[n] > 4: b.plot(q.t, q.flux_mJy, 'o-', c=GREY, ms=7, lw=1.8, mec='w', mew=1)
q = V[V.source == 'star']; b.plot(q.t, q.flux_mJy, 'o-', c=BLUE, ms=10, lw=2.2, mec='w', mew=1.5)
b.text(2018.75, 10.85, 'the star', va='center'); b.text(2017.75, 5.95, 'grey: four other sources in the same images', color=SOFT, va='center')
b.set_ylim(0, 19); b.set_xlim(2017.2, 2023.8); b.set_ylabel('millijansky at 3 GHz'); b.set_title('Its radio brightness changes', loc='left', fontsize=14, color=INK)

s = fig.add_subplot(gs[1, :])                                # 3. spectra
S = pd.read_csv('gaia_spectra.csv')
for n, off, col, lab in (('the star', 0, BLUE, 'the star'), ('Cyg OB2-9 (O type)', .62, GREY, 'Cyg OB2-9, a known O star'), ('cool star of the field 1', 1.24, GREY, 'a cool star nearby on the sky')):
    q = S[S.object == n]; l, z = q.wavelength_nm.values, q.relative_flux.values; z = z / smooth_level(l, z)
    e = q.relative_flux_error.values; m = 9; W = 1 / e**2; k = np.ones(m); z = np.convolve(z * W, k, 'same') / np.convolve(W, k, 'same')
    s.plot(l[m:-m], z[m:-m] - off, c=col, lw=1.6); s.text(870.25, 1 - off, lab, va='center', color=INK)
for x in (850.035, 854.444, 866.452): s.axvline(x, c=ORANGE, lw=1.4, ls=(0, (4, 3)), zorder=0)
s.text(854.65, 1.32, 'orange: the three calcium lines', color=SOFT, va='center'); s.annotate('band made by matter\nbetween the stars', (862.95, .80), (862.2, .68), color=SOFT, va='center', ha='right', fontsize=11.5, arrowprops=dict(arrowstyle='-', color=SOFT))
s.set_xlim(846, 878); s.set_ylim(-1.0, 1.42); s.set_xticks(range(846, 871, 4)); s.set_yticks([]); s.grid(False); s.set_xlabel('wavelength (nanometres)', x=.375); s.set_ylabel('light (shifted for clarity)'); s.spines['left'].set_visible(False); s.spines['bottom'].set_bounds(846, 870); s.set_title('No calcium lines, unlike in cool stars (Gaia spectra, smoothed)', loc='left', fontsize=14, color=INK)

bio = io.BytesIO(); fig.savefig(bio, dpi=125); Image.open(bio).convert('RGB').save(OUT + '/figure.webp', quality=86, method=6)
P = pd.read_csv('vlass_pixels.csv')
for e, q in P.groupby('epoch'):
    n = int(len(q)**.5); im = zoom(q.mJy_per_beam.values.reshape(n, n), 24, order=3, grid_mode=True, mode='nearest'); im = np.clip((im + .6) / 16.6, 0, 1)**.7
    rows = q.north_arcsec.values.reshape(n, n); im = im if rows[0, 0] > rows[-1, 0] else im[::-1]
    Image.fromarray((im * 255).astype('uint8')).resize((512, 512), Image.LANCZOS).convert('RGB').save(f'{OUT}/radio{q.date.iloc[0][:4]}.webp', quality=82, method=6)
for x in sorted(os.listdir(OUT)): print(x, os.path.getsize(f'{OUT}/{x}') // 1000, 'KB')
