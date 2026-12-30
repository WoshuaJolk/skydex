"""Draws the figure from the tables in this folder (needs numpy, matplotlib, Pillow). Usage: python3 make_figure.py OUT.webp"""
import csv, os, sys
import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
D = os.path.dirname(os.path.abspath(__file__)); INK, MUT, GRID = '#191919', '#5f5f5b', '#e6e5de'; ATLAS, ZTF, W1, W2 = '#f47230', '#00a283', '#257de0', '#c4325f'
plt.rcParams.update({'font.size': 13, 'text.color': INK, 'axes.labelcolor': INK, 'axes.edgecolor': '#b9b8ae', 'xtick.color': MUT, 'ytick.color': MUT, 'axes.spines.top': False, 'axes.spines.right': False, 'figure.facecolor': '#ffffff'})
def tab(n, s): return [r for r in csv.DictReader(open(os.path.join(D, n))) if r['star'] == s]
col = lambda r, k: np.array([float(x[k]) for x in r]); yr = lambda t: 2000 + (t - 51544.5) / 365.25
fig, ax = plt.subplots(3, 2, figsize=(12.4, 11), dpi=125, gridspec_kw=dict(height_ratios=[.62, 1, 1], hspace=.4, wspace=.13, left=.07, right=.985, top=.905, bottom=.06))
for j, (s, top, quiet) in enumerate((('Gaia19edi', 'Gaia19edi: 96 % hidden', 58119), ('Gaia20ees', 'Gaia20ees: two thirds hidden', 58700))):
    g, a, n = tab('gaia.csv', s), tab('atlas.csv', s), tab('neowise.csv', s); z = [r for r in tab('ztf.csv', s) if r['filter'] == 'r']
    out = lambda t: (t < quiet) | (t > 59400)
    tg, mg = col(g, 'mjd'), col(g, 'G'); mg = mg - np.median(mg[out(tg)]); ta, ma = col(a, 'mjd'), col(a, 'mag'); ma = ma - np.median(ma[out(ta)])
    for i in (0, 1):
        p = ax[i, j]; p.plot(yr(ta), ma, 'o', ms=3.2 if i == 0 else 5, mew=0 if i == 0 else .4, mec='white', color=ATLAS, zorder=3)
        if z: tz, mz = col(z, 'mjd'), col(z, 'mag'); mz = mz - np.median(mz[out(tz)]); p.plot(yr(tz), mz, 's', ms=2.6 if i == 0 else 4.6, mew=0 if i == 0 else .4, mec='white', color=ZTF, zorder=2)
        p.plot(yr(tg), mg, 'D', ms=3.4 if i == 0 else 6.5, mfc=INK, mec='white', mew=0 if i == 0 else .6, zorder=4)
    v = col(n, 'visit'); W = []
    for u in np.unique(v): k = v == u; W.append([col(n, 'mjd')[k].mean(), np.median(col(n, 'w1mpro')[k]), np.median(col(n, 'w2mpro')[k])])
    t, w1, w2 = np.array(W).T; z1, z2 = (7.18, 7.17) if j == 0 else (np.median(w1[out(t)]), np.median(w2[out(t)])); p = ax[2, j]
    p.plot(yr(tg), mg, 'D', ms=5, color='#c9c8c0', mew=0, zorder=1); sat = (w1 < 8.1) & (j == 0)
    p.plot(yr(t)[~sat], (w1 - z1)[~sat], 'o', ms=9.5, mec='white', mew=.8, color=W1, zorder=3); p.plot(yr(t)[sat], (w1 - z1)[sat], 'o', ms=8, mfc='white', mec=W1, mew=1.4, zorder=3)
    p.plot(yr(t), w2 - z2, '^', ms=8.5, mec='white', mew=.8, color=W2, zorder=2)
    d = 4.05 if j == 0 else 1.45
    for i in range(3): q = ax[i, j]; q.set_ylim(d, -.55 if j == 0 else -.38); q.grid(color=GRID, lw=.8); q.set_axisbelow(True); q.set_yticks(range(0, 5) if j == 0 else [0, .5, 1])
    ax[0, j].set_xlim(2014, 2027); ax[0, j].set_xticks(range(2014, 2028, 2)); ax[0, j].axvspan(2018.5, 2021.75, color='#f1f0ea', zorder=0, lw=0)
    for i in (1, 2): ax[i, j].set_xlim(2018.5, 2021.75); ax[i, j].set_xticks([2019, 2020, 2021])
    ax[0, j].set_title(top, loc='left', fontsize=15.5, weight='bold', pad=8); ax[1, j].set_title('Visible light', loc='left', fontsize=13, weight='bold'); ax[2, j].set_title('Infrared', loc='left', fontsize=13, weight='bold')
ax[1, 0].set_ylabel('magnitudes below the normal light'); ax[1, 0].annotate('ATLAS also sees\na faint neighbour', (2019.69, 2.76), (2018.62, 3.2), fontsize=11.5, color=MUT, arrowprops=dict(arrowstyle='-', color=MUT, lw=.9)); ax[1, 1].annotate('still pulsing', (2020.60, .9), (2020.42, .55), fontsize=11.5, color=MUT, arrowprops=dict(arrowstyle='-', color=MUT, lw=.9))
H = [plt.Line2D([], [], ls='', marker=m, ms=q, color=c, mec=e, mfc=f, mew=w) for m, q, c, e, f, w in (('D', 7, INK, INK, INK, 0), ('o', 7, ATLAS, ATLAS, ATLAS, 0), ('s', 6.5, ZTF, ZTF, ZTF, 0), ('o', 9, W1, W1, W1, 0), ('o', 8, W1, W1, 'white', 1.4), ('^', 8.5, W2, W2, W2, 0), ('D', 5.5, '#c9c8c0', '#c9c8c0', '#c9c8c0', 0))]
fig.legend(H, ['Gaia G', 'ATLAS orange', 'ZTF red', 'NEOWISE 3.4 µm', '3.4 µm, saturated', 'NEOWISE 4.6 µm', 'Gaia G again'], loc='upper left', bbox_to_anchor=(.055, .995), ncol=7, fontsize=12, frameon=False, handletextpad=.1, columnspacing=1.2)
out = sys.argv[1]; fig.savefig(out + '.png'); from PIL import Image; Image.open(out + '.png').convert('RGB').save(out, quality=84, method=6)
