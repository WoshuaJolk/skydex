"""Mass against radius: the 2022 result, the new mass, and an ordinary neutron star.

usage: python mass_radius.py DATA_DIR OUT_DIR
mass_radius_2022.csv: 6,000 draws from the 2022 authors' own samples (Zenodo 8232233, xray_only_carbatm.txt, CC BY 4.0)
mass_radius_free.csv: 6,000 draws from the new fit with everything free, distance too (third column: kiloparsecs) with camera errors
"""
import json, sys
import numpy as np
from scipy.ndimage import gaussian_filter
from style import mpl, fig_to_image, save_webp, BG, INK, DIM, BLUE, ORANGE

data, out = sys.argv[1], sys.argv[2]
N = json.load(open(f'{data}/numbers.json')); O = N['mass_radius']; plt = mpl()
R, M = np.linspace(5, 16, 111), np.linspace(0.2, 2.3, 106)


def contours(a, name, col):
    s = np.loadtxt(f'{data}/{name}.csv', delimiter=',', skiprows=1); h = np.histogram2d(s[:, 1], s[:, 0], bins=[M, R])[0]; h = gaussian_filter(h, 3.0 if name.endswith('2022') else 4.5)
    v = np.sort(h.ravel())[::-1]; c = np.cumsum(v) / v.sum(); lev = [v[np.searchsorted(c, q)] for q in (0.95, 0.68)]; x, y = (R[1:] + R[:-1]) / 2, (M[1:] + M[:-1]) / 2
    a.contourf(x, y, h, [lev[0], lev[1], h.max() * 1.01], colors=[col, col], alpha=0.20); a.contourf(x, y, h, [lev[1], h.max() * 1.01], colors=[col], alpha=0.22); a.contour(x, y, h, lev, colors=[col], linewidths=[1.3, 2.2])


fig = plt.figure(figsize=(9, 6.6), dpi=100); a = fig.add_axes([0.085, 0.115, 0.885, 0.71])
fig.text(0.04, 0.945, 'The mass is far less certain than it seemed', fontsize=19, fontweight=600, color=INK, va='center')
fig.text(0.04, 0.898, 'Inner and outer outlines hold 68% and 95% of the probability. Blue assumes about 2.5 kiloparsecs', fontsize=12.5, color=DIM, va='center')
contours(a, 'mass_radius_2022', BLUE); contours(a, 'mass_radius_free', ORANGE)
m0 = N['reference']['lightest precise mass']; a.axhline(m0, color=DIM, lw=1.3, ls=(0, (6, 4)), zorder=1); a.text(15.9, m0 - 0.03, f'lightest neutron star\nweighed precisely: {m0:.2f}', fontsize=11.5, color=DIM, ha='right', va='top', linespacing=1.3)
m, r = O['ordinary']; a.scatter([r], [m], marker='*', s=260, color=INK, edgecolor=BG, lw=1.2, zorder=6); a.annotate(f'ordinary neutron star\n({m} Suns, {r:.0f} km)', (r + 0.12, m), (13.45, 1.375), fontsize=12, color=INK, va='center', linespacing=1.3, bbox=dict(fc=BG, ec='none', alpha=0.75, pad=2), arrowprops=dict(arrowstyle='-', color=DIM, lw=1, shrinkA=2, shrinkB=6))
for x, y, t, col in ((12.05, 0.42, 'published in 2022: 0.77 Suns', BLUE), (5.2, 2.15, 'this work, everything free: 1.32 Suns', ORANGE)): a.text(x, y, t, fontsize=13.5, fontweight=600, color=col, ha='left')
a.set(xlim=(5, 16), ylim=(0.2, 2.25), xlabel='radius (km)'); a.set_ylabel('mass (Suns)'); a.set_yticks([0.4, 0.8, 1.2, 1.6, 2.0]); a.grid(True, axis='y'); a.tick_params(length=0)
save_webp(fig_to_image(fig), f'{out}/mass_radius.webp')
