"""Draws the figure. Run: uv run --with numpy,pandas,matplotlib,pillow python make_figure.py"""
import os, numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

BLUE, ORANGE, INK, SOFT = '#257de0', '#f47230', '#191919', '#666666'
cmap = LinearSegmentedColormap.from_list('d', ['#1b64be', '#84b9f3', '#efefef', '#f39a9a', '#dc2c2d'])
plt.rcParams.update({'font.size': 10, 'axes.edgecolor': '#bbbbbb', 'axes.labelcolor': INK, 'xtick.color': SOFT, 'ytick.color': SOFT,
                     'axes.spines.top': False, 'axes.spines.right': False, 'text.color': INK, 'font.family': 'DejaVu Sans'})
s = pd.read_csv('stars.csv').set_index('source_id')
v = pd.concat([pd.read_csv('visits_1.csv'), pd.read_csv('visits_2.csv')])
h, f = pd.read_csv('sdss_halpha.csv'), pd.read_csv('spectra_figure.csv')
fig = plt.figure(figsize=(13, 6.4))
gs = fig.add_gridspec(2, 5, width_ratios=[1, 1, 1, .06, 1.02], height_ratios=[1.1, 1], hspace=.42, wspace=.34, left=.062, right=.985, top=.875, bottom=.09)

for j, i in enumerate(f.source_id.unique()):
    a = fig.add_subplot(gs[0, j])
    t = v[v.star == s.star[i]]
    c = t.bp - t.rp
    k = c.notna()
    lo, hi = np.percentile(c[k], [4, 96])
    p = a.scatter(2010 + t.days[k] / 365.25, t.g[k], c=((c[k] - lo) / (hi - lo)).clip(0, 1), cmap=cmap, s=30, edgecolors='#555555', linewidths=.5, zorder=3)
    a.invert_yaxis()
    a.set_xticks([2015, 2016, 2017, 2018, 2019, 2020])
    a.tick_params(axis='x', labelsize=9)
    a.grid(axis='y', color='#eeeeee', lw=.8)
    a.set_title(f'Gaia DR4 {i}', fontsize=10, loc='left')
    if j == 0:
        a.set_ylabel('Brightness in G (mag)')
    b = fig.add_subplot(gs[1, j])
    q = f[f.source_id == i]
    b.plot(q.wavelength_A, q.flux, color=BLUE, lw=1.8)
    b.axhline(1, color='#bbbbbb', lw=.8, zorder=0)
    b.set_ylim(.5, max(2.8, q.flux.max() * 1.08))
    y = pd.Timestamp('1858-11-17') + pd.Timedelta(days=int(q.mjd.iloc[0]))
    b.set_title(f'Its SDSS spectrum, {y:%B %Y}', fontsize=10, loc='left')
    b.set_xlabel('Wavelength (angstrom)')
    if j == 0:
        b.set_ylabel('Light around H-alpha\n(neighbouring light = 1)')

d = fig.add_subplot(gs[:, 4])
g = h[(h.sn >= 8) & h.ew_A.notna()].groupby(['group', 'source_id']).ew_A.median().reset_index()
rng = np.random.default_rng(4)
for n, x, col, mk in (('list', 0, BLUE, 'o'), ('comparison', 1, ORANGE, 's')):
    q = g[g.group == n]
    y = -q.ew_A.to_numpy()
    d.scatter(x + rng.uniform(-.24, .24, len(y)), y, color=col, marker=mk, s=34, edgecolors='white', linewidths=.8, zorder=3)
d.axhline(0, color='#888888', lw=1, zorder=1)
d.set_xticks([0, 1])
n = g.group.value_counts()
d.set_xticklabels([f'On the list\n({n["list"]} stars)', f'Similar stars, not\non the list ({n["comparison"]})'], color=INK)
d.set_xlim(-.5, 1.5)
d.set_ylabel('Net light in H-alpha (angstrom)')
d.grid(axis='y', color='#eeeeee', lw=.8)
d.set_title('H-alpha in SDSS spectra\n(above 0: emission)', fontsize=10, loc='left')
cb = fig.add_axes([.445, .944, .13, .018])
fig.colorbar(plt.cm.ScalarMappable(cmap=cmap), cax=cb, orientation='horizontal', ticks=[])
cb.text(-.03, .5, 'bluer', transform=cb.transAxes, ha='right', va='center', fontsize=9.5)
cb.text(1.03, .5, "redder  (each star's own range of BP-RP)", transform=cb.transAxes, ha='left', va='center', fontsize=9.5)
fig.text(.062, .953, 'Three stars from the list: redder when brighter', fontsize=11.5, weight='bold', va='center')
out = os.path.join('..', '..', 'assets', os.path.basename(os.path.dirname(os.path.abspath(__file__))))
os.makedirs(out, exist_ok=True)
fig.savefig('figure.png', dpi=130)
from PIL import Image
im = Image.open('figure.png').convert('RGB')
im.save(os.path.join(out, 'figure.webp'), quality=82, method=6)
os.remove('figure.png')
print('figure.webp', im.size, os.path.getsize(os.path.join(out, 'figure.webp')) // 1024, 'KB')
