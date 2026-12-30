#!/usr/bin/env python3
"""Draws the figure from the tables in this folder (numpy, matplotlib, Pillow). Run: python3 make_figure.py OUT.webp"""
import io, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
import verify as V
TESS, ATLAS, ZTF, INK, GREY, GRID = '#257de0', '#f47230', '#00b894', '#191919', '#666666', '#e4e4e4'
plt.rcParams.update({'font.family': ['Helvetica Neue', 'Arial', 'DejaVu Sans'], 'font.size': 25, 'axes.edgecolor': '#bbbbbb', 'axes.linewidth': 1.2, 'text.color': INK, 'axes.labelcolor': GREY,
                     'xtick.color': GREY, 'ytick.color': GREY, 'xtick.major.size': 0, 'ytick.major.size': 0, 'axes.spines.top': False, 'axes.spines.right': False})
fig = plt.figure(figsize=(12, 19.2), dpi=100)
dots = dict(mec='white', mew=2, ls='none', zorder=5)
def head(y, a, b): fig.text(.03, y, a, fontsize=31, fontweight='bold', va='top'); fig.text(.03, y - .0225, b, fontsize=25, color=GREY, va='top')
I = V.series('tess_igrj12123.csv'); B = [V.igr_burst(*I[s], tp, b1, b2) for s, tp, b1, b2 in V.BURSTS]
images = [(float(r['btjd_utc']), float(r['difference_uJy']), float(r['error_uJy'])) for r in V.table('atlas_igrj12123.csv')]
def burst(ax, b, big):
    x = [(t - b['tp']) * 24 for t in b['T']]; y = [V.uJy(v) for v in b['V']]; k = [i for i, h in enumerate(x) if -24 <= h <= 36]
    cut = [i for i, j in zip(k, k[1:]) if x[j] - x[i] > 2]
    for part in ([k] if not cut else [[i for i in k if i <= cut[0]], [i for i in k if i > cut[0]]]):
        ax.plot([x[i] for i in part], [y[i] for i in part], color=TESS, lw=4 if big else 3, solid_joinstyle='round', solid_capstyle='round')
        ax.fill_between([x[i] for i in part], [y[i] for i in part], color=TESS, alpha=.1, lw=0)
    q = [((t + 69 / 86400 - b['tp']) * 24, f) for t, f, e in images if -24 < (t - b['tp']) * 24 < 36 and f > 0]
    ax.plot([a for a, _ in q], [f for _, f in q], 'o', color=ATLAS, ms=19 if big else 14, **dots)
    ax.axhline(0, color='#bbbbbb', lw=1.2, zorder=0); ax.set_xlim(-24, 36); ax.grid(axis='y', color=GRID, lw=1); ax.set_axisbelow(True); return q
# 1: the burst of 25 April 2023
head(.991, 'IGR J12123-5802: two telescopes, one burst', '25 April 2023, light above the usual level (µJy)')
ax = fig.add_axes([.1, .722, .87, .21]); b = B[3]; q = burst(ax, b, True); ax.set_ylim(-120, 1250); ax.set_yticks([0, 500, 1000]); ax.set_yticklabels(['0', '500', '1,000']); ax.set_xticks([-24, -12, 0, 12, 24, 36])
ax.set_xlabel('Hours from the peak', labelpad=6)
ax.text(q[-1][0] + 1.8, 985, 'ATLAS: four images in 30 minutes', va='center'); ax.text(13.2, 420, 'TESS', va='center')
ax.annotate('sudden start', xy=(-9.9, 60), xytext=(-22.5, 420), fontsize=25, color=GREY, va='center', arrowprops=dict(arrowstyle='-', color=GREY, lw=1.5, shrinkB=4))
# 2: the other four
head(.667, 'Its four other bursts, on one scale', 'Hours from the peak; light above the usual level (µJy)')
names = {0: '14 April 2019', 1: '2 April 2021', 2: '18 April 2023', 4: '24 February 2026'}
for n, i in enumerate((0, 1, 2, 4)):
    ax = fig.add_axes([.1 + .455 * (n % 2), .497 - .139 * (n // 2), .415, .116]); q = burst(ax, B[i], False); ax.set_ylim(-250, 4100); ax.set_yticks([0, 2000, 4000]); ax.set_yticklabels(['0', '2,000', '4,000'] if n % 2 == 0 else []); ax.set_xticks([-24, 0, 24])
    if n < 2: ax.set_xticklabels([])
    ax.text(35.5, 3650, names[i], ha='right', va='center')
    if i == 1: ax.text(35.5, 2950, 'start not recorded', ha='right', va='center', fontsize=22, color=GREY)
    if q: ax.text(q[-1][0] + 1.6, q[-1][1] + 520, 'ATLAS', va='center', fontsize=23)
# 3: V1323 Her
head(.31, 'V1323 Herculis: three strong outbursts', 'Magnitude (ATLAS c and o, ZTF g, r and i); days from the brightest image')
R = V.table('outbursts_v1323her.csv')
for n, o in enumerate(('Oct 2020', 'Sep 2023', 'Oct 2024')):
    ax = fig.add_axes([.1 + .3 * n, .062, .27, .183]); r = [a for a in R if a['outburst'] == o]; t0 = float(min(r, key=lambda a: float(a['mag']))['btjd_utc'])
    for s, c, m in (('ATLAS', ATLAS, 'o'), ('ZTF', ZTF, 's')):
        p = [((float(a['btjd_utc']) - t0), float(a['mag'])) for a in r if a['survey'] == s and abs(float(a['btjd_utc']) - t0) < 4.6]; ax.plot([a for a, _ in p], [a for _, a in p], m, color=c, ms=15, **dots, label=s)
    ax.axhline(15.9, color=GREY, lw=1.8, ls=(0, (6, 4)), zorder=1); ax.set_xlim(-4.6, 4.6); ax.set_ylim(19.1, 13.2); ax.set_xticks([-4, 0, 4]); ax.set_yticks([14, 16, 18]); ax.set_yticklabels(['14', '16', '18'] if n == 0 else [])
    ax.grid(axis='y', color=GRID, lw=1); ax.set_axisbelow(True); ax.text(-4.4, 13.55, {'Oct 2020': 'October 2020', 'Sep 2023': 'September 2023', 'Oct 2024': 'October 2024'}[o], va='center')
    if n == 2: ax.text(-4.4, 15.55, 'VSX maximum: 15.9', va='center', fontsize=22, color=GREY)
h = [plt.Line2D([], [], marker='o', color=ATLAS, ms=15, **dots), plt.Line2D([], [], marker='s', color=ZTF, ms=15, **dots)]
fig.legend(h, ['ATLAS', 'ZTF'], loc='lower center', bbox_to_anchor=(.535, .0), ncol=2, frameon=False, handletextpad=.2, columnspacing=1.5)
f = io.BytesIO(); fig.savefig(f, format='png', facecolor='white'); im = Image.open(f).convert('RGB'); im.save(sys.argv[1], quality=80, method=6); print(im.size)
