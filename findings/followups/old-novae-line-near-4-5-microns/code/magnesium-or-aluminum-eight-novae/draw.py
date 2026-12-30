"""Draws the picture of this follow-up from novae.csv (needs matplotlib and pillow): python3 draw.py OUT.webp"""
import csv
import io
import os
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, LINE, BLUE = '#1f2328', '#5b6470', '#8a919b', '#257de0'
ATOMS = [(4.4794, 'aluminum', 'right'), (4.4859, 'magnesium', 'left'), (4.4983, 'carbon', 'center')]
ALL = (4.4841, 0.0011)                                  # all eight together, from recount.py

novae = [r for r in csv.DictReader(open(os.path.join(HERE, 'novae.csv'), encoding='utf-8')) if r['counts'] == 'yes']
novae.sort(key=lambda r: float(r['middle_micrometers']))
plt.rcParams.update({'font.family': ['Helvetica', 'Arial', 'DejaVu Sans'], 'font.size': 23})
fig, ax = plt.subplots(figsize=(7.6, 8.2), dpi=100)
fig.subplots_adjust(left=.205, right=.955, top=.79, bottom=.125)
top = len(novae)
for x, name, side in ATOMS:
    ax.plot([x, x], [-1.0, top + .35], color=LINE, lw=2, ls=(0, (4, 3)), zorder=1)
    ax.text(x + {'right': .0008, 'left': -.0008, 'center': 0}[side], top + .5, name, ha=side, va='bottom', color=INK, fontsize=23)
for i, r in enumerate(novae):
    y, m, e = top - i, float(r['middle_micrometers']), float(r['error'])
    ax.plot([m - e, m + e], [y, y], color=INK, lw=2.6, solid_capstyle='round', zorder=3)
    ax.plot(m, y, 'o', ms=12, color=INK, mec='white', mew=2, zorder=4)
    ax.text(4.4757, y, r['nova'], ha='right', va='center', color=SOFT, fontsize=20.5, clip_on=False)
m, e = ALL
ax.plot([m - e, m + e], [-.25, -.25], color=BLUE, lw=5, solid_capstyle='round', zorder=3)
ax.plot(m, -.25, 'D', ms=17, color=BLUE, mec='white', mew=2, zorder=4)
ax.text(4.4757, -.25, 'all eight', ha='right', va='center', color=INK, fontsize=22, fontweight='bold', clip_on=False)
ax.text(4.4872, -.25, "nearer to magnesium,\nbut we can't tell yet", ha='left', va='center', color=INK, fontsize=21, linespacing=1.1)
ax.set_xlim(4.4760, 4.5002)
ax.set_ylim(-1.0, top + .4)
ax.set_yticks([])
ax.set_xticks([4.48, 4.485, 4.49, 4.495, 4.50])
ax.set_xticklabels(['4.480', '4.485', '4.490', '4.495', '4.500'])
ax.tick_params(axis='x', length=0, labelsize=20, colors=SOFT, pad=8)
for side in ('left', 'right', 'top'):
    ax.spines[side].set_visible(False)
ax.spines['bottom'].set_color('#cfd4da')
ax.set_xlabel('color of the light, in micrometers', color=INK, fontsize=21, labelpad=8)
fig.text(.025, .972, 'Which atom glows in old novae?', fontsize=29, fontweight='bold', color=INK, va='top')
fig.text(.025, .915, 'Dots: eight novae. Bars: how sure each is.', fontsize=21, color=SOFT, va='top')
buffer = io.BytesIO()
fig.savefig(buffer, facecolor='white')
Image.open(buffer).convert('RGB').save(sys.argv[1], quality=88, method=6)
