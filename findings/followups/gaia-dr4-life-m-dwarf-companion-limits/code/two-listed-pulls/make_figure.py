"""make_figure.py : draws ../../assets/two-listed-pulls/figure.webp from curves.csv and numbers.json (uv run --with matplotlib,numpy,pillow python make_figure.py)"""
import csv, io, json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image

BLUE, ORANGE, INK, SOFT, GRID = '#257de0', '#f47230', '#191919', '#666666', '#e6e6e6'
curve = {}
for r in csv.DictReader(open('curves.csv')):
    curve.setdefault(r['curve'], []).append((float(r['x']), float(r['y'])))
curve = {k: np.array(v).T for k, v in curve.items()}
plt.rcParams.update({'font.size': 11, 'font.family': 'DejaVu Sans', 'text.color': INK, 'axes.labelcolor': INK, 'xtick.color': SOFT, 'ytick.color': SOFT,
                     'axes.edgecolor': '#bbbbbb', 'axes.spines.top': False, 'axes.spines.right': False})
fig, (a, b, c) = plt.subplots(3, 1, figsize=(8, 10.4), dpi=130)

x, y = curve['six visits left out, DENIS J1048-3956']
a.plot(x, y, '-', color=BLUE, lw=1.2, alpha=.5); a.plot(x, y, 'o', color=BLUE, ms=4)
a.plot(x[0], y[0], 'o', color=BLUE, ms=10, mec='white', mew=1.5)
u, v = curve['six visits left out, LP 666-9']
a.plot(u, v, '-', color=ORANGE, lw=1.2, alpha=.6); a.plot(u, v, 's', color=ORANGE, ms=4)
a.set_yscale('log'); a.set_ylim(1e-12, 3)
a.set_yticks([1e-11, 1e-9, 1e-7, 1e-5, 1e-3, 1e-1])
a.text(x[0] + .13, .22, 'without the first six visits: 0.20', va='center')
a.text(2017.0, 1.2e-4, 'DENIS J1048-3956', va='center', weight='bold'); a.text(2016.4, 3e-7, 'LP 666-9', weight='bold', va='bottom')
a.set_ylabel('chance from noise alone'); a.set_xlabel('date of the six visits left out')
a.set_title('The pull on DENIS J1048-3956 rests on its first visits', loc='left', fontsize=12.5, weight='bold')

P, m = curve['limit, early visits with their own noise']
b.plot(P, m, 'o-', color=BLUE, lw=2, ms=4)
old_P = [30, 46, 69, 105, 160, 243, 370, 562, 854, 1299, 1974, 3000]                       # this star in the parent entry, limits_grid.csv (Jupiter masses)
old_m = np.array([.948, .93, .52, .508, .3, .3, .3, .3, .3, .3, .3, .3]) * 317.8
b.plot(old_P, old_m, '-', color='#999999', lw=2)
b.plot(62.7, .352 * 317.8, 'D', color='white', mec=INK, mew=1.5, ms=8)
b.set_xscale('log'); b.set_yscale('log'); b.set_xlim(27, 4500); b.set_ylim(9, 450)
b.set_xticks([30, 100, 300, 1000, 3000]); b.set_xticklabels(['30', '100', '300', '1,000', '3,000']); b.minorticks_off()
b.set_yticks([10, 30, 100, 300]); b.set_yticklabels(['10', '30', '100', '300'])
b.text(600, 105, 'parent entry (95 was the lowest mass it tried)', color=INK, va='bottom', ha='center', fontsize=10)
b.text(730, 29, 'this follow-up', color=INK, va='bottom', fontsize=10)
b.annotate('orbit in the Gaia paper\'s\nmachine-readable table', (62.7, 112), (33, 33), fontsize=10, arrowprops=dict(arrowstyle='-', color=SOFT, shrinkB=6))
b.set_xlabel('period of a planet (days)'); b.set_ylabel('mass (Earths)')
b.set_title('DENIS J1048-3956: lightest planet that is found 9 times in 10', loc='left', fontsize=12.5, weight='bold')

P, g = curve['orbit fit, LP 666-9']
days = json.load(open('numbers.json'))['LP 666-9']['days covered']
c.axvspan(900, days, color='#f3f3f3', lw=0); c.text(days * 1.04, 100, f'grey: shorter than the {days:,} days\nthat Gaia covers', ha='left', va='center', color=INK, fontsize=10)
c.plot(P, g.max() - g, 'o-', color=ORANGE, lw=2, ms=4)
c.set_xscale('log'); c.set_xlim(900, 21000); c.set_ylim(130, -8)
c.set_xticks([1000, 2000, 5000, 10000, 20000]); c.set_xticklabels(['1,000', '2,000', '5,000', '10,000', '20,000']); c.minorticks_off()
c.text(4000, 10, 'all these periods fit equally well', va='top')
c.set_xlabel('period of the orbit (days)'); c.set_ylabel('chi-squared above the best')
c.set_title('LP 666-9: only short periods can be ruled out', loc='left', fontsize=12.5, weight='bold')
for q in (a, b, c):
    q.grid(color=GRID, lw=.7); q.set_axisbelow(True)
fig.tight_layout(h_pad=2)
f = io.BytesIO(); fig.savefig(f, format='png'); f.seek(0)
Image.open(f).convert('RGB').save('../../assets/two-listed-pulls/figure.webp', 'WEBP', quality=88, method=6)
