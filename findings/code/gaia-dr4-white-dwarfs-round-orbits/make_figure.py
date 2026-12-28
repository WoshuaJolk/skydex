"""Draws the figure from the attached tables. Run: uv run --with numpy,matplotlib,pillow python make_figure.py OUT.webp"""
import io, sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
from verify import R, S, L, e, w, STEPS, fit, sizes, share, boot, ignoring, planted_shares

INK, SOFT, GRID, BAR = '#191919', '#666666', '#e4e4e4', '#d3d6db'
COL = dict(first='#257de0', second='#f47230', blind='#00b894', positions='#666666'); MARK = dict(first='o', second='s', blind='^', positions='D')
NAME = dict(first='First analysis (light)', second='Second analysis (light)', blind='Blind analysis (light)', positions='Positions, no light used')
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11, 'text.color': INK, 'axes.labelcolor': INK, 'xtick.color': INK, 'ytick.color': SOFT})
fig, ((a, b), (c, d)) = plt.subplots(2, 2, figsize=(11.5, 9.2), gridspec_kw=dict(wspace=.2, hspace=.42, left=.065, right=.985, top=.945, bottom=.065))
def point(ax, n, X, v, s, first):
    ax.plot([X, X], [100 * max(v - s, 0), 100 * min(v + s, 1)], color=COL[n], lw=2, zorder=2); pos = n == 'positions'
    ax.plot(X, 100 * v, MARK[n], ms=8 if pos else 9, mfc='white' if pos else COL[n], mec=COL[n] if pos else 'white', mew=1.5 if pos else 1, zorder=3, clip_on=False, label=NAME[n] if first else None)

# share against the size of the star, corrected
for k, n in enumerate(L):
    v, s, _ = sizes(n)
    for j in range(4): point(a, n, j + (.3 if j == 3 else 0) + .18 * (k - 1.5), v[j], s[j], j == 0)
a.plot([2.65, 2.65], [0, 70], color=GRID, lw=1); a.set_xticks([0, 1, 2, 3.3], ['0.6-1.05', '1.05-1.2', '1.2-2', 'all sizes']); a.set_xlim(-.5, 3.8); a.set_ylim(0, 100); a.set_xlabel('Radius of the star (Suns)'); a.set_ylabel('Partners without light (%)')
a.legend(frameon=False, fontsize=10, loc='upper right', handletextpad=.2, borderaxespad=0); a.set_title('Round orbits: corrected share', loc='left', fontsize=12, weight='bold', pad=10)

# planted test of the first analysis
flat = planted_shares('first'); x = range(3)
b.plot(x, 100 * ignoring('first')[:3], 'o-', color=COL['first'], lw=2, ms=9, mec='white', zorder=3); b.plot(x, 100 * flat[0][:3], 'o--', color=INK, lw=2, ms=7, mec='white', zorder=3); b.plot(x, 100 * flat[2][:3], '-', color=SOFT, lw=1.5, zorder=2)
b.text(1.1, 40, 'real stars, not corrected', fontsize=10, ha='right', va='top'); b.text(1.08, 73, 'planted pairs, 60% dark at\nevery size, not corrected', fontsize=10, va='bottom'); b.text(2.45, 61.5, 'same pairs, corrected', fontsize=10, color=SOFT, ha='right', va='bottom')
b.set_xticks(x, ['0.6-1.05', '1.05-1.2', '1.2-2']); b.set_xlim(-.5, 2.5); b.set_ylim(0, 100); b.set_xlabel('Radius of the star (Suns)'); b.set_ylabel('Partners without light (%)')
b.set_title('Why a correction is needed (first analysis)', loc='left', fontsize=12, weight='bold', pad=10)

# share against roundness, corrected
for k, n in enumerate(L):
    for j, (lo, hi) in enumerate(STEPS): v, s, _ = share(n, w & (e >= lo) & (e < hi)); point(c, n, j + .18 * (k - 1.5), v, s, j == 0)
u = S['C_lnLR_light'][(S['period_d'] >= 16) & (S['partner_min_mass'] < .75)]; u = u[np.isfinite(u)]; point(c, 'blind', 4 + .09, fit(u), boot(lambda i: fit(u[i]), len(u), 50), False)       # light only: stretched pairs are the comparison of everything else
c.set_xticks(range(5), ['0-0.02', '0.02-0.05', '0.05-0.1', '0.1-0.15', 'above 0.15']); c.set_xlim(-.5, 4.5); c.set_ylim(0, 100); c.tick_params(axis='x', pad=9); c.set_xlabel('Eccentricity (0 = round)'); c.set_ylabel('Partners without light (%)')
c.legend(frameon=False, fontsize=10, loc='upper right', handletextpad=.2, borderaxespad=0); c.set_title('They sit on round orbits', loc='left', fontsize=12, weight='bold', pad=10)

# orbit on the sky against orbit from velocities
g = (R['orbit_ratio_error'] < .08) & (e < .1); bins = np.arange(.35, 1.41, .05); mid = (bins[1:] + bins[:-1]) / 2
x, y = R['orbit_ratio'][g & (R['A_p_dark'] > .8)], R['orbit_ratio'][g & (R['A_p_dark'] < .2)]; h = lambda v: np.histogram(v, bins)[0] / len(v) * 100
d.bar(mid, h(x), .046, color=BAR, zorder=2); d.plot(mid, h(y), color=INK, lw=2, ls=(0, (4, 2)), zorder=3); top = h(x).max()
d.axvline(1, color=SOFT, lw=1.2, zorder=1); d.set_ylim(0, top * 1.2); d.text(1.015, top * 1.12, 'partner gives no light', fontsize=10, color=SOFT)
d.text(.37, top * .9, f'grey bars: {len(x)} round pairs\nwithout extra light', fontsize=10); d.text(.37, top * .64, f'dashed: {len(y)} round pairs\nwith extra light', fontsize=10)
d.set_xlabel('Size of the orbit on the sky / size from velocities'); d.set_ylabel('Share of each group (%)'); d.set_title('The test from positions', loc='left', fontsize=12, weight='bold', pad=10)
print('outside the axis', (x < .35).sum() + (x > 1.4).sum(), (y < .35).sum() + (y > 1.4).sum())
for ax in (a, b, c, d):
    ax.grid(axis='y', color=GRID, lw=.8); ax.set_axisbelow(True); ax.tick_params(length=0)
    for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
    ax.spines['bottom'].set_color('#bdbdbd')
f = io.BytesIO(); fig.savefig(f, dpi=140); im = Image.open(f).convert('RGB'); im.save(sys.argv[1], quality=86, method=6); print(im.size)
