"""Draws the figure from the attached tables: uv run --with numpy,scipy,matplotlib,pillow python make_figure.py out.webp 97   (97: the 99 percent level printed by 'check_orbit.py gaia')"""
import sys; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from check_orbit import *
BLUE, ORANGE, INK, SOFT, GRID = '#257de0', '#f47230', '#191919', '#666666', '#e4e4e4'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'text.color': INK, 'axes.labelcolor': INK, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.edgecolor': '#bbbbbb', 'axes.spines.top': False, 'axes.spines.right': False})
seven = np.delete(np.arange(8), 3); new = fit(seven, 3.76639, 29, 29)[1]; old = fit(np.arange(8), 3.46188, 21, 36)[1]
def m(p): a, b = sky(p); return np.hypot(a - E, b - N)
fig = plt.figure(figsize=(11, 6.2), facecolor='white'); g = fig.add_gridspec(2, 2, width_ratios=[1.15, 1], hspace=.5, wspace=.2, left=.165, right=.975, top=.87, bottom=.095)
ax = fig.add_subplot(g[:, 0]); y = -np.arange(12.) - (np.arange(12) > 7)*.9; a, b = m(new), m(old)
ax.hlines(y, a, b, color=GRID, lw=2, zorder=1); ax.scatter(b, y + .13, s=62, marker='D', color=ORANGE, ec='white', lw=1.2, zorder=3, label='3.4619 days, fitted to the 8 published places'); ax.scatter(a, y - .13, s=72, color=BLUE, ec='white', lw=1.2, zorder=4, label='3.7664 days, fitted to 7 of them (not 2021-03-28)')
ax.set_yticks(y, [f'{d}  {r["source"].replace(" NIRC2", "").replace(" STIS", "").replace(" WFC3", "").replace("occultation", "star dip")}' for d, r in zip(day, R)], color=INK); ax.tick_params(axis='y', length=0); ax.set_xlim(-4, 175); ax.set_ylim(-12.6, .7); ax.grid(axis='x', color=GRID, lw=.8); ax.set_axisbelow(True)
ax.set_xlabel('Distance between the seen and the calculated place (mas)'); ax.axhline(-7.95, color='#bbbbbb', lw=.8); ax.text(174, -8.3, 'below: Keck nights in neither fit', ha='right', va='center', fontsize=9, color=SOFT)
ax.set_title('Where the moon was seen, against two orbits', loc='left', fontsize=11, pad=44); ax.legend(loc='lower left', bbox_to_anchor=(-.02, 1.0), frameon=False, fontsize=9, handletextpad=.3, labelspacing=.35)
ax = fig.add_subplot(g[0, 1]); F = np.arange(1/5.5, 1/2.6, 2e-5); o = gain(bases(F), yg); ax.plot(1/F, o, color=INK, lw=.6)
for P, c in ((new[1], BLUE), (old[1], ORANGE)): ax.axvline(P, color=c, lw=6, alpha=.28, zorder=0)
L99 = float(sys.argv[2]); ax.axhline(L99, color=SOFT, lw=1, ls='--'); ax.text(5.48, L99 + 2, '1 in 100 shuffled sets', ha='right', fontsize=8.5, color=SOFT); ax.text(new[1] + .06, 112, '3.766', color=INK, fontsize=9.5); ax.text(old[1] - .06, 112, '3.462', color=INK, fontsize=9.5, ha='right')
ax.set_xlim(2.6, 5.5); ax.set_ylim(0, 124); ax.set_xlabel('Period (days)'); ax.set_ylabel('Fall of chi-squared'); ax.set_title('Gaia alone: which period?', loc='left', fontsize=11)
ax = fig.add_subplot(g[1, 1]); x = (moon(new, G['t_tdb'])*al).sum(1)*G['mas_per_km']; c = np.linalg.lstsq(np.column_stack([J, x])/s[:, None], G['al_residual_mas']/s, rcond=None)[0]; r = G['al_residual_mas'] - J @ c[:6]; q = np.array([-95, 95])
ax.axhline(0, color=GRID, lw=1); ax.errorbar(x, r, yerr=s, fmt='none', ecolor='#c9c9c9', lw=1, zorder=1); ax.scatter(x, r, s=26, color=BLUE, ec='white', lw=.7, zorder=3); ax.plot(q, c[6]*q, color=INK, lw=1.4, zorder=2); ax.set_xlim(-97, 97); ax.set_ylim(-12, 12)
ax.set_xlabel('Moon\'s calculated place along the scan (mas)'); ax.set_ylabel('Huya\'s shift (mas)'); ax.set_title('Gaia: Huya\'s light shifts towards the moon', loc='left', fontsize=11)
fig.savefig(sys.argv[1].replace('.webp', '.png'), dpi=130); from PIL import Image; Image.open(sys.argv[1].replace('.webp', '.png')).convert('RGB').save(sys.argv[1], quality=88, method=6)
