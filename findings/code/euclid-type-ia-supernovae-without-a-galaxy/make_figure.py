"""Draws the figure of the entry from the tables beside this file. Needs numpy, pandas, matplotlib, pillow.
usage: python make_figure.py OUTPUT.webp"""
import sys
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

INK, INK2, BLUE, ORANGE = '#191919', '#666666', '#257de0', '#f47230'
plt.rcParams.update({'font.size': 11, 'font.family': 'DejaVu Sans', 'axes.edgecolor': INK2, 'axes.labelcolor': INK2,
                     'xtick.color': INK2, 'ytick.color': INK2, 'text.color': INK})
s = pd.read_csv('stamps.csv')
e = pd.read_csv('empty_places.csv').set_index('name')
t = pd.read_csv('supernovae.csv').set_index('name')
fig = plt.figure(figsize=(12, 10.6))

fig.text(.075, .978, 'Four places where we see no galaxy', fontsize=13, weight='bold')
fig.text(.075, .958, 'each picture is 12 arcsec wide, north up, east left; the circle (1 arcsec radius) marks the supernova', fontsize=10.5, color=INK2)
order = ['2017iyk', '2021aaga', '2016itl', '2023grm']
for i, n in enumerate(order):
    for k, lab in enumerate(('Euclid', 'ground')):
        q = s[(s.name == n) & (s.picture == lab)].sort_values('row_from_south')
        im = np.array([[int(v) for v in r.split()] for r in q.pixels_west_is_right]) / 10  # in units of the noise
        w = q.pixel_arcsec.iloc[0] * im.shape[0] / 2
        ax = fig.add_axes([.075 + i * .2303, .684 - k * .2445, .2143, .2143 * 12 / 10.6])
        ax.imshow(im, origin='lower', cmap='gray_r', vmin=-2, vmax=8, extent=[-w, w, -w, w], interpolation='nearest')
        ax.add_patch(plt.Circle((0, 0), 1, fill=False, color=ORANGE, lw=1.6))
        ax.set(xticks=[], yticks=[], xlim=(-6, 6), ylim=(-6, 6))
        if k == 0:
            ax.set_title(f'SN {n}', fontsize=11, pad=4)
        if k == 0 and n == '2016itl':
            ax.annotate('possible\nhost', (-.1, 1.7), (-3.4, 2.9), fontsize=10.5, ha='center', color='#b8430b', bbox=dict(fc='white', ec='none', pad=1.5), arrowprops=dict(arrowstyle='-', color='#b8430b', lw=1.2))
        if i == 0:
            ax.set_ylabel('Euclid' if k == 0 else 'from the ground\n(red light)', fontsize=10.5)

fig.text(.98, .424, 'Euclid: ESA Euclid/Euclid Consortium/NASA/DR1-2026, CC BY-NC 3.0 IGO.  Ground: Legacy Surveys / D. Lang (Perimeter Institute), CC BY 4.0', fontsize=8.5, color=INK2, ha='right')
fig.text(.075, .387, 'Only one catalogue host is fainter than magnitude 23', fontsize=13, weight='bold')
h = t.brightest_IE_mag.dropna()
fig.text(.075, .368, f'{len(h)} supernovae with a catalogue galaxy within 4 light radii ({len(t) - len(h)} more have none)', fontsize=10.5, color=INK2)
ax = fig.add_axes([.075, .060, .905, .287])
b = np.arange(11.5, 28.6, .5)
d = t.picture_check == 'possible host'
ax.hist(h[~d.reindex(h.index)], b, color=BLUE, rwidth=.9)
ax.hist(h[d.reindex(h.index)], b, color=ORANGE, rwidth=.9)
top = ax.get_ylim()[1]
lo, hi = e.ground_r_limit.min(), e.ground_r_limit.max()
for (x0, x1), y, lab in (((lo, hi), .60, 'ground limit,\nfour places'), ((e.point_source_limit_IE.min(), e.point_source_limit_IE.max()), .60, 'Euclid limit,\nfour places')):
    ax.plot([x0, x1], [top * y] * 2, color=INK2, lw=5, solid_capstyle='butt')
    ax.text((x0 + x1) / 2, top * (y + .05), lab, ha='center', va='bottom', fontsize=10, color=INK2)
f = h[~d.reindex(h.index)]
ax.annotate(f'next faintest:\nSN {f.idxmax()}, {f.max():.1f}', (f.max(), 1.3), (22.0, top * .27), fontsize=10, ha='center', arrowprops=dict(arrowstyle='-', color=INK2, lw=.8))
ax.annotate('possible host\nof SN 2017hef', (h[d.reindex(h.index)].iloc[0], 1.3), (26.6, top * .20), fontsize=10, ha='center', arrowprops=dict(arrowstyle='-', color=INK2, lw=.8))
ax.set(xlim=(11.5, 28.5), xlabel="Euclid magnitude of the brightest such galaxy (fainter to the right); ground limits are in red light", ylabel='supernovae')
ax.spines[['top', 'right']].set_visible(False)
fig.savefig('figure.png', dpi=110, facecolor='white')
from PIL import Image
for quality in range(86, 30, -4):
    Image.open('figure.png').convert('RGB').save(sys.argv[1], quality=quality, method=6)
    import os
    if os.path.getsize(sys.argv[1]) < 145_000:
        break
os.remove('figure.png')
print(quality, os.path.getsize(sys.argv[1]))
