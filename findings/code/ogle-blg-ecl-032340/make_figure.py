"""Draws the figure from ogle_I.dat, decam_nights.csv and pictures.csv (three DECam z cut-outs, north up, east left). Needs numpy, matplotlib, pillow."""
import csv, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from dip_lengths import *
INK, SEC, BLUE, ORANGE, AQUA = '#191919', '#666666', '#257de0', '#f47230', '#00b894'
plt.rcParams.update({'font.size': 10, 'font.family': 'DejaVu Sans', 'text.color': INK, 'axes.edgecolor': '#bbbbbb', 'axes.labelcolor': SEC, 'xtick.color': SEC, 'ytick.color': SEC, 'axes.spines.top': False, 'axes.spines.right': False})
fig = plt.figure(figsize=(8, 9.3), facecolor='white'); gs = fig.add_gridspec(3, 3, height_ratios=(2.05, 2.9, 2.5), hspace=.27, wspace=.06, left=.095, right=.98, top=.965, bottom=.04)
pic = {}
for row in csv.reader(l for l in open('pictures.csv') if l[0] != '#'): pic.setdefault(row[0], []).append([int(v) / 1000 for v in row[2:]])
for i, (label, image) in enumerate(pic.items()):
    ax = fig.add_subplot(gs[0, i]); ax.imshow(image, origin='lower', extent=(3.45, -2.65, -2.45, 2.65), cmap='gray_r', vmin=-.05, vmax=1.5, interpolation='bilinear'); ax.set_xlim(3.4, -2.6); ax.set_ylim(-2.4, 2.6); ax.set_xticks([]); ax.set_yticks([])
    ax.set_title(label, fontsize=10, color=INK); ax.plot([0, 0], [-1.75, -.95], color=ORANGE, lw=2); ax.text(0, -2.2, 'the star', ha='center', fontsize=9)
    if i == 0: ax.text(1.3, -1.2, 'neighbour', ha='center', fontsize=9, color=SEC); ax.plot([2.9, 1.9], [2.2, 2.2], color=INK, lw=2); ax.text(2.4, 1.72, '1 arcsec', ha='center', fontsize=8.5)
t, F = ogle(); yr = np.floor(year(t)).astype(int); f, _, _ = relative(t, F + .16, yr); d = phase(t) * P
ax = fig.add_subplot(gs[1, :])
for a, b, c, m, lab in ((2010, 2011, BLUE, 'o', '2010 and 2011'), (2017, 2017, ORANGE, 's', '2017')):
    k = (yr >= a) & (yr <= b); ax.plot(d[k], f[k], m, ms=5.5, color=c, mec='white', mew=.6, label='%s (%d images)' % (lab, k.sum()))
ax.axhline(.5, color='#bbbbbb', lw=1, zorder=0); ax.text(-32, .52, 'half light', fontsize=9, color=SEC); ax.set_xlim(-32.5, 32.5); ax.set_ylim(0, 1.32); ax.set_xlabel("Days from OGLE's time of minimum (several cycles on top of each other)"); ax.set_ylabel('Light (1 = outside the dip)'); ax.legend(frameon=False, loc='lower left', labelcolor=INK, fontsize=9.5)
ax = fig.add_subplot(gs[2, :]); R = [r for r in dips(t, f) if max(r[3], r[5]) <= 7]
er = lambda r: np.hypot(np.hypot(r[3], r[5]) / 12 ** .5, .5)
ax.errorbar([r[1] for r in R], [r[6] for r in R], yerr=[er(r) for r in R], fmt='o', ms=7, color=BLUE, mec='white', mew=.8, elinewidth=1.4, label='OGLE')
q = [r for r in csv.DictReader(open('decam_nights.csv')) if r['program'] == '4' and r['band'] == 'z']; tz, sz = (np.array([float(r[k]) for r in q]) for k in ('jd', 'star')); g, _, _ = relative(tz, sz, np.zeros(len(tz))); D = [r for r in dips(tz, g) if max(r[3], r[5]) <= 7.5]
ax.errorbar([r[1] + .06 for r in D], [r[6] for r in D], yerr=[er(r) for r in D], fmt='D', ms=7, color=AQUA, mec='white', mew=.8, elinewidth=1.4, label='DECam')
ax.set_ylim(0, 31); ax.set_xlim(2009.8, 2025.8); ax.set_xticks(range(2010, 2026, 2)); ax.grid(axis='y', color='#ececec', lw=1); ax.set_axisbelow(True); ax.set_ylabel('Length of the dip, days'); ax.legend(frameon=False, loc='lower right', labelcolor=INK, fontsize=9.5)
fig.savefig('figure.png', dpi=130); from PIL import Image; Image.open('figure.png').convert('RGB').save(sys.argv[1] if len(sys.argv) > 1 else 'figure.webp', quality=86, method=6)
