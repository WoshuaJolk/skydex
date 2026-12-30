"""Draws the figure from the tables in this folder. The three small DECam pictures need the image files
(python3 make_figure.py FRAMES_DIR); without them their place stays empty."""
import os, sys, numpy as np, pandas as pd
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
H = os.path.dirname(os.path.abspath(__file__)) + '/'; T = lambda n: pd.read_csv(H + n)
BLUE, ORANGE, AQUA, INK, SEC, GRID = '#257de0', '#f47230', '#00b894', '#191919', '#555555', '#e6e6e6'
plt.rcParams.update({'font.size': 13, 'font.family': 'DejaVu Sans', 'text.color': INK, 'axes.edgecolor': '#999999', 'axes.labelcolor': SEC, 'xtick.color': SEC, 'ytick.color': SEC, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.titlelocation': 'left', 'axes.titlesize': 14.5, 'axes.titleweight': 'bold', 'axes.grid': True, 'grid.color': GRID, 'axes.axisbelow': True, 'legend.frameon': False, 'legend.fontsize': 12})
f = plt.figure(figsize=(14, 13.6), dpi=100); G = GridSpec(3, 12, figure=f, hspace=.30, wspace=1.4, left=.065, right=.985, top=.965, bottom=.05)
# Hen 2-70
a = f.add_subplot(G[0, :7]); d = T('hen270_decam_i.csv'); b = d.mag_diff[d.year < 2017.5].median(); g = T('hen270_gaia.csv'); w = T('hen270_wise.csv'); w = w[w.year > 2013]
a.plot(g.year, g.G - g.G[g.year < 2017.3].median(), 'o', ms=4, c=AQUA, label='Gaia, visible light (G)'); a.plot(w.year, w.W1 - w.W1[w.year < 2017.6].median(), 's-', lw=1.6, ms=7, c=ORANGE, label='WISE, infrared (3.4 µm)'); a.plot(d.year, d.mag_diff - b, 'D-', lw=1.8, ms=8, c=BLUE, label='DECam, red light (i)')
a.set(ylim=(2.75, -.25), xlim=(2013.7, 2026), ylabel='fading (magnitudes)', title='Hen 2-70: the red star in the middle fades'); a.legend(loc='lower left'); a.annotate('faintest: January 2024', (2024.08, 2.46), (2019.2, 2.62), color=INK, fontsize=12, va='center', arrowprops=dict(arrowstyle='-', color=SEC))
if len(sys.argv) > 1:
    from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates; import glob, warnings; warnings.filterwarnings('ignore')
    ra, de, n, half = 173.79564, -60.283613, 160, 14.
    for i, (day, lab) in enumerate((('2017-01-20', 'January 2017'), ('2020-01-30', 'January 2020'), ('2024-01-31', 'January 2024'))):
        h = fits.open(glob.glob(f'{sys.argv[1]}/hen_i_{day}_*.fits.fz')[0]); e = [x for x in h if x.data is not None and x.data.ndim == 2][0]; W = WCS(e.header); q = np.linspace(-half, half, n)/3600; X, Y = np.meshgrid(-q, q)
        x, y = W.all_world2pix(ra + X/np.cos(np.radians(de)), de + Y, 0); I = map_coordinates(e.data.astype(float), [y, x], order=1); r = lambda A, B: np.hypot((X*3600 - A), (Y*3600 - B))
        I -= np.median(I); star = I[r(-4.57, -5.90) < 1.6].sum()  # scaled to the steady neighbour star
        s = f.add_axes([.605 + i*.128, .755, .122, .122*14/13.6]); s.imshow(np.arcsinh(I/star*600), origin='lower', cmap='gray_r', vmin=-.1, vmax=3.6); s.set_xticks([]); s.set_yticks([]); s.grid(False); [v.set_visible(True) for v in s.spines.values()]
        c = n/2; k = n/(2*half); s.plot([c - 4.6*k, c - 1.9*k], [c, c], c=ORANGE, lw=2.4); s.plot([c, c], [c + 1.9*k, c + 4.6*k], c=ORANGE, lw=2.4); s.set_xlim(0, n - 1); s.set_ylim(0, n - 1); s.set_title(lab, fontsize=12.5, fontweight='normal', loc='center')
        if i == 0: s.plot([8, 8 + 10*k], [9, 9], c=INK, lw=2.4); s.text(8 + 5*k, 13, '10″', ha='center', fontsize=11)
    f.text(.605, .728, 'DECam pictures in i, north up, east left', fontsize=12, color=SEC)
# UVQS J1847
a = f.add_subplot(G[1, :7]); s = T('uvqs1847_dupont_spectrum.csv'); a.plot(s.wavelength_A, s.counts/1e4, c=BLUE, lw=1.1); a.set(xlim=(4250, 5080), ylim=(0, 17.5), xlabel='wavelength (Å)', ylabel='light (arbitrary units)', title='UVQS J1847−4126: lines of very dense gas (du Pont, 2014)')
for l, y, t, ha in ((4363, 11.3, 'oxygen [O III] 4363:\nstrong only in hot,\nvery dense gas', 'left'), (4861, 10., 'hydrogen', 'center'), (4959, 13.2, '[O III]', 'center'), (5007, 16.4, '[O III]', 'right')): a.text(l + (8 if ha == 'left' else -8 if ha == 'right' else 0), y, t, ha=ha, va='center', fontsize=12)
a = f.add_subplot(G[1, 7:]); p = T('uvqs1847_spherex.csv'); p = p[p.flagged_pixels == 0]; a.errorbar(p.wavelength_um, p.flux_mJy, p.error_mJy, fmt='o', ms=4, c=ORANGE, lw=1, label='SPHEREx, 2026'); m = T('uvqs1847_photometry.csv').set_index('band').magnitude
a.plot([3.35, 4.6, 11.6, 22.1], [309.54*10**(-.4*m.W1)*1e3, 171.79*10**(-.4*m.W2)*1e3, 31.67*10**(-.4*m.W3)*1e3, 8.363*10**(-.4*m.W4)*1e3], 's', ms=9, c=AQUA, label='WISE'); a.set(xscale='log', yscale='log', xlim=(.7, 27), ylim=(.25, 70), xlabel='wavelength (µm)', ylabel='brightness (mJy)', title='… and warm dust'); a.set_xticks([1, 2, 5, 10, 20]); a.set_xticklabels(['1', '2', '5', '10', '20']); a.set_yticks([1, 10]); a.set_yticklabels(['1', '10']); a.minorticks_off(); a.legend(loc='upper left'); a.text(1.085, 3.7, 'helium', ha='center', fontsize=12); a.text(4.04, 4.4, 'hydrogen', ha='center', fontsize=12); a.annotate('dust', (10, 14), fontsize=12, ha='right')
# PPA J1809-3233
a = f.add_subplot(G[2, :6]); g = T('ppa1809_gaia.csv').dropna(subset=['G']); c = np.polyfit(g.year - 2017, g.G, 1); d = T('ppa1809_decam_r.csv'); d = d[d.comparison_scatter < .025]; o = np.median(d.mag_diff - np.polyval(c, d.year - 2017)); x = np.array([2014, 2025.5])
a.plot(x, np.polyval(c, x - 2017) - c[1], c=SEC, lw=1.4, label='line through Gaia alone'); a.plot(g.year, g.G - c[1], 'o', ms=5, c=AQUA, label='Gaia (G)'); a.plot(d.year, d.mag_diff - o - c[1], 'D', ms=9, c=BLUE, mec='white', label='DECam (r)'); a.set(ylim=(.17, -.31), xlim=(2013.8, 2025.6), ylabel='change (magnitudes)', title='PPA J1809−3233 brightens steadily'); a.legend(loc='upper left')
# V886 Her
a = f.add_subplot(G[2, 6:]); v = T('v886her_plates.csv'); a.plot(v.year, v.B_mag, '.', ms=3, c='#b9c4cf', label='single plates'); k = (v.year//5*5).astype(int); q = v.groupby(k).agg(y=('year', 'median'), m=('B_mag', 'median'), n=('year', 'size')); q = q[q.n > 5]; a.plot(q.y, q.m, 'D', ms=8, c=BLUE, mec='white', label='Harvard plates, 5 years each'); u = T('v886her_other_telescopes.csv'); a.errorbar(u.year, u.B_mag, u.error, fmt='s', ms=7, c=ORANGE, mec='white', label='Tycho, photoelectric, APASS')
a.set(ylim=(12.15, 9.35), xlim=(1890, 2017), ylabel='blue magnitude', title='V886 Her: brightest around 1930, fading since'); a.legend(loc='lower left', markerscale=1.1)
out = sys.argv[2] if len(sys.argv) > 2 else 'figure.webp'; f.savefig(out, **({'pil_kwargs': {'quality': 88}} if out.endswith('webp') else {}))
