"""Three figures, drawn only from the attached CSV files."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

R = Path(__file__).resolve().parent
read = lambda n: pd.read_csv(R / (n + '.csv'))
blue, orange, green, ink, soft = '#257de0', '#f47230', '#14866d', '#1f2a33', '#66737d'
plt.rcParams.update({'font.size': 10, 'font.family': 'DejaVu Sans', 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#b9c3ca', 'text.color': ink,
                     'axes.labelcolor': ink, 'xtick.color': soft, 'ytick.color': soft, 'axes.titleweight': 'bold', 'axes.titlesize': 11,
                     'axes.axisbelow': True, 'legend.frameon': False, 'legend.fontsize': 9})


def panels(title):
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 4.6), layout='constrained')
    fig.suptitle('V1355 Aql (TIC 93316328): ' + title, fontsize=14, fontweight='bold')
    for a in axs:
        a.grid(axis='y', color='#e8ecef')
    return axs


def save(name):
    plt.savefig(R / (name + '.webp'), dpi=126, pil_kwargs={'quality': 90})
    plt.close()


e, c, g, h = read('events'), read('chart'), read('forecast'), read('archive_test')
a, b = panels('eclipses shift, but only four sectors sample it')
line = c[c.mode0_oc_min.notna()]
a.plot(line.btjd, line.mode0_oc_min, color=ink, lw=1.5, label='Mode 0 triple (best draw)', zorder=1)
for k, color, label in [(0, blue, 'Primary'), (1, orange, 'Secondary')]:
    x = e[e.secondary == k]
    a.scatter(x.t_mid_btjd, x.linear_oc_min, s=14 if k == 0 else 34, color=color if k == 0 else 'none', edgecolors=color, linewidths=.8, marker='os'[k], label=label, zorder=4 - k)
a.axhline(0, color=soft, lw=1, ls=':')
a.set(title='361 TESS eclipses, 2019–2024', xlabel='BTJD (days)', ylabel='Offset from linear clock (min)', ylim=(-6, 9))
a.legend(ncol=3, loc='upper center', columnspacing=1.2, handletextpad=.5)
t = g.linear_btjd
b.fill_between(t, g.mode0_draws16_minus_linear_min, g.mode0_draws84_minus_linear_min, color=blue, alpha=.2, lw=0, label='Mode 0, middle 68% of draws')
b.plot(t, g.mode0_map_minus_linear_min, color=ink, lw=1.5, ls='--', label='Mode 0, best draw (MAP)')
b.plot(t, g.mode0_archive_anchored_minus_linear_min, color=green, lw=2, label='Mode 0, tied to 1995–2005 minima')
b.plot(t, g.quadratic_minus_linear_min, color=orange, lw=1.5, ls='-.', label='Quadratic clock')
b.axhline(0, color=soft, lw=1, ls=':', label='Linear clock')
b.set(title='Primary eclipse forecast, 2027–2029', xlabel='BTJD (days)', ylabel='Offset from linear clock (min)', ylim=(-3, 58))
b.legend(loc='upper left')
save('clock')

s, k = read('sky'), read('aliases')
a, b = panels('Gaia sees the orbit and picks the period')
a.scatter(s.btjd, s.no_orbit_residual_mas, s=30, marker='s', color=orange, edgecolors='white', linewidths=.6, label=f'No orbit, {s.no_orbit_residual_mas.std(ddof=0):.2f} mas')
a.scatter(s.btjd, s.mode0_residual_mas, s=30, color=blue, edgecolors='white', linewidths=.6, label=f'Mode 0 triple, {s.mode0_residual_mas.std(ddof=0):.2f} mas')
a.axhline(0, color=soft, lw=1, ls=':')
top = np.ceil(s.no_orbit_residual_mas.abs().max())
a.set(title='128 Gaia position measurements (fitted)', xlabel='BTJD (days)', ylabel='Along-scan residual (mas)', ylim=(-top, top + .7))
a.legend(loc='upper center', ncol=2, columnspacing=1.2, handletextpad=.3)
b.plot(k.period_d, k.eclipses_chi2, color=blue, lw=1.5, label='Eclipses alone, with a period change')
b.plot(k.period_d, k.gaia_chi2, color=orange, lw=1.5, ls='--', label='Gaia alone')
for x, name in [(422, '422 d'), (200.4, '200 d'), (131.7, '132 d')]:
    b.annotate(name, (x, 128 if x > 400 else 165), xytext=(x, 78), ha='center', arrowprops=dict(arrowstyle='-', color=soft, lw=.8))
b.set(xscale='log', yscale='log', title='Low values fit better', xlabel='Trial outer period (days)', ylabel='Best chi-square', ylim=(60, 60000), xlim=(60, 1500))
b.set_xticks([60, 100, 200, 422, 1000], ['60', '100', '200', '422', '1000'])
b.minorticks_off()
b.legend(loc='upper center', ncol=1)
save('evidence')

a, b = panels('what is not settled')
d = read('draws0')
a.scatter(d.P_out, d.Pdot_d_per_cycle * 1e10, s=14, color=blue, alpha=.45, edgecolors='none', label='Mode 0 draws (TESS and Gaia)')
m = d.loc[d.logp.idxmax()]
a.scatter(m.P_out, m.Pdot_d_per_cycle * 1e10, s=110, marker='*', color=ink, label='Best draw (MAP)', zorder=4)
v = pd.read_json(R / 'anchored.json', typ='series')
a.scatter(v.P_out, v.Pdot_d_per_cycle * 1e10, s=70, marker='D', color=green, label='Tied to 1995–2005 minima', zorder=4)
a.set(title='Fitted period change against outer period', xlabel='Outer period (days)', ylabel='Period change (10⁻¹⁰ days per cycle)', ylim=(-2, 33))
a.legend(loc='upper right')
assert len(h) == 12 and h.used.eq(1).all()
x = h.sort_values("hjd_utc").reset_index(drop=True)
b.fill_between(x.index, x['mode0_draws16_residual_min'], x['mode0_draws84_residual_min'], color=blue, alpha=.2, lw=0, label='Mode 0, middle 68% of draws')
b.plot(x.index, x.mode0_residual_min, color=ink, lw=1.2, ls='--', marker='o', ms=4, label='Mode 0, best draw (MAP)')
b.errorbar(x.index, x.anchored_residual_min, yerr=x.err_min, fmt='D', color=green, ms=2.2, capsize=3, elinewidth=1, label='Mode 0, tied to these minima')
b.axhline(0, color=soft, lw=1, ls=':')
b.set(title='Published minima, 1995–2005', xlabel='HJD − 2400000 (chronological order, uneven intervals)',
      ylabel='Observed minus predicted (min)', ylim=(-370, 190))
b.set_xticks(x.index, [f'{t - 2400000:.1f}' for t in x.hjd_utc], rotation=55, ha='right', fontsize=8)
b.legend(loc='upper left', ncol=1)
save('limits')
