"""Draws the figure from the attached tables. uv run --with numpy,pandas,scipy,matplotlib,pillow python make_figure.py out.webp"""
import glob, io, os, sys
import numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.stats import beta
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda k: pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{H}/{k}'))]); N, S, F = rd('north_*.csv'), rd('south_*.csv'), rd('freezing.csv')
INK, SOFT, GRID = '#191919', '#666666', '#e4e4e4'; BLUE, ORANGE, AQUA = '#257de0', '#f47230', '#00b894'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 12, 'text.color': INK, 'axes.labelcolor': SOFT, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.edgecolor': '#bbbbbb'})
def pts(d, w, E):
    o = []
    for a, b in zip(E[:-1], E[1:]):
        s = d[(d.age >= a) & (d.age < b)]; k, n = s[w].sum(), len(s); o.append((np.sqrt(a*b), 100*k/n, 100*(beta.ppf(.16, k, n-k+1) if k else 0), 100*beta.ppf(.84, k+1, n-k)))
    return np.array(o).T
def draw(ax, d, w, E, col, mk, shift=1.):
    x, y, lo, hi = pts(d, w, E); ax.vlines(x*shift, lo, hi, color=col, lw=2, zorder=2); ax.plot(x*shift, y, color=col, lw=2, zorder=2); ax.plot(x*shift, y, mk, color=col, ms=9, mec='white', mew=1.5, zorder=3, clip_on=False)
def frame(ax, top):
    ax.set_xscale('log'); ax.set_xlim(.1, 9); ax.set_ylim(0, top); ax.set_yticks(range(6)[:int(top)+1]); ax.set_xticks([.1, .3, 1, 3]); ax.set_xticklabels(['0.1', '0.3', '1', '3']); ax.minorticks_off(); ax.grid(axis='y', color=GRID, lw=1); ax.set_axisbelow(True); [ax.spines[k].set_visible(False) for k in ('top', 'right', 'left')]; ax.tick_params(length=0)
fig = plt.figure(figsize=(12, 10.2), dpi=100); gs = fig.add_gridspec(2, 3, height_ratios=[1.25, 1], hspace=.5, wspace=.16, left=.07, right=.98, top=.9, bottom=.075)
ax = fig.add_subplot(gs[0, :]); frame(ax, 5.2); E = [.1, .2, .3, .5, .8, 1.12, 1.5, 2, 2.5, 3, 4, 8]; E3 = [.1, .3, .8, 1.12, 1.5, 2, 2.5, 4, 8]
draw(ax, N[N.b >= 0], 'b', E, ORANGE, 's', 1.012); draw(ax, N, 'a', E, BLUE, 'o', .988); draw(ax, S, 'c', E3, AQUA, 'D')
ax.set_ylabel('Stars with a slow light wave (%)'); ax.set_xlabel('Cooling age (billion years, log scale)')
fig.text(.07, .965, 'Slow light waves are concentrated in one stretch of a white dwarf\'s cooling', fontsize=16, weight='bold'); fig.text(.07, .935, 'Hydrogen white dwarfs of 0.50 to 0.95 Suns. Bars: 68% ranges from the number of stars.', fontsize=12, color=SOFT)
for i, (c, m, t) in enumerate(((ORANGE, 's', 'Blind recount, north, brighter than G 19 (Gaia and ZTF)'), (BLUE, 'o', 'First search, north (Gaia and ZTF)'), (AQUA, 'D', 'Gaia alone, southern sky (other stars)'))): ax.plot([.112], [4.95-.38*i], m, color=c, ms=9, mec='white', mew=1.5); ax.text(.122, 4.95-.38*i, t, va='center', fontsize=12)
E2 = [.1, .3, .8, 1.12, 1.5, 2, 2.5, 3, 4, 8]
for i, (lo, hi) in enumerate(((.5, .65), (.65, .8), (.8, .951))):
    a = fig.add_subplot(gs[1, i]); frame(a, 5.2); z = F[(F.mass > lo-.01) & (F.mass < hi+.01)].freezing_age; a.axvspan(z.min(), z.max(), color='#ececec', zorder=0, lw=0); a.text(np.sqrt(z.min()*z.max()), 5.12, 'core begins\nto freeze', ha='center', va='top', fontsize=11, color=INK, bbox=dict(fc='#ececec', ec='none', pad=1.5), zorder=4)
    draw(a, N[(N.mass >= lo) & (N.mass < hi)], 'a', E2, BLUE, 'o'); a.set_title(f'{lo:.2f} to {hi:.2f} Suns', loc='left', fontsize=13, weight='bold'); a.set_xlabel('Cooling age (billion years)')
    if i == 0: a.set_ylabel('With a wave (%), first search')
    else: a.set_yticklabels([])
b = io.BytesIO(); fig.savefig(b, format='png', dpi=100); from PIL import Image; Image.open(b).convert('RGB').save(sys.argv[1], 'WEBP', quality=88, method=6); print(sys.argv[1], os.path.getsize(sys.argv[1])//1024, 'KB')
