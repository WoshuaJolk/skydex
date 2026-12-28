"""Figure of the page, from profile.csv (made by: check.py profile.csv)."""
import csv, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
INK, SUB, GRID, BAND = '#191919', '#5c5c5c', '#e2e2e2', '#ececec'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 12, 'text.color': INK, 'axes.labelcolor': SUB, 'xtick.color': SUB, 'ytick.color': SUB})
D = {}
for r in csv.DictReader(open('profile.csv')): D.setdefault(r['series'], []).append((float(r['day']), float(r['ratio']), float(r['error'])))
D = {k: np.array(v) for k, v in D.items()}
fig, ax = plt.subplots(2, 1, figsize=(9, 6.6), sharex=True, facecolor='white')
def dots(a, s, c, dx, label, mk='o'):
    x, y, e = D[s].T; a.errorbar(x + dx, y, e, fmt=mk, ms=8, color=c, mec='white', mew=1.2, elinewidth=1.7, label=label, zorder=3)
dots(ax[0], 'BAT 14-50 keV', '#257de0', 0, None)
dots(ax[1], 'MAXI 4-10 keV, box', '#f47230', -.8, 'box photometry'); dots(ax[1], 'MAXI 4-10 keV, image fit', '#00977a', .8, 'image fit (method fixed beforehand)', 's')
for a, t in zip(ax, ('Swift/BAT, 14 to 50 keV, December 2004 to December 2017', 'MAXI, 4 to 10 keV, October 2009 to October 2026, measured in two ways')):
    a.axvspan(-8.35, 8.35, color=BAND, lw=0, zorder=0); a.axhline(1, color='#c9c9c9', lw=1.2, zorder=1); a.axhline(0, color=SUB, lw=1, zorder=1)
    a.set_title(t, loc='left', fontsize=12, color=INK); a.set_ylabel('X-ray flux\n(1 = level outside window)'); a.set_ylim(-.75, 2.25); a.set_yticks([0, 1, 2]); a.set_xlim(-97, 97); a.set_xticks(range(-80, 81, 20)); a.tick_params(length=0)
    for k in a.spines.values(): k.set_visible(False)
ax[0].text(0, 2.18, 'giant in front\n(predicted, 16.7 days)', ha='center', va='top', color=INK, fontsize=10.5)
ax[1].legend(loc='upper left', frameon=False, ncols=2, fontsize=10.5, handletextpad=.3, borderaxespad=0.1, labelcolor=INK)
ax[1].set_xlabel('days from the predicted middle of the eclipse (one orbit is 192.6 days)'); fig.tight_layout(h_pad=1.6)
fig.savefig('figure.webp', dpi=140, pil_kwargs={'quality': 88}); fig.savefig('figure.png', dpi=140)
