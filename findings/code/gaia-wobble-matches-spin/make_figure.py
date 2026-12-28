"""Draws the figure from candidates.csv and results.json. Run: uv run --with numpy,matplotlib,pillow python make_figure.py <output.webp>"""
import csv, json, os, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); R = list(csv.DictReader(open(H + '/candidates.csv'))); J = json.load(open(H + '/results.json'))
T = np.array([float(r['wobble_h']) for r in R]); P = np.array([float(r['spin_h']) for r in R]); D = np.array([float(r['gaia_diameter_km']) for r in R]); rng = np.random.default_rng(1)
INK, SOFT, GRID, BLUE, GREY = '#0b0b0b', '#52514e', '#e1e0d9', '#2a78d6', '#b9b7ae'
plt.rcParams.update({'font.size': 12, 'text.color': INK, 'axes.labelcolor': SOFT, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.edgecolor': GRID, 'font.family': 'DejaVu Sans'})
fig, (a, b) = plt.subplots(2, 1, figsize=(8, 8.6), height_ratios=[1.25, 1], facecolor='#fcfcfb')
E = 2 ** ((np.arange(-24, 42) - .5) / 7)                                        # seven bars per factor of two, centred on 0.5, 1 and 2 (each about 5% to either side)
h = np.histogram(T / P, E)[0]; g = np.digitize(D, [10, 30]) * 3 + np.digitize(T, np.quantile(T, [1/3, 2/3])); c = np.zeros(len(h)); N = 4000
for _ in range(N):
    p = P.copy()
    for k in np.unique(g): x = np.where(g == k)[0]; p[x] = P[rng.permutation(x)]
    c += np.histogram(T / p, E)[0] / N
a.bar(E[:-1], h, width=np.diff(E) * .86, align='edge', color=BLUE, label='seen')
a.step(np.r_[E, E[-1]], np.r_[0, c, 0], where='pre', color=SOFT, lw=1.6, label='expected by chance, highest estimate')
a.set_xscale('log'); a.set_xlim(E[0], E[-1]); a.set_xticks([.2, .5, 1, 2, 5, 10, 50], ['0.2', '0.5', '1', '2', '5', '10', '50']); a.minorticks_off()
a.set_xlabel('Wobble period divided by spin period'); a.set_ylabel('Asteroids'); a.legend(frameon=False, loc='upper left', bbox_to_anchor=(.42, .86))
i1, i5, i2 = (np.searchsorted(E, k) - 1 for k in (1, .5, 2)); a.set_ylim(0, h.max() * 1.12)
a.text(E[i1] * .95, h[i1] * .97, 'same as the spin period', ha='right', va='top'); a.text(E[i5] * 1.0, h[i5] + 2.5, 'half the spin\nperiod', ha='center', va='bottom')
a.set_title(f'Wobbles pile up at the spin period and at half of it ({len(R)} asteroids)', loc='left', fontsize=13)
G = [('below_10_km', 'below 10 km'), ('10_to_30_km', '10 to 30 km'), ('above_30_km', 'above 30 km')]
for i, (k, l) in enumerate(G):
    q = J[k]; e = [q['chance_other_asteroids'], q['chance_swapped'], q['chance_swapped_similar_wobble']]
    b.bar(i - .17, q['matches'], .3, color=BLUE, label='seen' if i == 0 else None); b.bar(i + .17, np.mean([min(e), max(e)]), .3, color=GREY, label='expected by chance\n(line: three estimates)' if i == 0 else None)
    b.errorbar(i + .17, np.mean([min(e), max(e)]), yerr=(max(e) - min(e)) / 2, color=SOFT, lw=1.6, capsize=5)
    b.text(i - .17, q['matches'] + 1, str(q['matches']), ha='center', va='bottom')
b.set_xticks(range(3), [f"{l}\n({J[k]['asteroids']} asteroids)" for k, l in G]); b.set_ylabel('Asteroids that match'); b.set_ylim(0, 74); b.legend(frameon=False, loc='upper left')
b.set_title('Matches at half, one or two times the spin, by size', loc='left', fontsize=13)
for x in (a, b): x.spines[['top', 'right']].set_visible(False); x.grid(axis='y', color=GRID, lw=.8); x.set_axisbelow(True); x.set_facecolor('#fcfcfb'); x.tick_params(length=0)
fig.tight_layout(h_pad=2); fig.savefig(H + '/tmp.png', dpi=140); Image.open(H + '/tmp.png').convert('RGB').save(sys.argv[1], 'WEBP', quality=88, method=6); os.remove(H + '/tmp.png')
print('bar at 2:', h[i2], '| bar at 1:', h[i1], 'chance', round(c[i1], 1), '| bar at 0.5:', h[i5], 'from', E[i5].round(3), 'to', E[i5 + 1].round(3), '| outside the plot', len(R) - h.sum())
