"""make_figure.py: draws figure.webp from the small tables in this folder. Usage: uv run --with numpy,scipy,matplotlib,pillow python make_figure.py OUT.webp"""
import sys, numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Circle
from scipy.ndimage import map_coordinates
from check import light_time, tt, cyc, kind, err, SKY
BLUE, ORANGE, INK, SOFT, GRID = '#257de0', '#f47230', '#191919', '#666666', '#e6e6e6'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11, 'axes.edgecolor': '#b5b5b5', 'axes.labelcolor': SOFT, 'xtick.color': SOFT, 'ytick.color': SOFT, 'text.color': INK, 'axes.spines.top': False, 'axes.spines.right': False})
fig = plt.figure(figsize=(12, 11.4), facecolor='white'); gs = fig.add_gridspec(2, 2, left=.075, right=.965, top=.93, bottom=.065, hspace=.33, wspace=.24, height_ratios=[1.12, 1])
cm = LinearSegmentedColormap.from_list('b', ['#ffffff', '#cfe1f8', '#86b6ee', '#257de0', '#0b3d7a'])
for i, (s, name, pred, inst) in enumerate((('hr8077', 'HR 8077 (4 Equ), 2021-09-21', (117.9, 287.2), 'Zorro'), ('hr9107', 'HR 9107, 2025-12-12', (83.3, 128.3), "'Alopeke"))):
    ax = fig.add_subplot(gs[0, i]); A = np.genfromtxt(f'map_{s}.csv', delimiter=',', skip_header=1)[:, 1:]
    v = np.linspace(-170, 170, 341); E_, N_ = np.meshgrid(v, v); p = np.linalg.inv(SKY[s]) @ np.array([N_.ravel(), E_.ravel()]); Z = map_coordinates(A, [(p[1] + 20)/.5, (p[0] + 20)/.5], order=1, cval=0).reshape(N_.shape)
    im = ax.imshow(100*Z, origin='lower', extent=(-170, 170, -170, 170), cmap=cm, vmin=0, vmax=3.2, interpolation='bilinear'); ax.set_xlim(170, -170); ax.set_ylim(-170, 170)
    ax.add_patch(Circle((0, 0), 46, fc='#f2f2f2', ec='#d0d0d0', lw=1)); ax.text(0, 0, 'too close\nto the star', ha='center', va='center', color=SOFT, fontsize=9.5)
    e, n = pred[0]*np.sin(np.radians(pred[1])), pred[0]*np.cos(np.radians(pred[1])); ax.add_patch(Circle((e, n), 19, fill=False, ec=ORANGE, lw=2.2)); up = -1 if n < 0 else 1
    ax.text(e, n + up*25, 'predicted place', ha='center', va='bottom' if up > 0 else 'top', fontsize=10.5); ax.text(-e, -n - up*25, 'mirror image', ha='center', va='top' if up > 0 else 'bottom', fontsize=10, color=SOFT)
    ax.set_title(name, loc='left', fontsize=13, fontweight='bold', pad=22); ax.text(0, 1.02, f'Gemini {inst}, 832 nm', transform=ax.transAxes, fontsize=10.5, color=SOFT)
    ax.set_xlabel('thousandths of an arcsecond, east to the left'); ax.set_ylabel('thousandths of an arcsecond, north up') if i == 0 else None; ax.set_xticks([-150, -100, -50, 0, 50, 100, 150]); ax.set_yticks([-150, -100, -50, 0, 50, 100, 150])
    cb = fig.colorbar(im, ax=ax, fraction=.04, pad=.025); cb.outline.set_visible(False); cb.ax.set_title('% of the\nbright star', fontsize=9.5, color=SOFT, pad=8)
q = np.genfromtxt('eclipses.csv', delimiter=',', skip_header=1); ax = fig.add_subplot(gs[1, 0]); b = np.arange(-2.95, 2.96, .1)
for k, c, lab, m_ in ((0, BLUE, 'first dip', 'o'), (1, ORANGE, 'second dip', 's')):
    m = q[:, 1] == k; y = [100*q[m & (np.abs(q[:, 3] - x) < .05), 4].mean() for x in b]; ax.plot(b, y, m_, color=c, ms=5.5, label=f'{lab}, mean of {len(np.unique(q[m][:, 2] + 1e4*q[m][:, 0]))}', mec='white', mew=.6)
ax.set_ylim(99.12, 100.08); ax.set_xlim(-3, 3); ax.grid(color=GRID, lw=.8); ax.set_axisbelow(True); ax.legend(frameon=False, loc='lower left', fontsize=10.5, handletextpad=.3); ax.set_xlabel('hours from the middle of the dip'); ax.set_ylabel('light of HR 8077, %')
ax.set_title('HR 8077: two eclipses every 2.0922 days', loc='left', fontsize=13, fontweight='bold', pad=22); ax.text(0, 1.03, 'TESS 2-minute data, 2022 and 2024', transform=ax.transAxes, fontsize=10.5, color=SOFT)
sub = gs[1, 1].subgridspec(1, 2, wspace=.09); W = 1/err; L = light_time(1.16); lin = np.c_[np.ones(len(tt)), cyc, kind]
fit = lambda y: lin @ np.linalg.lstsq(lin*W[:, None], y*W, rcond=None)[0]
base = fit(tt); axs = []
for j, (lo, hi, lab) in enumerate(((2795, 2826, 'August 2022'), (3530, 3562, 'August 2024'))):
    ax = fig.add_subplot(sub[0, j]); axs.append(ax); m = (tt > lo) & (tt < hi); o = np.argsort(tt[m]); x0 = tt[m].min(); ax.axhline(0, color='#8a8a8a', lw=1.5, ls=(0, (2, 2)), zorder=1)
    for s, c, ls in ((1, BLUE, '-'), (-1.19/1.38, ORANGE, '--')):
        y = 86400*(fit(tt - s*L) + s*L - base); ax.plot(tt[m][o] - x0, y[m][o], color=c, lw=2, ls=ls, zorder=2)
    r = 86400*(tt - base); idx = np.array_split(np.where(m)[0][o], 4)
    for g_ in idx: w = 1/(86400*err[g_])**2; ax.errorbar((tt[g_] - x0).mean(), (w*r[g_]).sum()/w.sum(), 1/np.sqrt(w.sum()), fmt='o', color=INK, ms=7, lw=1.6, mec='white', mew=.8, zorder=3)
    ax.set_ylim(-62, 62); ax.grid(color=GRID, lw=.8); ax.set_axisbelow(True); ax.set_xlabel('days'); ax.text(.03, .97, lab, transform=ax.transAxes, va='top', fontsize=10.5, color=SOFT)
    if j: ax.set_yticklabels([]); ax.spines['left'].set_visible(False); ax.tick_params(axis='y', length=0)
    else: ax.set_ylabel('seconds late, against a constant period')
axs[0].set_title('HR 8077: eclipse times against the wide orbit', loc='left', fontsize=13, fontweight='bold', pad=22); axs[0].text(0, 1.03, 'means of 4 to 6 eclipse times; period and start free in every case', transform=axs[0].transAxes, fontsize=10.5, color=SOFT)
axs[0].plot([], [], color=BLUE, lw=2, label='pair is the companion'); axs[0].plot([], [], color='#8a8a8a', lw=1.5, ls=(0, (2, 2)), label='unrelated pair'); axs[0].plot([], [], color=ORANGE, lw=2, ls='--', label='around the bright star'); axs[0].legend(frameon=False, loc='lower left', fontsize=10, borderaxespad=0.1, handlelength=1.8)
fig.savefig('tmp_fig.png', dpi=110); from PIL import Image; import os
Image.open('tmp_fig.png').convert('RGB').save(sys.argv[1], quality=86, method=6); os.remove('tmp_fig.png'); print(sys.argv[1], os.path.getsize(sys.argv[1]))
