"""Figure of the page, from the tables. uv run --with numpy,astropy,matplotlib,pillow python make_figure.py out.webp"""
import csv, os, sys
import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, Normalize
from PIL import Image
from tglc_clock import CHIPS, earth, unit
D = os.path.dirname(os.path.abspath(__file__)); P = list(csv.DictReader(open(f'{D}/pairs.csv'))); SECTOR, STAR = 30, '272782449'
INK, INK2, GRID, BLUE, ORANGE = '#191919', '#666666', '#e7e7e7', '#257de0', '#f47230'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11, 'text.color': INK, 'axes.edgecolor': '#c2c2c2', 'xtick.color': INK2, 'ytick.color': INK2, 'axes.labelcolor': INK2})
cm = LinearSegmentedColormap.from_list('d', ['#0e3d7e', '#257de0', '#9dc8f7', '#efefef', '#f7b0b0', '#ec4647', '#8f1d1e']); norm = Normalize(-55, 55)
fig = plt.figure(figsize=(11, 7.6), dpi=120); gs = fig.add_gridspec(2, 4, height_ratios=[1, 1.12], left=.075, right=.985, top=.86, bottom=.08, hspace=.36, wspace=.06)

rows = [r for r in P if int(r['sector']) == SECTOR]; t0 = np.median([float(r['tglc_time3']) for r in rows]); E = earth(t0)
def sky(c, x, y):   # direction of pixel (x, y) of a chip
    f = lambda k: float(c[k]); dx, dy = x - f('crpix1'), y - f('crpix2'); u = np.radians(f('cd1_1') * dx + f('cd1_2') * dy); v = np.radians(f('cd2_1') * dx + f('cd2_2') * dy); a0, d0 = np.radians(f('crval1')), np.radians(f('crval2')); den = np.cos(d0) - v * np.sin(d0)
    return unit(np.degrees(a0 + np.arctan2(u, den)), np.degrees(np.arctan2(np.sin(d0) + v * np.cos(d0), np.hypot(u, den))))
for cam in range(1, 5):
    ax = fig.add_subplot(gs[0, cam - 1]); C = [CHIPS[SECTOR, cam, d] for d in range(1, 5)]; cen = [unit(float(c['ra_centre']), float(c['dec_centre'])) for c in C]
    z = np.sum(cen, 0); z /= np.linalg.norm(z); ex = cen[0] - cen[1]; ex -= z * (ex @ z); ex /= np.linalg.norm(ex); ey = np.cross(z, ex); flat = lambda n: (np.degrees((n @ ex) / (n @ z)), np.degrees((n @ ey) / (n @ z)))
    X, Y = np.meshgrid(np.linspace(45, 2092, 60), np.linspace(1, 2048, 60))
    for d, c in enumerate(C):
        n = sky(c, X, Y); a, b = flat(n); ax.pcolormesh(a, b, (cen[d] - n) @ E, cmap=cm, norm=norm, shading='gouraud', rasterized=True); ax.plot(*flat(cen[d]), '+', color=INK, ms=7, mew=1.1)
        q = [r for r in rows if int(r['camera']) == cam and int(r['ccd']) == d + 1]
        if q: a, b = flat(unit(np.array([float(r['ra']) for r in q]), np.array([float(r['dec']) for r in q]))); ax.scatter(a, b, c=[(float(r['tglc_time3']) - float(r['spoc_time3'])) * 86400 for r in q], cmap=cm, norm=norm, s=62, edgecolors='white', linewidths=1.6, zorder=3); ax.scatter(a, b, s=92, facecolors='none', edgecolors=INK, linewidths=.7, zorder=3)
    ax.set_aspect('equal'); ax.set_xticks([]); ax.set_yticks([]); [s.set_visible(False) for s in ax.spines.values()]; ax.set_title(f'Camera {cam}', fontsize=11, color=INK2, pad=4)
fig.text(.075, .965, 'The error depends on where the star falls on its chip', fontsize=13.5, weight='bold'); fig.text(.075, .932, f'Sector {SECTOR}, mid-sector. Background: the rule. Circles: {len(rows)} measured stars. +: chip centres.', color=INK2, fontsize=11)
cax = fig.add_axes([.735, .952, .22, .018]); cb = fig.colorbar(plt.cm.ScalarMappable(norm, cm), cax=cax, orientation='horizontal', ticks=[-50, 0, 50]); cb.outline.set_visible(False); cax.tick_params(length=0, labelsize=10); cax.set_xticklabels(['50 s early', '0', '50 s late'])

ax = fig.add_subplot(gs[1, :]); q = sorted((r for r in P if r['tic'] == STAR), key=lambda r: int(r['sector'])); x = np.arange(len(q)); f = lambda k: np.array([float(r[k]) for r in q])
ax.axhline(0, color='#c2c2c2', lw=1); ax.vlines(x - .14, f('error_min'), f('error_max'), color=BLUE, lw=6, zorder=2); ax.plot(x + .16, f('left_mean'), 'o', color=ORANGE, ms=8, mec='white', mew=1.2, zorder=3)
ax.set_xticks(x, [r['sector'] for r in q]); ax.set_xlabel('TESS sector'); ax.set_ylabel('TGLC time minus right time (seconds)'); ax.set_ylim(-62, 66); ax.grid(axis='y', color=GRID, lw=.8); ax.set_axisbelow(True); ax.tick_params(length=0); [ax.spines[s].set_visible(False) for s in ('top', 'right', 'left')]
ax.set_title(f'The same star, TIC {STAR}, in {len(q)} sectors', loc='left', fontsize=13.5, weight='bold', pad=30); ax.text(0, 1.035, 'Blue: as published, first to last exposure of the sector. Orange: after the repair. Reference: TESS-SPOC times.', transform=ax.transAxes, color=INK2, fontsize=11)
fig.savefig(sys.argv[1] + '.png'); im = Image.open(sys.argv[1] + '.png').convert('RGB'); im.save(sys.argv[1], 'WEBP', quality=86, method=6); os.remove(sys.argv[1] + '.png'); print(im.size, os.path.getsize(sys.argv[1]) // 1000, 'kB')
