"""Draws the figure from the tables and stamps.json: python make_figure.py [output] (needs numpy, pandas, matplotlib, pillow)"""
import json, os, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from check_numbers import H, B, Y10, HERE, mag, aug2021, level_r, ground, epoch, direct
INK, SEC, GRID = '#191919', '#666666', '#e7e7e7'; C = {'F555W': '#257de0', 'F814W': '#f47230', 'r': '#00b894', 'z': '#8757d6'}
plt.rcParams.update({'font.size': 12, 'text.color': INK, 'axes.labelcolor': SEC, 'xtick.color': SEC, 'ytick.color': SEC, 'axes.edgecolor': GRID})
S = json.load(open(f'{HERE}/stamps.json')); h = S['pixel_arcsec'] * 45.5
fig = plt.figure(figsize=(10, 15.6)); top = fig.add_gridspec(2, 3, left=.08, right=.98, top=.97, bottom=.575, hspace=.03, wspace=.04); mid = fig.add_gridspec(1, 3, left=.08, right=.98, top=.545, bottom=.345, wspace=.04); low = fig.add_gridspec(1, 1, left=.08, right=.98, top=.32, bottom=.03)
for k, s in enumerate(S['stamps']):
    a = fig.add_subplot(top[k // 3, k % 3]); a.imshow(np.array(s['image']) * S['unit'], origin='lower', cmap='gray_r', vmin=-.6, vmax=9, extent=[h, -h, -h, h])
    for x, y in (([.55, .24], [0, 0]), ([0, 0], [.24, .55])): a.plot(x, y, color='#d03b3b', lw=2)
    a.set_xticks([]); a.set_yticks([])
    if k < 3: a.set_title(s['epoch'], fontsize=13)
    if k % 3 == 0: a.set_ylabel(f"Hubble {s['filter']}", fontsize=12)
    if k == 0: a.plot([1.65, .65], [-1.6, -1.6], color=INK, lw=2); a.text(1.15, -1.52, '1 arcsec', ha='center', fontsize=10)
G = json.load(open(f'{HERE}/ground_stamps.json'))
for k, s in enumerate(G['stamps']):
    a = fig.add_subplot(mid[0, k]); a.imshow(np.array(s['image']) * G['unit_microJy'], origin='lower', cmap='gray_r', vmin=-.006, vmax=.03, extent=[-6.1, 6.1, -6.1, 6.1]); a.set_xlim(6.1, -6.1)
    for x, y in (([1.9, .9], [0, 0]), ([0, 0], [.9, 1.9])): a.plot(x, y, color='#d03b3b', lw=2)
    a.set_xticks([]); a.set_yticks([]); a.set_title(s['label'], fontsize=13)
    if k == 0: a.set_ylabel('ground minus Hubble 2025', fontsize=12); a.plot([5.5, 3.5], [-5.4, -5.4], color=INK, lw=2); a.text(4.5, -5.1, '2 arcsec', ha='center', fontsize=10)
a = fig.add_subplot(low[0, 0])
a.axvspan(2021 + 216 / 365, 2022 + 350 / 365, color='#f0efec', zorder=0); a.text(2022.28, 26.95, 'most of the\nr light lost', ha='center', va='center', color=SEC, fontsize=10.5)
for f, mk in (('F814W', 's'), ('F555W', 'o')):
    q = H[(H['filter'] == f) & ((f == 'F814W') | (H.year < 2025))]; q = q.groupby((q.year * 2).round() / 2).agg(t=('year', 'mean'), v=('flux1_microJy', 'mean'))
    y10 = Y10[Y10['filter'] == f].iloc[0]; m10 = mag(y10.flux_microJy); a.errorbar([2010.56], [m10], [[m10 - mag(y10.flux_microJy + y10.error_microJy)], [mag(y10.flux_microJy - y10.error_microJy) - m10]], fmt='none', color=C[f], lw=1.8, zorder=2)
    big = f == 'F814W'; a.plot(np.r_[q.t, 2010.56], np.r_[mag(q.v), m10], mk, ms=12.5 if big else 7.5, color='white' if big else C[f], mec=C[f] if big else 'white', mew=2.4 if big else .8, zorder=3 + (not big), label=f'Hubble {f}')
def limit(x, m, c): a.plot([x - .28, x + .28], [m, m], color=c, lw=2.2, zorder=4); a.annotate('', xy=(x, m + .55), xytext=(x, m), arrowprops=dict(arrowstyle='-|>', color=c, lw=2), zorder=4)
r = B[B['filter'] == 'F555W'].iloc[0]; limit(2025.82, mag((r.iloc[2] + 1.64 * r.iloc[4]) / r.iloc[6]), C['F555W'])
v = np.array([mag(aug2021(m)[0]) for m in (1, 2, 3)] + [mag(direct('r', '2021-08-05')[0])]); y = np.median(v); a.errorbar([2021.59], [y], [[y - v.min()], [v.max() - y]], fmt='D', ms=9, color=C['r'], mec='white', mew=1, lw=2, zorder=5, label='CFHT and DECam r')
up = []
for m in (2, 3): d, e = ground('r', '2022-12-16', '2014-18', m); up.append(level_r(m) + d + 2 * e)
q = direct('r', '2022-12-16'); up.append(q[0] + 2 * q[1]); limit(2022.96, mag(max(up)), C['r'])
for x, k in ((2016.5, '2014-18'), (2022.66, '2022-08-29'), (2022.96, '2022-12-16'), (2023.67, '2023')): q = direct('z', k); a.errorbar([x], [mag(q[0])], [[mag(q[0]) - mag(q[0] + q[1])], [mag(q[0] - q[1]) - mag(q[0])]], xerr=[[2.1], [2.3]] if k == '2014-18' else None, fmt='^', ms=8.5, color=C['z'], mec='white', mew=.8, lw=1.6, zorder=4, label='DECam z' if k == '2023' else None)
a.text(2021.2, y, 'r, Aug 2021', ha='right', va='center', fontsize=11); a.text(2023.35, mag(max(up)) + .3, 'r, Dec 2022', va='center', fontsize=11); a.text(2023.3, 22.68, 'z, 2022 to 2023', va='center', fontsize=11); a.text(2025.4, 24.72, 'F814W', ha='right', va='center', fontsize=11); a.text(2025.4, 26.33, 'F555W', ha='right', va='center', fontsize=11)
a.set_ylim(27.3, 21.9); a.set_xlim(2005, 2026.6); a.set_xticks(range(2006, 2027, 4)); a.grid(axis='y', color=GRID, lw=.8); a.set_axisbelow(True); [a.spines[s].set_visible(False) for s in ('top', 'right', 'left')]; a.tick_params(length=0); a.set_ylabel('AB magnitude (fainter downwards)'); a.legend(frameon=False, loc='lower left', labelcolor=INK, fontsize=11)
out = sys.argv[1] if len(sys.argv) > 1 else 'figure.png'; fig.savefig('_t.png', dpi=110, bbox_inches='tight', facecolor='white')
from PIL import Image
Image.open('_t.png').convert('RGB').save(out, quality=82, method=6) if out.endswith('.webp') else os.replace('_t.png', out)
if os.path.exists('_t.png'): os.remove('_t.png')
