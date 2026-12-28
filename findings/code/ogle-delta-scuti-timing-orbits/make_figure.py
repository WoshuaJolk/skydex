"""Draws the figure from the attached light curves and tables. usage: python make_figure.py out.png   (numbers of the lower right panel are those check.py prints)"""
import sys, csv, os, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, timing as t
BLUE, ORANGE, AQUA, INK, GREY, LINE = '#257de0', '#f47230', '#00b894', '#191919', '#666666', '#d9d9d9'
plt.rcParams.update({'font.size': 12, 'font.family': 'DejaVu Sans', 'text.color': INK, 'axes.labelcolor': GREY, 'xtick.color': GREY, 'ytick.color': GREY, 'axes.edgecolor': LINE, 'axes.spines.top': False, 'axes.spines.right': False})
star, ra, dec, P = t.find('OGLE-BLG-DSCT-03829'); K = t.Clock(*t.load(star, ra, dec), 1/P); R = K.ready(); F, eF, *_ = t.search(K, R); v, C = t.settle(K, F); p, C, c = t.stretched(K, F, v); print('orbit', p, np.sqrt(np.diag(C)))
K.fit(); K.fit(); K3 = t.other(K, t.load(star, ra, dec, 'phot_ogle3')); K3.shift = t.orbit_delay(K3.t, *p); K3.fit(); K3.fit(); K3.fit()
def points(K, width):
    """delay of each group of nights, wave and slow drift of the clock held fixed"""
    out = []; g = np.floor(K.t / width); q = K.slope / K.e; y = K.r / K.e
    for a in np.unique(g):
        k = (g == a) & K.good
        if k.sum() < 25: continue
        w = np.sum(q[k]**2); out.append((np.average(K.t[k], weights=q[k]**2), np.average(K.shift[k], weights=q[k]**2) + np.sum(q[k]*y[k])/w, w**-0.5))
    return np.array(out).T
yr = lambda x: 2000 + (x + t.T0 - 2451544.5) / 365.25
fig = plt.figure(figsize=(12, 9)); gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.05], hspace=0.36, wspace=0.42, left=0.08, right=0.97, top=0.94, bottom=0.08); ax = fig.add_subplot(gs[0, :])
g = np.linspace(-4950, 2050, 4000); ax.axhline(0, color=LINE, lw=1); ax.plot(yr(g), t.orbit_delay(g, *p), color=INK, lw=1.3, zorder=1)
for k, c, n, w in ((K3, AQUA, 'OGLE-III (not used to find the orbit)', 60.), (K, BLUE, 'OGLE-IV', 30.)): x, y, e = points(k, w); ax.errorbar(yr(x), y, e, fmt='o', ms=6, mec='white', mew=0.8, color=c, elinewidth=1.3, label=n, zorder=3); print(n, len(x), 'groups, chi2 against the line', np.sum(((y - t.orbit_delay(x, *p))/e)**2))
ax.set_ylabel('pulsation late by (seconds)'); ax.set_ylim(-450, 860); ax.set_xlim(2003.6, 2020.2); ax.set_xticks(range(2004, 2021, 2)); ax.legend(loc='upper left', ncol=2, frameon=False, fontsize=11, labelcolor=INK, handletextpad=0.2); ax.set_title('OGLE-BLG-DSCT-03829: the pulsation shifts by 16 minutes and back every 710 days', loc='left', fontsize=13, color=INK)
S = list(csv.DictReader(open(os.path.join(t.HERE, 'stars.csv')))); f = lambda c: np.array([float(r[c] or 'nan') for r in S]); d, e, a, b, e3 = f('delay_s'), f('e_delay_s'), f('ogle3_in_step_s'), f('ogle3_quarter_s'), f('e_ogle3_s'); k = d/e3 >= 5; ax = fig.add_subplot(gs[1, 0]); ax.plot([0, 500], [0, 500], color=INK, lw=1.2, zorder=1)
ax.errorbar(d[k], a[k], e3[k], e[k], fmt='o', ms=5.5, mec='white', mew=0.7, color=AQUA, elinewidth=0.8, ecolor='#9fdccf', zorder=3); ax.set_xlim(0, 500); ax.set_ylim(0, 580); ax.set_xlabel('size of the delay in OGLE-IV (seconds)'); ax.set_ylabel('in step with it in OGLE-III (seconds)'); ax.set_title(f'The {k.sum()} stars below 1,000 days\nthat OGLE-III can test one by one', loc='left', fontsize=13, color=INK); ax.text(385, 345, 'equal', color=GREY, fontsize=11)
ax = fig.add_subplot(gs[1, 1]); rows = [('OGLE-III', '428', 0.98, 0.01, '122', 0.90, 0.03), ('First overtone,\nsame star', '54', 0.98, 0.03, '28', 0.74, 0.10), ('Gaia DR4', '466', 0.96, 0.03, '151', 0.81, 0.06), ('Gaia DR4,\nwrong orbits', '466', 0.01, 0.03, None, None, None)]
for x in (0, 1): ax.plot([x, x], [-3.5, 0.42], color=LINE, lw=1, zorder=0)
for i, (n, n1, m1, e1, n2, m2, e2) in enumerate(rows):
    y = -i; ax.errorbar(m1, y + (0.14 if n2 else 0), xerr=e1, fmt='o', ms=8, mec='white', mew=1, color=BLUE if n2 else GREY, elinewidth=2, label='below 1,000 days' if i == 0 else None); ax.text(1.1 if n2 else 0.1, y + (0.14 if n2 else 0), n1 + ' stars', va='center', fontsize=10.5, color=GREY)
    if n2: ax.errorbar(m2, y - 0.2, xerr=e2, fmt='s', ms=7.5, mec='white', mew=1, color=ORANGE, elinewidth=2, label='1,000 to 2,000 days' if i == 0 else None); ax.text(1.1, y - 0.2, n2 + ' stars', va='center', fontsize=10.5, color=GREY)
ax.set_yticks([-i for i in range(4)], [r[0] for r in rows], color=INK); ax.tick_params(axis='y', length=0); ax.spines['left'].set_visible(False); ax.set_xlim(-0.12, 1.42); ax.set_ylim(-3.5, 0.95); ax.set_xticks([0, 0.5, 1]); ax.set_xlabel('share of the OGLE-IV delay seen there'); ax.legend(loc='upper left', frameon=False, fontsize=10.5, ncol=2, labelcolor=INK, handletextpad=0.2, columnspacing=1, bbox_to_anchor=(-0.03, 1.03)); ax.set_title('Separate checks, all stars together', loc='left', fontsize=13, color=INK)
fig.savefig(sys.argv[1], dpi=130, facecolor='white')
