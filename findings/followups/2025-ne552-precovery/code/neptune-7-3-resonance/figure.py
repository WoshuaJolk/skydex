"""Draws the figure from curves.csv and curves_long.csv."""
import csv, json
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
B = json.load(open('body.json')); R = list(csv.DictReader(open('curves.csv'))); C = lambda k: np.array([float(r[k]) for r in R]); T = C('myr')
plt.rcParams.update({'font.size': 11, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#8a8984', 'text.color': '#0b0b0b', 'axes.labelcolor': '#0b0b0b', 'xtick.color': '#52514e', 'ytick.color': '#52514e', 'savefig.facecolor': '#fcfcfb', 'axes.facecolor': '#fcfcfb'})
f, (a, b) = plt.subplots(2, 1, figsize=(8, 6.6), height_ratios=(1.35, 1), layout='constrained')
a.plot(T, C('angle_massless_deg'), '.', ms=1.4, color='#b5b4a8', label='the same orbit if Neptune had no mass'); a.plot(T, C('angle_deg'), '.', ms=1.8, color='#2a78d6', label='best orbit')
a.set(xlim=(0, 10), ylim=(0, 360), yticks=range(0, 361, 90), ylabel=f"{B['p']}:{B['q']} resonant angle (degrees)", xlabel='million years from now')
a.legend(loc='lower left', bbox_to_anchor=(0, 1), ncols=2, frameon=False, markerscale=6, borderaxespad=0, handletextpad=.2)
if B.get('long_copies'):
    L = np.array([[float(v) for v in r] for r in list(csv.reader(open('curves_long.csv')))[1:]]); n = (L.shape[1]-1)//2; b.plot(L[:, 0], L[:, 1:n+1], color='#2a78d6', lw=.8, alpha=.55)
    b.set(xlim=(0, 100), ylabel='semi-major axis (au)', xlabel='million years from now'); b.set_title(f'size of {n} possible orbits: a line that leaves the band has lost the lock', fontsize=11, loc='left')
else:
    b.fill_between(T, C('q_low_au'), C('q_high_au'), color='#2a78d6', alpha=.25, lw=0); b.plot(T, C('q_au'), color='#2a78d6', lw=1.6); lo, hi = C('q_low_au').min(), C('q_high_au').max(); m = .1*(hi-lo)
    b.set(xlim=(0, 10), ylim=(lo-m, hi+m), ylabel='perihelion distance (au)', xlabel='million years from now'); b.set_title('closest distance to the Sun: best orbit (line) and range of all 100 orbits (band)', fontsize=11, loc='left')
for x in (a, b): x.grid(axis='y', color='#e4e3dc', lw=.7); x.set_axisbelow(True)
f.savefig('figure.png', dpi=120); Image.open('figure.png').convert('RGB').save('figure.webp', quality=74, method=6)
