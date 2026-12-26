"""Draws the figure from stamps.csv and dates.csv, and the three small pictures. usage: uv run --with numpy,scipy,matplotlib,pillow python make_figure.py OUTPUT_FOLDER"""
import csv, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter
from PIL import Image
OUT = sys.argv[1]; INK, SOFT, GRID, BLUE, ORANGE = '#191919', '#666666', '#e4e4e4', '#257de0', '#f47230'
R = list(csv.reader(open('stamps.csv'))); x = np.array(R[0][2:], float); S = {}; Y = {}
for r in R[1:]: S.setdefault(r[0], []).append([float(v) if v else np.nan for v in r[2:]]); Y.setdefault(r[0], []).append(float(r[1]))
off = {r['night']: (float(r['east_arcsec']), float(r['north_arcsec'])) for r in csv.DictReader(open('offsets_2015.csv'))}
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11, 'text.color': INK, 'axes.labelcolor': INK, 'xtick.color': SOFT, 'ytick.color': SOFT})
fig = plt.figure(figsize=(10, 9.2), facecolor='white'); g = fig.add_gridspec(2, 3, height_ratios=[1, 1.15], hspace=.34, wspace=.06, left=.085, right=.975, top=.9, bottom=.105)
fig.text(.085, .965, 'The faint source keeps its place beside asteroid (236777) on three nights', fontsize=13, weight='bold')
for k, n in enumerate(S):
    im = np.array(S[n]); z = gaussian_filter(np.nan_to_num(im), 1.2); s = 1.4826*np.median(np.abs(z)); a = fig.add_subplot(g[0, k]); a.imshow(z, origin='lower', extent=(x[0], x[-1], Y[n][0], Y[n][-1]), cmap='gray', vmin=-3*s, vmax=9*s); a.set_xlim(20, -20); a.set_ylim(-20, 20); a.set_xticks([]); a.set_yticks([])
    e, d = off[n]; h = dict(color=ORANGE, lw=2); a.plot([e + 2, e + 5], [d, d], **h); a.plot([e, e], [d + 2, d + 5], **h); a.set_title(f'{n} April 2015', fontsize=11, color=INK, pad=5)
    if k == 0: a.plot([17, 7], [-17, -17], color='white', lw=2); a.text(12, -15.8, '10 arcsec', color='white', ha='center', fontsize=10); a.text(-18.5, -18, 'north up, east left', color='white', ha='right', fontsize=9)
    a.text(0, -4.6, '(236777)', color='white', ha='center', fontsize=10)
    Image.fromarray(np.uint8(np.clip((z - (-3*s))/(12*s), 0, 1)[::-1]*255)).resize((612, 612), Image.LANCZOS).save(f'{OUT}/april{n}.webp', quality=82)
D = {}
for r in csv.DictReader(open('dates.csv')):
    if not r['note']: D.setdefault(r['date'][:4], {})[r['weights'].split()[0]] = (float(r['decimal_year']), float(r['chi2_increase_over_free_orbit']), float(r['relative_speed_m_s']))   # the 2015 passage came after the images: not a parting date
a = fig.add_subplot(g[1, :]); a.set_title('When could the two have been at the same place? One chance per 4.6-year orbit', loc='left', fontsize=13, weight='bold', color=INK, pad=12)
P = [(v['standard'][0], v['standard'][1], min(q[1] for q in v.values()), max(q[1] for q in v.values()), v['standard'][2]) for y, v in sorted(D.items()) if 'standard' in v and v['standard'][0] > 1945]
for y, c, lo, hi, v in P: a.plot([y, y], [lo, min(hi, 22.6)], color=BLUE, lw=2, alpha=.35, solid_capstyle='butt'); a.text(y, 24.1, '%.2f' % v, color=INK, fontsize=9.5, ha='center', va='center')
a.text(1945.4, 24.1, 'm/s', color=INK, fontsize=9.5, ha='right', va='center'); a.axvspan(2015.3, 2021, color='#f3f3f3', lw=0, zorder=0); a.text(2018.2, 17.2, 'already seen apart', color=SOFT, fontsize=9.5, ha='center', va='center', rotation=90)
a.plot([p[0] for p in P], [p[1] for p in P], 'o', color=BLUE, ms=9, mec='white', mew=2, zorder=3)
for lim, t in ((2.3, '68%'), (6., '95%'), (11.6, '99.7%')): a.axhline(lim, color=SOFT, lw=1, ls=(0, (4, 3)), zorder=1); a.text(2020.8, lim - .15, t + ' limit', color=SOFT, fontsize=10, ha='right', va='bottom')
a.set_ylim(25, -.9); a.set_yticks(range(0, 21, 5)); a.set_xlim(1946, 2021); a.set_ylabel('misfit added (chi-squared)\nbetter fit upwards'); a.set_xlabel('year of the shared position (numbers above the axis: speed at which they would have parted)'); a.spines[['top', 'right']].set_visible(False); a.spines[['left', 'bottom']].set_color(GRID); a.tick_params(length=0)
a.plot([], [], 'o', color=BLUE, ms=9, label='standard errors'); a.plot([], [], color=BLUE, lw=2, alpha=.35, label='range for smaller and larger errors on the 2025 positions'); a.legend(loc='upper center', frameon=False, fontsize=10, ncol=2, bbox_to_anchor=(.5, -.13))
fig.savefig(OUT + '/figure.png', dpi=110); Image.open(OUT + '/figure.png').convert('RGB').save(OUT + '/figure.webp', quality=84, method=6); import os; os.remove(OUT + '/figure.png')
