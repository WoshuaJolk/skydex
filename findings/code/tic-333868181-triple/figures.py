"""Three figures, drawn only from the attached CSV and JSON files."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

R = Path(__file__).resolve().parent
read = lambda n: pd.read_csv(R / (n + '.csv'))
blue, orange, ink, soft = '#257de0', '#f47230', '#1f2a33', '#66737d'
plt.rcParams.update({'font.size': 10, 'font.family': 'DejaVu Sans', 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#b9c3ca', 'text.color': ink,
                     'axes.labelcolor': ink, 'xtick.color': soft, 'ytick.color': soft, 'axes.titleweight': 'bold', 'axes.titlesize': 11,
                     'axes.axisbelow': True, 'legend.frameon': False, 'legend.fontsize': 9})


def panels(title):
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 4.6), layout='constrained')
    fig.suptitle('TIC 333868181: ' + title, fontsize=14, fontweight='bold')
    for a in axs:
        a.grid(axis='y', color='#e8ecef')
    return axs


def save(name):
    plt.savefig(R / (name + '.webp'), dpi=126, pil_kwargs={'quality': 90})
    plt.close()


e, c, g, r = read('events'), read('curve'), read('forecast'), json.loads((R / 'results.json').read_text())
KIND = [(0, blue, 'o', 'Primary'), (1, orange, 's', 'Secondary')]

a, b = panels('the two kinds of eclipse drift differently')
for k, color, mark, label in KIND:
    x, y = e[e.secondary == k], c[(c.secondary == k) & (c.triple_btjd < 3750)]
    a.plot(y.triple_btjd, y.triple_minus_linear_min, color=color, lw=1.3, alpha=.75, zorder=1)
    a.scatter(x.t_mid_btjd, x.linear_oc_min, color=color, marker=mark, s=24, edgecolors='white', linewidths=.6, label=label, zorder=3)
a.plot([], [], color=soft, lw=1.3, label='Triple, best draw')
a.axhline(0, color=soft, lw=1, ls=':')
low, high = e.linear_oc_min.min(), e.linear_oc_min.max()
a.set(title='58 TESS eclipses, 2019–2024', xlabel='BTJD (days)', ylabel='Offset from linear clock (min)', ylim=(low - 2, high + 4))
a.legend(ncol=3, loc='upper center', columnspacing=1.2, handletextpad=.5)
b.fill_between(g.map_btjd, g.draws16_minus_linear_min, g.draws84_minus_linear_min, color=blue, alpha=.3, lw=0, label='Middle 68% of 128 draws')
b.plot(g.map_btjd, g.map_minus_linear_min, color=ink, lw=1.5, label='Best draw (MAP)')
b.axhline(0, color=soft, lw=1, ls=':', label='Linear clock')
top = max(g.draws84_minus_linear_min.max(), 0)
b.set(title='Primary eclipse forecast, 2027–2029', xlabel='BTJD (days)', ylabel='Offset from linear clock (min)', ylim=(min(g.draws16_minus_linear_min.min(), 0) - 2, top + 5))
b.legend(ncol=2, loc='upper center')
save('clock')

a, b = panels('light travel time alone is not enough')
for k, color, mark, label in KIND:
    x = e[e.secondary == k]
    a.scatter(x.t_mid_btjd, x.dynamical_min, color=color, marker=mark, s=24, edgecolors='white', linewidths=.6, label=f'Dynamical, {label.lower()}', zorder=3)
a.scatter(e.t_mid_btjd, e.light_travel_min, color=ink, marker='^', s=18, label='Light travel time', zorder=2)
a.axhline(0, color=soft, lw=1, ls=':')
top = max(e.dynamical_min.max(), e.light_travel_min.max())
a.set(title='Effects in the best draw, at the 58 eclipses', xlabel='BTJD (days)', ylabel='Shift after its own clock (min)', ylim=(min(e.dynamical_min.min(), e.light_travel_min.min()) - 1, top * 1.45))
a.legend(ncol=2, loc='upper center', columnspacing=1.2, handletextpad=.4)
S = r['scores']
bars = [('Linear clock', r['clocks']['linear']['chi2']), ('Light travel time,\nany orbit', r['clocks']['ltte_any_orbit']['chi2']),
        ('Same, two\neclipse periods', r['clocks']['ltte_any_orbit_two_periods']['chi2']), ('Full triple,\nno relativity, refitted', S['triple_no_relativity_refitted']['timing_chi2']), ('Full triple,\nbest draw', S['triple_map_0']['timing_chi2'])]
y = np.arange(len(bars))[::-1]
b.grid(False)
b.barh(y, [v for _, v in bars], color=[soft, orange, orange, blue, blue], height=.6)
for i, (_, v) in zip(y, bars):
    b.text(v * 1.12, i, f'{v:,.0f}', va='center', fontweight='bold')
b.set_yticks(y, [k for k, _ in bars])
b.set(xscale='log', xlim=(10, 60000), title='Misfit of the 58 eclipse times (lower is better)', xlabel='χ² with formal errors, log scale')
save('dynamics')

s, n = read('sky'), json.loads((R / 'nodes.json').read_text())
a, b = panels('the sky orbit and its mirror image')
a.scatter(s.btjd, s.no_orbit_residual_mas, s=30, marker='s', color=orange, edgecolors='white', linewidths=.6, label=f'No orbit, {s.no_orbit_residual_mas.std():.2f} mas scatter')
a.scatter(s.btjd, s.triple_residual_mas, s=30, color=blue, edgecolors='white', linewidths=.6, label=f'Triple, {s.triple_residual_mas.std():.3f} mas scatter')
a.axhline(0, color=soft, lw=1, ls=':')
top = s.no_orbit_residual_mas.abs().max()
a.set(title='72 Gaia position measurements (fitted)', xlabel='BTJD (days)', ylabel='Along-scan residual (mas)', ylim=(-top * 1.1, top * 1.5))
a.legend(loc='upper center', ncol=2, columnspacing=1.2, handletextpad=.3)
d = pd.concat([read('draws0'), read('draws1')])
b.hist([d.beta_G[d.node == 0], d.beta_G[d.node == 1]], bins=np.linspace(0, .36, 73), stacked=True, color=[blue, orange],
       label=[f'Node 0, {1 - n["share_pooled"]:.0%} of draws', f'Mirror node, {n["share_pooled"]:.0%}'])
b.axvline(n['median_dwarf_light_share'], color=ink, lw=1.5, ls='--', label=f'Expected for a 0.25-sun dwarf, {n["median_dwarf_light_share"]:.1%}')
b.set(title='How much light must the third star give?', xlabel="Third star's share of the Gaia light", ylabel='Saved draws')
b.legend(loc='upper center')
save('nodes')
