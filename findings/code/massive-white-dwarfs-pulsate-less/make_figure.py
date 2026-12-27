"""Draws the figure from the attached tables. Run: uv run --with numpy,pandas,matplotlib,pillow python make_figure.py"""
import io, os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np, pandas as pd
from PIL import Image
from shares import *

INK, SOFT, GRID, AXIS = '#191919', '#666666', '#e7e7e7', '#c2c2c2'
BLUE, ORANGE = '#257de0', '#f47230'
SHAPE = {'method 1': 'o', 'method 2': 's', 'method 3': '^'}
SHADE = {'method 1': '#191919', 'method 2': '#666666', 'method 3': '#9a9a9a'}
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11, 'text.color': INK, 'axes.edgecolor': AXIS, 'axes.labelcolor': SOFT, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.spines.top': False, 'axes.spines.right': False})
d = read()
fig = plt.figure(figsize=(11, 9.9), dpi=125, facecolor='white')
top = fig.add_gridspec(1, 2, wspace=.2, left=.07, right=.98, top=.955, bottom=.585)
low = fig.add_gridspec(1, 1, left=.25, right=.98, top=.46, bottom=.065)


def bar(k, n): return np.sqrt((k + .5) / (n + 1) * (1 - (k + .5) / (n + 1)) / n)


a = fig.add_subplot(top[0, 0]); x = measured(d, 'method 1'); mid = np.arange(T_LOW, T_HIGH, STEP) + STEP / 2
for m, c, f, dx, label, at, dark in ((NORMAL, BLUE, 'o', -25, '0.55-0.65\nsolar masses', (11540, 56), '#1a5fb0'), (MASSIVE, ORANGE, 's', 25, '0.70-0.95\nsolar masses', (12420, 23), '#b3440c')):
    n, k = by_temperature(group(x, m)); a.errorbar(mid + dx, 100 * k / n, 100 * bar(k, n), color=c, marker=f, ms=8, lw=2, elinewidth=1.4, mec='white', mew=1); a.text(*at, label, color=dark, va='center')
a.set(xlabel='Temperature (K)', ylabel='Stars that vary strongly (%), before subtraction', ylim=(0, 65), xlim=(9950, 13300), xticks=range(10000, 13001, 1000), xticklabels=[f'{t:,}' for t in range(10000, 13001, 1000)]); a.set_title('Share by temperature (method 1)', loc='left', fontsize=12.5, color=INK)

b = fig.add_subplot(top[0, 1]); e = np.round(np.arange(.45, .951, .05), 2)[:-1]
b.axvspan(*NORMAL, color=BLUE, alpha=.10, lw=0); b.axvspan(*MASSIVE, color=ORANGE, alpha=.10, lw=0)
for m, dx in zip(METHODS, (-.009, 0, .009)):
    x = measured(d, m); s, r = [], []
    for lo in e:
        n, k = by_temperature(group(x, (lo, round(lo + .05, 2)))); s.append(100 * np.mean(k / n)); r.append(100 * np.sqrt(np.sum(bar(k, n)**2)) / len(n))
    b.errorbar(e + .025 + dx, s, r, color=SHADE[m], marker=SHAPE[m], ms=7, ls='none', elinewidth=1.3, mec='white', mew=.8, label=m)
b.set(xlabel='Mass (solar masses)', ylabel='Average share (%), before subtraction', ylim=(0, 27), xlim=(.45, .95)); b.set_title('Share by mass, average over 10,000-13,200 K', loc='left', fontsize=12.5, color=INK)
b.legend(frameon=False, ncol=3, loc='upper right', fontsize=10, handletextpad=.2, columnspacing=1)

c = fig.add_subplot(low[0, 0]); rows, y = [], 0
def line(name, items):
    global y
    rows.append((y + .5 * .27 * (len(items) - 1), name))
    for m, (r, lo, hi) in items:
        c.plot([lo, hi], [y, y], color=SHADE[m], lw=2, solid_capstyle='round'); c.plot(r, y, SHAPE[m], color=SHADE[m], ms=8.5, mec='white', mew=1); y += .27
    y += .33
def cut(lo, hi, methods=METHODS, **kw):
    o = []
    for m in methods: x = measured(d if 'mass' not in kw else d[d.desi_mass > 0], m); r = compare(x[(x.g >= lo) & (x.g < hi)], **kw); o.append((m, (r['ratio'], *r['range95'])))
    return o
line('All stars, G < 18.5', cut(0, 18.51)); line('Brighter, G < 18', cut(0, 18)); line('Fainter, G 18-18.5', cut(18, 18.51))
r = []
for m in METHODS: x = measured(d, m); q = compare(x[(x.desi_type == 'DA') | x.index.isin(outside(x).index)]); r.append((m, (q['ratio'], *q['range95'])))
line('Hydrogen type confirmed\nby a DESI spectrum', r)
line('Temperature and mass\nfrom DESI spectra', cut(0, 18.51, ('method 1', 'method 2'), mass='desi_mass', teff='desi_teff'))
p = pd.read_csv('planted_stars.csv').rename(columns={'teff_planted': 'teff'}); p['strong'] = (p.excess1 >= 12) & (p.score1 > 3); v, rng = [], np.random.default_rng(3)
n, k = by_temperature(group(p, NORMAL)); n2, k2 = by_temperature(group(p, MASSIVE)); v = [np.mean(rng.binomial(n2, k2 / n2) / n2) / np.mean(rng.binomial(n, k / n) / n) for _ in range(2000)]
line('Control: equal pulsation\nplanted at both masses', [('method 1', (np.mean(k2 / n2) / np.mean(k / n), *np.percentile(v, [2.5, 97.5])))])
c.axvline(1, color=AXIS, lw=1.2, zorder=0); c.text(1.008, -.28, 'equally common', color=SOFT, fontsize=10, va='center')
c.set_yticks([r[0] for r in rows], [r[1] for r in rows], color=INK); c.tick_params(axis='y', length=0); c.set_ylim(y - .1, -.45); c.set_xlim(0, 1.25)
c.set_xlabel('Share among massive stars divided by share among normal ones (bars: 95% ranges)'); c.set_title('How much rarer strong pulsation is in the massive stars', loc='left', x=-.33, fontsize=12.5, color=INK)
for q in (a, b): q.grid(axis='y', color=GRID, lw=.8); q.set_axisbelow(True)
c.grid(axis='x', color=GRID, lw=.8); c.set_axisbelow(True)
buf = io.BytesIO(); fig.savefig(buf, format='png'); im = Image.open(buf).convert('RGB')
out = '../../assets/massive-white-dwarfs-pulsate-less/figure.webp'; im.save(out, quality=88, method=6); print(im.size, os.path.getsize(out) // 1024, 'KB'); im.save(os.environ['PREVIEW']) if os.environ.get('PREVIEW') else None
