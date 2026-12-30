"""Draws the DESI spectrum with its three wide lines. Needs numpy, matplotlib and Pillow. Run: python3 figure.py OUT.webp"""
import csv, os, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
w, f, e = np.array([[float(r[k]) for k in ('wavelength_A', 'flux', 'error')] for r in csv.DictReader(open(os.path.join(HERE, 'spectrum.csv')))]).T
n = len(w) // 8
cut = lambda a: a[:n * 8].reshape(n, 8)
W, V = cut(w).mean(1), (cut(f) / cut(e) ** 2).sum(1) / (1 / cut(e) ** 2).sum(1)
ink, soft, blue, orange = '#1f1f1d', '#6b6a66', '#2a78d6', '#c2571a'
plt.rcParams.update({'font.size': 15, 'font.family': 'DejaVu Sans', 'text.color': ink, 'axes.labelcolor': ink, 'xtick.color': soft, 'ytick.color': soft})
fig, ax = plt.subplots(figsize=(11, 5.6), dpi=100)
ax.plot(W, V, color=blue, lw=1.5)
for name, x, top in (('Carbon (C IV)', 4315.0, 20.7), ('Carbon (C III])', 5308.7, 12.8), ('Magnesium (Mg II)', 7791.1, 9.7)):
    ax.plot([x, x], [top, top + 1.2], color=orange, lw=2.5)
    ax.text(x, top + 1.5, '%s\n%s Å' % (name, format(x, ',.0f')), ha='center', va='bottom', linespacing=1.25)
for x, y, dx, ha in ((3928, 5.9, 90, 'left'), (7093, 3.3, 110, 'left')):
    ax.text(x + dx, y, 'gas in front', color=soft, fontsize=13, ha=ha, va='center')
ax.set_xlim(3600, 9824)
ax.set_ylim(0, 25.5)
ax.set_xlabel('Wavelength (Å), from violet to infrared')
ax.set_ylabel('Brightness')
ax.set_xticks(range(4000, 9001, 1000), ['4,000', '5,000', '6,000', '7,000', '8,000', '9,000'])
ax.grid(axis='y', color='#e6e5e1', lw=1)
ax.set_axisbelow(True)
for s in ('top', 'right', 'left'):
    ax.spines[s].set_visible(False)
ax.spines['bottom'].set_color('#b5b4ae')
ax.tick_params(length=0)
fig.tight_layout()
fig.canvas.draw()
Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[..., :3]).save(sys.argv[1], quality=88, method=6)
