"""Draws the figure from the tables in this folder.   uv run --with numpy,matplotlib,pillow python make_figure.py OUT.webp"""
import io, sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
from measure import load, star, fit, waves, T0
BLUE, ORANGE, GREY, INK, SOFT = '#257de0', '#f47230', '#8f8f8f', '#191919', '#5c5c5c'
plt.rcParams.update({'font.size': 10.5, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#b5b5b5', 'text.color': INK, 'axes.labelcolor': INK, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.titlesize': 10.5, 'axes.titleweight': 'bold', 'axes.titlelocation': 'left'})
G, T = load(); rng = np.random.default_rng(1)
fig, ax = plt.subplots(2, 3, figsize=(11, 6.6), sharex=True, sharey='row'); fig.subplots_adjust(left=.075, right=.985, top=.935, bottom=.085, hspace=.30, wspace=.10)
WHEN = {'SA114-750': 'TESS, 2021 to 2025', 'SA95-190': 'TESS, 2018 and 2026'}
for row, name in zip(ax, ('SA114-750', 'SA95-190')):
    r = star(name, G, T, rng, talk=False); f = r['f']; ph = lambda t: (f * (t - T0) - r['phase']) % 1; x = np.linspace(0, 2, 401)
    t, y = G[name, 'G'].T; q = fit(t, y, f); curve = waves(T0 + (x + r['phase']) / f, f) @ q['wave']; pretty = name.replace('SA', 'SA ')
    def show(a, t, v, col, size, alpha):
        for k in (0, 1): a.scatter(ph(t) + k, v, s=size, color=col, alpha=alpha, lw=0, zorder=2)
    def bins(a, t, v, col):
        p = ph(t); b = np.floor(p * 20).astype(int); m = np.array([np.median(v[b == i]) for i in range(20)]); c = (np.arange(20) + .5) / 20
        for k in (0, 1): a.scatter(c + k, m, s=34, color=col, ec='white', lw=1, zorder=4)
    show(row[0], t[q['keep']], q['flat'][q['keep']], BLUE, 30, .9); row[0].set_title(f'{pretty}: Gaia G, 2014 to {2020 if name == "SA95-190" else 2019}')
    for a, who, col, title in ((row[1], name, ORANGE, f'{pretty}: {WHEN[name]}'), (row[2], 'comparison-' + name, GREY, 'Comparison star, same TESS sectors')):
        P, V = [], []
        for s in r['sectors']:
            d = T[who, s]; w = fit(*d.T, f, 2, True); P.append(d[w['keep'], 0]); V.append(w["flat"][w["keep"]])
        P, V = np.concatenate(P), np.concatenate(V); show(a, P, V, col, 7, .28); bins(a, P, V, col); a.set_title(title)
    for a in row[:2]: a.plot(x, curve, color=INK, lw=1.4, zorder=3)
    lim = 21 if name == 'SA114-750' else 14; row[0].set_ylim(lim, -lim); row[0].set_ylabel('Change (thousandths of a magnitude)')
    for a in row: a.axhline(0, color='#dddddd', lw=1, zorder=0); a.set_xlim(0, 2); a.set_xticks([.5, 1, 1.5]); a.tick_params(labelbottom=True)
    row[1].text(.985, .03, 'line: the curve fitted to Gaia G', transform=row[1].transAxes, ha='right', fontsize=9.3, color=SOFT); row[0].text(.015, .975, 'brighter ↑', transform=row[0].transAxes, va='top', fontsize=9.3, color=SOFT)
for a in ax[1]: a.set_xlabel("Cycles of 3.2111 days (shown twice)")
for a in ax[0]: a.set_xlabel('Cycles of 3.2352 days (shown twice)')
b = io.BytesIO(); fig.savefig(b, dpi=125, facecolor='white'); Image.open(b).convert('RGB').save(sys.argv[1], 'WEBP', quality=86, method=6)
