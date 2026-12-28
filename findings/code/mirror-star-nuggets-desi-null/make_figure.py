"""Draws the figure from the attached tables. Run in this folder: uv run --with numpy,pandas,matplotlib,pillow python make_figure.py [output.webp]"""
import sys
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

BLUE, ORANGE, AQUA, INK, SOFT = '#257de0', '#f47230', '#00b894', '#191919', '#666666'
plt.rcParams.update({'font.size': 10.5, 'font.family': 'DejaVu Sans', 'axes.edgecolor': '#bbbbbb', 'axes.labelcolor': INK, 'text.color': INK, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.spines.top': False, 'axes.spines.right': False})
fig = plt.figure(figsize=(11, 11.2))
grid = fig.add_gridspec(3, 2, height_ratios=[1, 1, 1.75], hspace=.5, wspace=.22, left=.07, right=.98, top=.955, bottom=.055)

s = pd.read_csv('spectra.csv')
PANELS = [('planted', 'What we searched for: a published nugget model ($M_G$ 10.8) planted in the noise of a real spectrum', 3.6, 'Grey: the planted spectrum. Blue: the best-fitting nugget model. It removes 96% of the misfit.'),
          ('real_star', 'A real star with the same signs: SDSS J1243+0255, a known cataclysmic variable', 7.2, 'Grey: the DESI spectrum. Blue: the best-fitting nugget model. It removes 47% of the misfit.')]
for row, (name, title, top, note) in enumerate(PANELS):
    a = fig.add_subplot(grid[row, :])
    a.plot(s.wavelength_A, s[name], color='#8a8a8a', lw=.9)
    a.plot(s.wavelength_A, s[name + '_model'], color=BLUE, lw=1.3, alpha=.9)
    a.axvline(8206, color=SOFT, lw=.8, ls=(0, (4, 3)))
    a.text(8230, top * .80, 'Paschen edge, 8206 Å', color=SOFT, fontsize=9.5)
    a.text(6595, 2.0 if name == 'planted' else top * .80, 'H-alpha', color=SOFT, fontsize=9.5)
    a.set(xlim=(3650, 9800), ylim=(0, top), ylabel='Relative flux')
    a.set_title(title, loc='left', fontsize=11.5, fontweight='bold', pad=20)
    a.text(0, 1.035, note, transform=a.transAxes, color=SOFT, fontsize=9.8)
a.set_xlabel('Wavelength (Å, vacuum)')

a = fig.add_subplot(grid[2, 0])
m, l, p = pd.read_csv('searched_stars_map.csv'), pd.read_csv('limits.csv'), pd.read_csv('passing_stars.csv')
xb, yb = np.arange(-.1, 1.1501, .025), np.arange(4.8, 17.61, .2)
H = np.histogram2d(m.bp_rp, m.M_G, bins=[xb, yb], weights=m.stars)[0]
a.pcolormesh(xb, yb, np.log10(np.where(H > 0, H, np.nan)).T, cmap='Greys', vmin=-.8, vmax=3.4, lw=0, rasterized=True)
ok = l.limit_uniform.notna()
a.scatter(l.bp_rp[ok], l.M_G[ok], s=46, color=BLUE, edgecolor='white', lw=1, zorder=3, label='published nugget models')
a.scatter(l.bp_rp[~ok], l.M_G[~ok], s=55, color=INK, marker='x', lw=1.8, zorder=6, label='one model our search cannot find')
a.scatter(p.bp_rp, p.M_G, s=34, color=ORANGE, edgecolor='white', lw=.8, zorder=4, marker='^', label='79 stars that passed the rule')
a.scatter([0.666], [6.92], s=80, color=AQUA, edgecolor='white', lw=1, zorder=5, marker='D', label='left over from the second search')
a.scatter([], [], s=24, color='#b5b5b5', marker='s', label='27,673 stars searched')
a.set(xlim=(-.15, 1.2), ylim=(20.7, 5.2), yticks=range(6, 17, 2), xlabel='Gaia colour BP − RP', ylabel='Absolute magnitude $M_G$ (fainter is lower)')
a.set_title('Where they lie', loc='left', fontsize=11.5, fontweight='bold')
a.legend(frameon=False, fontsize=9.5, loc='lower left', handletextpad=.3, borderaxespad=.2)

a = fig.add_subplot(grid[2, 1])
for r in l[ok].itertuples():
    a.plot([r.M_G, r.M_G], [r.limit_uniform, r.limit_disc300], color=BLUE, lw=1, alpha=.45, zorder=2)
for inside, face, text in ((True, BLUE, "inside DESI's white dwarf selection"), (False, 'white', 'outside it: few stars were observed')):
    q = l[ok & (l.in_desi_white_dwarf_cut == inside)]
    a.scatter(q.M_G, q.limit_uniform, s=46, facecolor=face, edgecolor=BLUE, lw=1.4, zorder=3, label=text)
a.plot([], [], color=BLUE, lw=1, alpha=.45, label='top of line: disc with a 300 pc scale height')
a.set_yscale('log')
a.set(xlabel='Absolute magnitude $M_G$ of the model', ylabel='At most this many per cubic parsec (95%)', xlim=(6.4, 15.2), ylim=(2e-9, 2e-5))
a.set_title('Upper limit for each model', loc='left', fontsize=11.5, fontweight='bold')
a.grid(axis='y', color='#eeeeee', lw=.8)
a.set_axisbelow(True)
a.legend(frameon=False, fontsize=9.5, loc='upper left', borderaxespad=0)

out = sys.argv[1] if len(sys.argv) > 1 else 'figure.webp'
fig.savefig('figure_tmp.png', dpi=130)
from PIL import Image
import os
Image.open('figure_tmp.png').convert('RGB').save(out, quality=82, method=6)
os.remove('figure_tmp.png')
