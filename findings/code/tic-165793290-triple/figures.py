"""Three figures, drawn only from the attached CSV files."""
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
    fig.suptitle('TIC 165793290: ' + title, fontsize=14, fontweight='bold')
    for a in axs:
        a.grid(axis='y', color='#e8ecef')
    return axs


def save(name):
    plt.savefig(R / (name + '.webp'), dpi=126, pil_kwargs={'quality': 90})
    plt.close()


e, c, g = read('events'), read('curve'), read('forecast')
a, b = panels('both eclipses drift together')
seen = c[c.cycle <= 722]
a.plot(seen.triple_btjd, seen.triple_minus_linear_min, color=ink, lw=1.5, label='Refined triple', zorder=1)
for k, color, label in [(0, blue, 'Primary'), (1, orange, 'Secondary')]:
    x = e[e.secondary == k]
    style = dict(fmt='o', ms=3.5, zorder=4) if k == 0 else dict(fmt='s', ms=7, mfc='white', mew=1.3, zorder=3)
    a.errorbar(x.t_mid_btjd, x.linear_oc_min, yerr=x.err_min, color=color, elinewidth=1, label=label, **style)
a.axhline(0, color=soft, lw=1, ls=':')
a.set(title='162 TESS eclipses, 2019–2024', xlabel='BTJD (days)', ylabel='Offset from linear clock (min)', ylim=(-8, 11))
a.legend(ncol=3, loc='upper center')
b.fill_between(g.triple_btjd, g.draws16_minus_linear_min, g.draws84_minus_linear_min, color=blue, alpha=.2, lw=0, label='Middle 68% of draws')
b.plot(g.triple_btjd, g.draws50_minus_linear_min, color=blue, lw=2, label='Median draw')
b.plot(g.triple_btjd, g.triple_minus_linear_min, color=ink, lw=1.5, ls='--', label='Best draw')
b.axhline(0, color=soft, lw=1, ls=':', label='Linear clock')
b.set(title='Primary eclipse forecast, 2027–2029', xlabel='BTJD (days)', ylabel='Offset from linear clock (min)', ylim=(-22, 27))
b.legend(ncol=2, loc='upper center')
save('clock')

v, o, s = read('velocities'), read('outer_curve'), read('sky')
a, b = panels('two looks at the outer orbit')
a.errorbar(v.btjd, v.outer_signal, yerr=v.radial_velocity_error, fmt='o', color=blue, ms=5, mec='white', mew=.6, elinewidth=1, label='48 Gaia velocities')
a.plot(o.btjd, o.refined_outer, color=ink, lw=2, label='Refined orbit')
a.plot(o.btjd, o.mirrored_outer, color=orange, lw=2, ls='--', label='Mirrored orbit')
a.set(title='Velocities not used in the fit', xlabel='BTJD (days)', ylabel='Velocity minus inner orbit (km/s)', ylim=(-16, 24))
a.legend(ncol=3, loc='upper center', columnspacing=1.2, handletextpad=.5)
b.scatter(s.btjd, s.no_orbit_residual_mas, s=30, marker='s', color=orange, edgecolors='white', linewidths=.6, label='No orbit, 1.63 mas scatter')
b.scatter(s.btjd, s.triple_residual_mas, s=30, color=blue, edgecolors='white', linewidths=.6, label='Refined triple, 0.22 mas scatter')
b.axhline(0, color=soft, lw=1, ls=':')
top = np.ceil(s.no_orbit_residual_mas.abs().max())
b.set(title='79 Gaia position measurements (fitted)', xlabel='BTJD (days)', ylabel='Along-scan residual (mas)', ylim=(-top - .5, top + 2))
b.legend(loc='upper center', ncol=2, columnspacing=1.2, handletextpad=.3)
save('evidence')

a, b = panels('the outer period has a long tail')
for i, color, marker in [(0, blue, 'o'), (1, orange, 's')]:
    x = read(f'draws{i}')
    a.hist(x.P_out, bins=np.arange(2050, 4950, 75), histtype='step', color=color, lw=2, label=f'Ensemble {i}')
    b.scatter(x.P_out, x.e_out, s=14, marker=marker, color=color, alpha=.45, edgecolors='none', label=f'Ensemble {i}')
a.set(title='Two independent runs', xlabel='Outer period (days)', ylabel='Saved draws per 75 days')
a.legend(loc='upper right')
b.set(title='Longer period means higher eccentricity', xlabel='Outer period (days)', ylabel='Outer eccentricity')
b.legend(loc='lower right')
save('chain')
