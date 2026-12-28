#!/usr/bin/env python3
"""Draws figure.webp from joint_results.json. Usage: python3 make_figure.py [output.webp]. Needs numpy, matplotlib, Pillow."""
import json, sys
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image

R = json.load(open(Path(__file__).with_name('joint_results.json'))); Q = R['plot']; RUN = R['runs']
plt.rcParams.update({'font.size': 9, 'axes.titlesize': 9, 'axes.labelsize': 9, 'legend.fontsize': 8, 'xtick.labelsize': 7, 'ytick.labelsize': 7,
                     'axes.spines.top': False, 'axes.spines.right': False, 'axes.titlelocation': 'left', 'legend.frameon': False})
BLUE, GREEN, PURPLE, ORANGE, GREY = '#1F4E79', '#009E73', '#8C4A9E', '#D55E00', '#6B6B6B'
fig, ax = plt.subplots(3, 2, figsize=(7.2, 8.0)); fig.subplots_adjust(hspace=.46, wspace=.30, left=.095, right=.985, top=.965, bottom=.06); ax = ax.ravel()
for a, s in zip(ax, 'abcdef'): a.text(-.17, 1.03, s, transform=a.transAxes, fontsize=10, fontweight='bold', va='bottom')
def model(a, x, k): lo, mid, hi = np.array(Q[k]); a.fill_between(x, lo, hi, color=ORANGE, alpha=.3, lw=0); a.plot(x, mid, color=ORANGE, lw=1.4, label='joint fit')

for a, k, t in ((ax[0], 'primary', 'Companion in front: the pulse'), (ax[1], 'secondary', 'Companion behind: no eclipse seen')):
    p = np.array(Q[k]); a.axhline(0, color='#BBBBBB', lw=.8, zorder=0); a.errorbar(p[:, 0], p[:, 1], p[:, 2], fmt='o', ms=3, lw=.9, color=BLUE, label='Kepler, 1 h means ± 1σ')
    a.set(xlim=(-16.5, 16.5), xticks=range(-16, 17, 8), xlabel='Hours from mid-pulse' if k == 'primary' else 'Hours from half an orbit later', ylabel='Brightness change (ppm)', title=t)
pad = lambda y: np.r_[0, y, 0]; X = np.r_[-16.5, Q['grid_h'], 16.5]; lo, mid, hi = map(pad, Q['primary_model']); ax[0].fill_between(X, lo, hi, color=ORANGE, alpha=.3, lw=0); ax[0].plot(X, mid, color=ORANGE, lw=1.4, label='joint fit'); ax[0].set_ylim(-110, 400)
for t, ls in (('8000', '-'), ('12000', (0, (5, 2))), ('16000', (0, (1, 1.3)))): ax[1].plot(X, pad(Q['eclipse_if'][t]), color=GREEN, ls=ls, lw=1.4, label=f"eclipse of a white dwarf at {t} K")
ax[1].set_ylim(-240, 260); h, l = ax[1].get_legend_handles_labels(); ax[1].legend(h[:3], l[:3], loc='upper left', handletextpad=.5)
ax[0].legend(loc='upper left', handletextpad=.5)
for a, k, m, t, y in ((ax[2], 'rv', 'rv_model', 'Gaia spectra', 'Star velocity (km/s)'), (ax[3], 'ast', 'ast_model', 'Gaia positions', 'Star displacement (mas)')):
    p = np.array(Q[k]); a.axhline(0, color='#BBBBBB', lw=.8, zorder=0); a.errorbar(p[:, 0], p[:, 1], p[:, 2], fmt='o', ms=3.6, lw=1, color=GREEN if k == 'rv' else PURPLE, label='phase bins ± 1σ'); model(a, Q['phase'], m); a.set(xlim=(0, 1), xlabel='Orbital phase (pulse at 0)', ylabel=y, title=t)
ax[2].set_ylim(-110, 135); ax[3].set_ylim(-.27, .33); ax[2].legend(loc='upper left', ncols=2, handletextpad=.5, columnspacing=1.2)

e = ax[4]; x = np.arange(.6, 2.6, .04) + .02
for k, name, c, ls, lw in (('dark', 'dark lens, loose star priors', BLUE, '-', 1.4), ('wd', 'white dwarf, loose star priors', GREEN, (0, (4, 2)), 1.4), ('dark_tight', 'dark lens, star radius known to 4%', ORANGE, '-', 2.2)):
    h = np.array(Q['m2_' + k], float); e.plot(x[:len(h)], h / h.sum() / .04, color=c, ls=ls, lw=lw, label=name)
e.axvline(1.37, ymax=.66, color=GREY, ls=(0, (1, 1.5)), lw=1.2); e.set(xlim=(.6, 2.3), ylim=(0, 10.8), xlabel='Companion mass (M$_☉$)', ylabel='Probability density', title='Companion mass'); e.text(1.40, 4.3, 'white dwarf limit', fontsize=8, color=GREY); e.legend(loc='upper right', handlelength=2.4)

f = ax[5]; KEPLER = ((88.18, .525), (683.27, .62), (727.98, .61), (418.72, .56), (455.83, .53)); TESS = ((79.603, .637), (21.705, 1.040)); GAIA = ((17.92, 1.244), (32.15, 1.367), (45.52, 1.324), (46.11, 1.418), (49.01, 1.271))
f.plot(*zip(*KEPLER), 'o', ms=5, color=BLUE, label='self-lensing, Kepler'); f.plot(*zip(*TESS), 's', ms=5, color=GREEN, label='self-lensing, TESS'); [f.annotate('', (p, m + .17), (p, m), arrowprops=dict(arrowstyle='->', color=PURPLE, lw=.8, shrinkA=2, shrinkB=0)) for p, m in GAIA if m != 1.324]   # four of the five are lower limits
f.plot(*zip(*GAIA), 'D', ms=4.5, mfc='none', color=PURPLE, label='heavy white dwarfs, Gaia (no pulse)')
lo, mid, hi = RUN['dark_tight']['q']['m2']; f.errorbar(20.767, mid, [[mid - lo], [hi - mid]], fmt='*', ms=13, color=ORANGE, lw=1.4, zorder=5); f.set_xscale('log'); f.text(12, .86, 'KIC 9632829', fontsize=8, va='center', color='#A84900')
f.set(xlim=(9, 1300), ylim=(.35, 2.5), yticks=[.5, 1, 1.5, 2], xlabel='Orbital period (days)', ylabel='Compact companion mass (M$_☉$)', title='Known systems'); f.set_xticks([20, 50, 100, 200, 500, 1000]); f.set_xticklabels(['20', '50', '100', '200', '500', '1000']); f.minorticks_off(); f.legend(loc='upper right', handletextpad=.4)

fig.set_dpi(200); fig.canvas.draw(); Image.fromarray(np.asarray(fig.canvas.buffer_rgba())).convert('RGB').save(sys.argv[1] if len(sys.argv) > 1 else 'figure.webp', quality=88, method=6)
