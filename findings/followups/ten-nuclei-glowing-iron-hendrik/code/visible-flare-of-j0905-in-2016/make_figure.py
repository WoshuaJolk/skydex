"""Draws the figure. Usage: python make_figure.py FOLDER figure.png  (FOLDER holds cutouts.npz, written by images.py)
Needs numpy and matplotlib."""
import contextlib, io, os, runpy, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
with contextlib.redirect_stdout(io.StringIO()):
    n = runpy.run_path(os.path.join(HERE, 'check.py'))
year = lambda m: 2000 + (np.asarray(m, float) - 51544.5) / 365.25
INK, SUB, GRID, BLUE, ORANGE, AQUA, VIOLET = '#191919', '#5c5c5c', '#e4e4e4', '#257de0', '#f47230', '#00b894', '#6a4ce2'
plt.rcParams.update({'font.size': 12.5, 'axes.edgecolor': '#b5b5b5', 'axes.labelcolor': INK, 'xtick.color': SUB, 'ytick.color': SUB, 'text.color': INK})
F = plt.figure(figsize=(11.5, 9.6), facecolor='white'); A = F.add_axes([.07, .475, .905, .45]); B = F.add_axes([.07, .075, .36, .29])
for a in (A, B):
    a.grid(axis='y', color=GRID, lw=.8); a.set_axisbelow(True)
    for k in ('top', 'right'): a.spines[k].set_visible(False)

# brightness of the nucleus and of the star next door
VT, q0, U, ts, gs = n['VT'], n['q0'], n['U'], n['ts'], n['gs']
v = np.cumsum(np.r_[0, np.diff(ts) > 2]); S = np.array([(ts[v == j].mean(), gs[v == j].mean()) for j in range(v[-1] + 1)])
A.plot(year(S[:, 0]), S[:, 1] / np.median(gs), 'o', ms=5, color='#9a9a9a', label='star next door, visible light (Gaia G)')
A.plot(year(VT[:, 0]), VT[:, 1] / q0, '-', lw=1, color=BLUE, alpha=.45); A.plot(year(VT[:, 0]), VT[:, 1] / q0, 'o', ms=8, color=BLUE, mec='white', mew=1, label='nucleus, visible light (Gaia G)')
for b, c, m, label in (('W1', ORANGE, 's', 'nucleus, infrared 3.4 µm (WISE)'), ('W2', AQUA, 'D', 'nucleus, infrared 4.6 µm (WISE)')):
    u = U[b]; k = u[:, 0] > 56000; y = u[k, 1] / u[u[:, 0] < 57520, 1].mean()
    A.plot(year(u[k, 0]), y, '-', lw=1, color=c, alpha=.45); A.plot(year(u[k, 0]), y, m, ms=8, color=c, mec='white', mew=1, label=label)
A.set_xlim(2014.1, 2021.1); A.set_ylim(0, 7.6); A.set_ylabel('Brightness, quiet level = 1'); A.set_xticks(range(2015, 2022)); A.legend(loc='upper left', frameon=False, fontsize=12)
A.set_title('J0905-0156: visible light first, infrared after it', loc='left', fontsize=15, fontweight='bold', pad=10)

# emission line in Gaia's red spectra
q, _ = n['spectra']('nucleus'); y0, e0 = n['mean']([o for o in q if o[0] < 57390]); L = []
for _, lo, hi in n['GROUPS']:
    k = [o for o in q if lo < o[0] < hi]; y, er = n['mean'](k); f = n['fit'](y - y0, np.hypot(er, e0), n['ha']); L.append((np.mean([o[0] for o in k]), f[0], f[1]))
L = np.array(L); top = L[1:3, 1].mean(); k = VT[:, 0] > 57400
B.plot(year(VT[k, 0]), 100 * (VT[k, 1] - q0) / n['X'], 'o-', ms=5, lw=1, color=BLUE, alpha=.8, label='extra visible light')
B.errorbar(year(L[:, 0]), 100 * L[:, 1] / top, yerr=100 * L[:, 2] / top, fmt='^', ms=9, color=VIOLET, mec='white', mew=.8, lw=1.6, label='emission line at 759 nm')
B.set_xlim(2016.1, 2020.1); B.set_ylim(-12, 142); B.set_ylabel('% of the highest'); B.set_xticks(range(2017, 2021)); B.legend(loc='upper right', frameon=False, fontsize=11.5)
B.set_title('The emission line outlasted the light (Gaia)', loc='left', fontsize=13, fontweight='bold')

# DECam cut-outs
Z = np.load(os.path.join(sys.argv[1], 'cutouts.npz')); st = lambda x: np.arcsinh(x / 6)
for i, (key, title) in enumerate((('a_old', '1 March 2016'), ('a_new', '26 March 2017'), ('a_diff', 'difference'))):
    a = F.add_axes([.475 + i * .1705, .105, .166, .166 * 11.5 / 9.6]); im = Z[key][8:73, 8:73]; d = im.shape[0] * .263 / 2
    a.imshow(st(im), origin='lower', cmap='gray_r', vmin=st(-3.), vmax=st(110.), extent=(-d, d, -d, d)); a.set_xticks([]); a.set_yticks([]); a.set_title(title, fontsize=12)
    for s in a.spines.values(): s.set_color('#b5b5b5')
    a.annotate('', (-1.3, -1.3), (-4.3, -4.3), arrowprops=dict(arrowstyle='->', color=BLUE, lw=1.8))
    if i == 0: a.plot([3, 8], [-7.6, -7.6], color=INK, lw=2); a.text(5.5, -7.1, '5″', ha='center', va='bottom', fontsize=11); a.text(-4.2, 4.0, 'star', ha='center', fontsize=11, color=SUB)
F.text(.475, .345, 'DECam, far red light (z): the nucleus brightened', fontsize=13, fontweight='bold')
F.text(.475, .075, 'arrow: nucleus; north up, east left. The star leaves about 1% of its light.', fontsize=11, color=SUB)
F.savefig(sys.argv[2], dpi=125)
