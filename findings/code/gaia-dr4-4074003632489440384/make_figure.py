"""Draws the figure from epochs.csv, results.json and gaia_visits.csv (run measure.py first).   python make_figure.py OUT.png"""
import sys, json
import numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.interpolate import PchipInterpolator
E = pd.read_csv('epochs.csv'); R = json.load(open('results.json')); gv = pd.read_csv('gaia_visits.csv'); K = R['depth_ratio_to_r']
BLUE, ORANGE, AQUA, INK, SOFT, GRID = '#257de0', '#f47230', '#00a888', '#191919', '#666666', '#e4e4e4'
left = lambda dm: 100 * 10 ** (-.4 * np.asarray(dm, float))                    # share of the normal light, percent
kn, fit = np.array(R['curve']['year']), np.array(R['curve']['r_mag'])
cyc = lambda per: (lambda y: PchipInterpolator(np.r_[kn, 2014.7 + per], np.r_[fit, fit[0]])(2014.7 + (np.asarray(y, float) - 2014.7) % per))
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11, 'text.color': INK, 'axes.edgecolor': GRID, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.labelcolor': SOFT})
fig, (a, b) = plt.subplots(2, 1, figsize=(10, 8.2), gridspec_kw=dict(height_ratios=[1.15, 1], hspace=.36, left=.075, right=.985, top=.885, bottom=.07))


def pts(ax, y, dm, e, k, c, m, lab=None, s=7, shift=0.):
    y, dm, e = (np.asarray(v, float) for v in (y, dm, e)); v = left(dm / k); ax.errorbar(y + shift, v, yerr=[v - left((dm + e) / k), left((dm - e) / k) - v], fmt=m, ms=s, color=c, mec='white', mew=.9, elinewidth=1.3, label=lab, zorder=4)


for ax in (a, b): ax.grid(axis='y', color=GRID, lw=1); ax.set_axisbelow(True); [ax.spines[q].set_visible(False) for q in ('top', 'right', 'left')]; ax.tick_params(length=0)
# top: 1950 to 2036
u = np.arange(1948, 2036.5, .02); f = left(cyc(12.)(u)); a.plot(u, f, color='#b5b5b5', lw=2, zorder=1, label='the 2014-2025 cycle, repeated every 12.0 years')
use = {'O_1950.53': K['g'], 'E_1950.53': 1, 'J_1974.55': K['g'], 'J_1976.40': K['g'], 'I_1980.52': K['i'], 'R_1984.66': 1, 'I_1987.74': K['i'], 'R_1991.61': 1, 'R_1992.42': 1, 'F_1997.33': 1, 'UCAC_1999.48': 1, 'DENIS_I_1999.61': K['i']}
x = E[E.survey == 'old'].set_index('column'); o = x.loc[list(use)]; jog = np.array([-.25, .25] + [0] * 8 + [-.2, .2]); pts(a, o.year + jog, o.fainter_by, o.error, np.array(list(use.values())), BLUE, 'o', 'photographic plates, UCAC, DENIS')
s = x.loc['SPM4_V']; v = left(s.fainter_by / ((1 + K['g']) / 2)); a.plot([2004, 2009], [v, v], color=BLUE, lw=2.5, zorder=3); a.plot([2006.5, 2006.5], [v - 1, 56], color=SOFT, lw=.8, zorder=2); a.text(2006.5, 53, 'SPM4: one value, year unknown', ha='center', va='center', fontsize=9.5, color=SOFT)
G = lambda s_, q: E[(E.survey == s_) & (E.band == q)]
for ax, sh in ((a, 0.), (b, R['repeat_two_recoveries']['years'])):
    for q, k, lab in (('r', 1., 'Pan-STARRS'), ('g', K['g'], None)): z = G('Pan-STARRS', q); pts(ax, z.year, z.fainter_by, z.error, k, ORANGE, 's', lab if ax is a else (f'Pan-STARRS 2009-2013, moved {sh:.1f} years later' if lab else None), 7.5 if ax is b else 6.5, sh)
    z = gv; pts(ax, z.year, z.G - z.neighbours_G - z.G[z.year.between(2015, 2017)].median(), np.full(len(z), .004), K['G'], AQUA, '^', ('Gaia and ZTF' if ax is a else 'Gaia'), 6)
    for q, k, lab in (('r', 1., 'ZTF'), ('g', K['g'], None)): z = G('ZTF', q); pts(ax, z.year, z.fainter_by, z.error, k, AQUA, 'D', lab if ax is b else None, 5)
a.text(1962, 58, 'no data', ha='center', fontsize=9.5, color=SOFT); a.text(2033.2, 58, 'expected', ha='center', fontsize=9.5, color=SOFT)
a.set_xlim(1947.5, 2036.5); a.set_ylim(48, 127); a.set_yticks([60, 80, 100]); a.set_xticks(range(1950, 2040, 10)); a.set_title('Red light left, percent of the 2015-2016 level', loc='left', fontsize=11, color=SOFT)
b.set_xlim(2014.2, 2026.4); b.set_ylim(57, 105); b.set_yticks([60, 80, 100]); b.set_xticks(range(2015, 2027)); b.set_title('The last cycle, and the recovery before it laid on top', loc='left', fontsize=11, color=SOFT)
a.legend(loc='upper left', ncol=4, frameon=False, fontsize=9.5, handletextpad=.4, columnspacing=1.2, borderaxespad=0.); b.legend(loc='lower left', frameon=False, fontsize=10, handletextpad=.4)
fig.text(.02, .957, 'Gaia DR4 4074003632489440384 loses about a third of its light every 12 years or so', fontsize=14.5, weight='bold')
fig.text(.02, .926, 'Green and infrared points are scaled to red light. Error bars: scatter of similar stars in the same survey.', fontsize=10, color=SOFT)
fig.savefig(sys.argv[1], dpi=125, facecolor='white')
