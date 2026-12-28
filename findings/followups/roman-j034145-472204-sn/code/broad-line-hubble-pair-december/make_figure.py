"""Draws the figure from the tables in this folder: make_figure.py OUTPUT.webp (needs numpy, scipy, matplotlib, pillow)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from check import rows, roman, C

INK, INK2, GRID, BLUE, ORANGE = '#191919', '#666666', '#e4e4e4', '#257de0', '#f47230'
plt.rcParams.update({'font.size': 11, 'axes.edgecolor': '#bbbbbb', 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2, 'text.color': INK,
                     'axes.spines.top': False, 'axes.spines.right': False})
fig = plt.figure(figsize=(11, 8.6))
gs = fig.add_gridspec(2, 2, height_ratios=[.8, 1], hspace=.36, wspace=.24)

# Hubble, September 2013
a = fig.add_subplot(gs[0, 0])
v = [r for r in rows('hubble_2013.csv') if r['image'] == 'F555W']
im = np.zeros((max(int(r['row']) for r in v) + 1, max(int(r['column']) for r in v) + 1))
for r in v:
    im[int(r['row']), int(r['column'])] = float(r['uJy'])
S, x0, y0 = .03962, 15.965, 16.292                                              # arcsec per pixel; column and row of star A
ex = [(x0 + .5)*S, (x0 - im.shape[1] + .5)*S, (-.5 - y0)*S, (im.shape[0] - .5 - y0)*S]
a.imshow(np.sqrt(np.clip(im, 0, None)), origin='lower', cmap='gray_r', extent=ex, interpolation='nearest', vmin=.05, vmax=.32)
q = np.array([[float(r['east_arcsec']), float(r['north_arcsec'])] for r in rows('varying_light_position.csv')])
a.plot(*q.mean(0), marker='+', ms=17, mew=2, color=BLUE)
for n, xy, t in (('A', (0, 0), (-.16, .27)), ('B', (.088, -.094), (.27, -.27))):
    a.annotate(n, xy, t, fontsize=14, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=INK2, lw=.9, shrinkB=9 if n == 'A' else 3))
a.text(-.70, .30, 'neighbour W', ha='center', color=INK)
a.text(.50, .50, 'cross: the light that varies in Roman', ha='left', va='top', color=INK)
a.set_xlim(.55, -1.05), a.set_ylim(-.5, .55)
a.set_xlabel('arcsec east of A'), a.set_ylabel('arcsec north of A')
a.set_title('Hubble, September 2013 (F555W)', fontsize=11, loc='left')

# Roman: the object and its neighbours on the three dates
b = fig.add_subplot(gs[0, 1])
tr = roman()
day = [0, 11, 40]
nb = [i for i in tr[0, 1][1] if i in tr[0, 2][1]]
for i in nb:
    b.plot(day, [0, tr[0, 1][1][i], tr[0, 2][1][i]], color='#b9b9b9', lw=1.1, label='%d neighbours' % len(nb) if i == nb[0] else None)
b.plot(day, [0, tr[0, 1][0], tr[0, 2][0]], color=BLUE, lw=2.4, marker='o', ms=9, mec='white', mew=1.5, label='the variable')
b.invert_yaxis()
b.set_xticks(day, ['5 Nov', '16 Nov', '15 Dec'])
b.set_ylabel('magnitudes fainter than on 5 Nov')
b.grid(axis='y', color=GRID), b.set_axisbelow(True)
b.legend(frameon=False, loc='lower right')
b.set_title('Roman 2026, mean of five filters (0.6 to 1.6 µm)', fontsize=11, loc='left')

# MUSE: the H-alpha region
c = fig.add_subplot(gs[1, :])
t = [r for r in rows('muse_halpha.csv') if r['night'] == '2019-11-22']
g = lambda k: np.array([float(r[k]) for r in t])
vel = (g('wavelength_air_A')/6562.80 - 1)*C - 1000
m, far = abs(vel) < 2100, (abs(vel) > 1500) & (abs(vel) < 3000)
o, w = g('object') - np.median(g('object')[far]), g('neighbour_W') - np.median(g('neighbour_W')[far])
k = o[abs(vel - 945) < 40].sum()/w[abs(vel - 945) < 40].sum()                    # scaled to the same narrow [N II] line
c.plot(vel[m], w[m]*k/100, color=ORANGE, lw=1.8, drawstyle='steps-mid', label='neighbour W, scaled to\nthe same narrow lines')
c.plot(vel[m], o[m]/100, color=BLUE, lw=2.2, drawstyle='steps-mid', label='the variable\n(A and B together)')
c.axhline(0, color=GRID, lw=1, zorder=0)
c.set_ylim(-2, 20)
c.annotate('broad Hα', (330, 4.6), (560, 9), fontsize=12, ha='center', arrowprops=dict(arrowstyle='-', color=INK2, lw=.9))
c.text(0, 20.3, 'narrow Hα', ha='center', color=INK2), c.text(-675, 20.3, '[N II]', ha='center', color=INK2), c.text(945, 20.3, '[N II]', ha='center', color=INK2)
c.legend(frameon=False, loc='upper left', bbox_to_anchor=(0, .98))
c.set_xlabel('speed relative to the narrow Hα line, km/s (the narrow peaks run off the top)')
c.set_ylabel('flux, 10$^{-18}$ erg/s/cm²/Å')
c.set_title('ESO VLT/MUSE, 22 November 2019', fontsize=11, loc='left', pad=20)
fig.savefig(sys.argv[1], dpi=110, bbox_inches='tight', facecolor='white', pil_kwargs=dict(quality=88, method=6))
