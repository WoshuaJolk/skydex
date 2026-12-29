#!/usr/bin/env python3
"""Draws figure.webp from the attached tables (numpy, matplotlib, pillow). usage: make_figure.py output.webp"""
import csv, os, sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
P, T0 = 15.17356, 2461354.4045
INK, SOFT, GRID, BLUE, GREY = '#191919', '#5f5f5f', '#e6e6e6', '#257de0', '#9a9a9a'
plt.rcParams.update({'font.size': 10.5, 'font.family': 'DejaVu Sans', 'text.color': INK, 'axes.labelcolor': SOFT, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.edgecolor': '#c4c4c4', 'axes.linewidth': .8})


def waves(t, n=4):
    return np.column_stack([np.ones(len(t))] + [g(2 * np.pi * k * t / P) for k in range(1, n + 1) for g in (np.cos, np.sin)])


def fit(t, y):
    X, u = waves(t), np.isfinite(y)
    for _ in range(5):
        c = np.linalg.lstsq(X[u], y[u], rcond=None)[0]
        r = y - X @ c
        u = np.isfinite(y) & (np.abs(r) < 7.4 * np.median(np.abs(r[u] - np.median(r[u]))))
    r = np.where(u, r, np.nan) / c[0] * 100
    g = np.diff(t) < 2.6
    return c, r, np.sqrt(np.nanmean(r ** 2) * u.sum() / (u.sum() - 9)), np.nanmean((r[1:] * r[:-1])[g]) / np.nanmean(r ** 2)


R = [r for r in csv.DictReader(open(os.path.join(HERE, 'star_f146.csv'))) if r['visit'] == 'nov29']
t = (np.array([float(r['bjd_tdb']) for r in R]) - T0) * 1440
y = np.array([float(r['flux1_DN_s'] or 'nan') for r in R])
tab = lambda f: np.genfromtxt(os.path.join(HERE, f), delimiter=',', skip_header=1).T
C = np.vstack([tab('comparison_nov29_a.csv'), tab('comparison_nov29_b.csv')])
K = tab('fakes_nov29.csv')
c, r, s, l = fit(t, y)
QC, QK = [fit(t, q) for q in C], [fit(t, q) for q in K]
sc = np.array([q[2] for q in QC])
typ = int(np.argsort(sc)[len(sc) // 2])          # comparison star of median scatter
h = (t - t[0]) / 60
a, b = 6., 10.
g = (h > a) & (h < b)
fig = plt.figure(figsize=(12, 6.2), dpi=100)
G = fig.add_gridspec(3, 2, width_ratios=[1.75, 1], height_ratios=[1.35, 1, 1], left=.055, right=.98, top=.93, bottom=.09, hspace=.42, wspace=.2)
ax = [fig.add_subplot(G[i, 0]) for i in range(3)]
fine = np.linspace(t[g][0], t[g][-1], 3000)
ax[0].plot((fine - t[0]) / 60, waves(fine) @ c / c[0] * 100, color=GREY, lw=1.6, zorder=1)
ax[0].plot(h[g], y[g] / c[0] * 100, 'o', color=BLUE, ms=4.5, mec='white', mew=.6)
ax[0].set_title('The star in Roman F146: each exposure (dots) and the average 15.17-minute pulse (line)', loc='left', fontsize=10.5)
ax[0].set_ylabel('% of mean')
for x, q, col, ti in ((ax[1], r, BLUE, 'The star after the pulse is removed'), (ax[2], QC[typ][1], SOFT, 'A typical comparison star of similar brightness, treated the same way')):
    x.axhline(0, color=GRID, lw=1, zorder=0)
    x.plot(h[g], q[g], '-', color=col, lw=1.1, alpha=.55)
    x.plot(h[g], q[g], 'o', color=col, ms=4.2, mec='white', mew=.6)
    x.set_ylim(-34, 34)
    x.set_title(ti, loc='left', fontsize=10.5)
    x.set_ylabel('% of mean')
for x in ax:
    x.set_xlim(a, b)
    x.grid(axis='y', color=GRID, lw=.7)
    x.set_axisbelow(True)
    x.spines[['top', 'right']].set_visible(False)
for x in ax[:2]:
    x.tick_params(labelbottom=False)
ax[2].set_xlabel('Hours since the first exposure (2026-11-29, 23:23 UTC)')
z = fig.add_subplot(G[:, 1])
z.axhline(0, color=GRID, lw=1, zorder=0)
z.plot(sc, [q[3] for q in QC], 'o', color=GREY, ms=6, mec='white', mew=.7, label='200 comparison stars')
z.plot([q[2] for q in QK], [q[3] for q in QK], 'D', mfc='none', mec=INK, ms=5.5, mew=1, label='60 constant fake stars, 0.46″ from the neighbour')
z.plot([s], [l], 'o', color=BLUE, ms=13, mec='white', mew=1.5)
z.annotate('The star', (s, l), xytext=(-12, 0), textcoords='offset points', ha='right', va='center', fontsize=11)
z.set_ylim(-.3, .68)
z.set_xlim(2, 15)
z.grid(color=GRID, lw=.7)
z.set_axisbelow(True)
z.spines[['top', 'right']].set_visible(False)
z.set_title('29–30 November, all 648 exposures', loc='left', fontsize=10.5)
z.set_xlabel('Scatter after removing the pulse (% of mean)')
z.set_ylabel('Correlation between successive exposures (about 2 min apart)')
z.legend(loc='upper left', frameon=False, fontsize=9.5, labelcolor=INK, borderaxespad=.2, handletextpad=.4)
print('star scatter %.1f lag-1 %.2f; comparison star shown: number %d, scatter %.1f lag-1 %.2f; fakes outside the frame: %d' % (s, l, typ + 1, sc[typ], QC[typ][3], sum(q[2] > 15 for q in QK)))
fig.savefig('/dev/null', format='png') if len(sys.argv) < 2 else fig.savefig(sys.argv[1], pil_kwargs=dict(quality=88))
