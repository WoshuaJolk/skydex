"""Draws the figure: which mean planes the 46 objects allow (left) and which the others allow (right).
Run:  uv run --with numpy,scipy,matplotlib,pillow python make_figure.py figure.webp"""
import sys
import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from measure import X25, V25, Xd, Vd, poles, normal, INV
from others import J as Jo, r as ro, theirs, ours, i0e

INK, INK2, GRID, ORANGE, BLUE, GREEN, VIOLET = '#191919', '#666666', '#e3e3e3', '#f47230', '#257de0', '#1a8f5a', '#7a4fd0'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11, 'text.color': INK})
x = np.arange(-25, 17.01, .5); y = np.arange(-13, 27.01, .5); GX, GY = np.meshgrid(x, y)       # x = i cos(node), y = i sin(node)
M = np.array([normal(np.hypot(p, q), np.degrees(np.arctan2(q, p))) for p, q in zip(GX.ravel(), GY.ravel())]); gam = np.exp(np.linspace(np.log(4), np.log(40), 45))
def surface(J, r, p):
    """2 dlogL below the best plane, concentration refitted at every plane"""
    f = lambda m, g: g*(J @ m.T) - np.log(i0e(z := g*np.sqrt(np.clip(1 - (r @ m.T)**2, 0, None)))) - z
    L = np.max([np.log((1 - p)[:, None]*np.exp(f(M, g)) + p[:, None]*np.exp(f(INV[None], g))).sum(0) for g in gam], 0); return 2*(L.max() - L).reshape(GX.shape)
fig, ax = plt.subplots(1, 2, figsize=(12.6, 6.7)); fig.subplots_adjust(left=.02, right=.98, bottom=.045, top=.87, wspace=.06); has = np.isfinite(ours); o = np.zeros(46)
for a, title, sets in ((ax[0], 'The 46 objects of the 2025 study', ((*poles(X25, V25), o, ORANGE, 'with their places of 2025 May 5'), (*poles(Xd, Vd), o, BLUE, 'placed where they were found'))),
                       (ax[1], 'Other objects, placed where they were found', ((Jo, ro, theirs, GREEN, '250 objects, as sorted by the entry'), (Jo[has], ro[has], ours[has], VIOLET, '190 of them, as sorted by us')))):
    for R, b in ((10, 22), (20, 152)):
        t = np.linspace(0, 2*np.pi, 300); a.plot(R*np.cos(t), R*np.sin(t), color=GRID, lw=1, zorder=0); a.text(R*np.cos(np.radians(b)), R*np.sin(np.radians(b)), f'{R}°', color=INK2, fontsize=10, ha='center', va='center', bbox=dict(fc='white', ec='none', pad=1), zorder=1)
    a.axhline(0, color=GRID, lw=1, zorder=0); a.axvline(0, color=GRID, lw=1, zorder=0)
    for J, r, p, c, lab in sets:
        Z = surface(J, r, p); a.contourf(GX, GY, Z, levels=[-1, 5.991], colors=[c], alpha=.12); a.contour(GX, GY, Z, levels=[5.991], colors=[c], linewidths=2); k = np.unravel_index(Z.argmin(), Z.shape); a.plot(GX[k], GY[k], 'o', ms=9, mfc=c, mec='white', mew=2, zorder=5)
    q = lambda i, n: (i*np.cos(np.radians(n)), i*np.sin(np.radians(n))); X, P = q(1.6, 107), q(15, 120)
    a.plot(*X, 'X', ms=12, mfc=INK, mec='white', mew=1.5, zorder=6); a.annotate('plane of the planets\n(no tilt)', X, (4.5, -9.6), fontsize=10.5, ha='left', va='center', arrowprops=dict(arrowstyle='-', color=INK2, lw=1), zorder=6)
    a.plot(*P, '*', ms=17, mfc=INK, mec='white', mew=1.2, zorder=6); a.annotate('plane printed in\nthe 2025 study', P, (-23.5, 22.6), fontsize=10.5, ha='left', va='center', arrowprops=dict(arrowstyle='-', color=INK2, lw=1), zorder=6)
    a.legend([plt.Line2D([], [], color=s[3], lw=2, marker='o', ms=8, mec='white') for s in sets], [s[4] for s in sets], loc='upper left', bbox_to_anchor=(-.015, 1.075), ncol=2, frameon=False, fontsize=10, columnspacing=1.2, handletextpad=.5)
    a.set_aspect('equal'); a.set_xlim(-25, 17); a.set_ylim(-13, 26); a.axis('off'); a.set_title(title, loc='left', fontsize=13, fontweight='bold', y=1.075)
    for tx, ty, s, ha, va in ((16.8, .5, 'node 0°', 'right', 'bottom'), (.5, 25.8, 'node 90°', 'left', 'top'), (-24.8, .5, 'node 180°', 'left', 'bottom')): a.text(tx, ty, s, color=INK2, fontsize=10, ha=ha, va=va)
fig.text(.02, .012, 'Outline: planes allowed at 95%. Dot: best plane. Distance from the centre: inclination to the Earth\'s orbit.', color=INK2, fontsize=10)
fig.savefig(sys.argv[1].replace('.webp', '.png'), dpi=115, facecolor='white')
if sys.argv[1].endswith('.webp'):
    from PIL import Image; import os
    p = sys.argv[1].replace('.webp', '.png'); Image.open(p).convert('RGB').save(sys.argv[1], quality=88); os.remove(p)
