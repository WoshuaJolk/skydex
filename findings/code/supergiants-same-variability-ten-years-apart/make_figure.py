"""Draws the figure from the csv files of this folder (run measure.py first). usage: python make_figure.py OUT.webp"""
import sys
import numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
BLUE, ORANGE, INK, SOFT, GRID = '#257de0', '#f47230', '#191919', '#666666', '#e4e4e4'
plt.rcParams.update({'font.size': 10, 'axes.edgecolor': '#b5b5b5', 'axes.labelcolor': INK, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.titlesize': 10.5, 'axes.titlecolor': INK})
R = pd.read_csv('results.csv'); q = R[R.asas_fade.notna()]; A = pd.read_csv('asas3_bins.csv'); A = A[A.n >= 3]; G = pd.read_csv('gaia_visits.csv'); P = pd.read_csv('hv1004_plates.csv'); yr = lambda t: 2000+(t-1544.5)/365.25; gyr = lambda t: 2000+(t+3652.5)/365.25
f, ax = plt.subplots(2, 2, figsize=(10.5, 8)); a, b, c, d = ax.flat
for x in ax.flat: x.grid(color=GRID, lw=.7); x.set_axisbelow(True)
for g, col, mk, l in (('calm', BLUE, 'o', 'comparison: under 0.35 mag in Gaia, 72 stars'), ('fader', ORANGE, 'D', 'faded 0.5 mag or more in Gaia, 45 stars')):
    s = q[q.group == g]; k = dict(marker=mk, s=38, c=col, edgecolors='white', linewidths=.8, label=l); a.scatter(s.g_scatter, s.asas_scatter, **k); b.scatter(s.gaia_fade, s.asas_fade, **k)
for x in (a,): x.set_xscale('log'); x.set_yscale('log'); x.set_xticks([.05, .1, .2, .4], ['0.05', '0.1', '0.2', '0.4']); x.set_yticks([.05, .1, .2, .4], ['0.05', '0.1', '0.2', '0.4']); x.minorticks_off(); x.set_ylim(.024, .75)
a.set(xlabel='Scatter in Gaia G, 2014-2020 (mag)', ylabel='Scatter in ASAS-3 V, 2000-2009 (mag)', title='Overall variability, ten years apart'); a.legend(frameon=False, fontsize=8.5, loc='lower right', handletextpad=.2, labelcolor=INK)
b.axhline(.7, color=SOFT, lw=1, ls='--'); b.set_xlim(0, 1.32); b.text(1.31, .715, '0.7 mag', color=SOFT, fontsize=8.5, ha='right', va='bottom'); b.set(xlabel='Deepest fade in Gaia G, 2014-2020 (mag)', ylabel='Deepest fade in ASAS-3 V, 2000-2009 (mag)', title='Deepest fade below the median')
s = R[R.name == 'PMMR 116'].star.iloc[0]; x = A[A.star == s]; c.plot(yr(x.t), x.V-x.V.median(), 'D', color=ORANGE, ms=5, mec='white', mew=.6, label='PMMR 116'); x = G[G.star == s]; c.plot(gyr(x.t), x.G-x.G.median(), 'D', color=ORANGE, ms=5, mec='white', mew=.6)
calm = q[(q.group == 'calm') & (q.cloud == 'SMC')].star; m = []
for k in calm: x = A[A.star == k]; m.append(pd.Series((x.V-x.V.median()).values, index=np.floor(x.t/30).astype(int)))
m = pd.concat(m, axis=1); m = m[m.count(axis=1) >= 5].median(axis=1); c.plot(yr(m.index*30+15), m.values, color=BLUE, lw=2, label=f'median of {len(calm)} comparison stars, same Cloud')
c.invert_yaxis(); c.set(xlabel='Year', ylabel='Change from the median (mag)', title='PMMR 116: several fades, deepest in ASAS-3 in mid-2008'); c.set_ylim(1.12, -.62); c.text(2005.2, -.47, 'ASAS-3, V', ha='center', color=SOFT); c.text(2017.5, -.47, 'Gaia, G', ha='center', color=SOFT); c.legend(frameon=False, fontsize=8.5, loc='lower left', labelcolor=INK); c.set_xticks([2000, 2005, 2010, 2015, 2020])
u = P[P.B.notna()]; d.errorbar(u.year, u.B, u.scatter, fmt='D', color=ORANGE, ms=4.5, mec='white', mew=.6, elinewidth=.8, label='measured'); u = P[P.note.str.startswith('not seen')]; d.plot(u.year, u.plate_limit, 'v', color=INK, ms=8, label='not on the plate (image checked): fainter than this'); d.set_ylim(18.0, 14.1); d.set_xticks(range(1944, 1955, 2)); d.set(xlabel='Year', ylabel='Blue magnitude (B)', title='HV 1004 on Harvard plates: faint about every two years'); d.legend(frameon=False, fontsize=8.5, loc='lower left', labelcolor=INK)
plt.tight_layout(h_pad=2, w_pad=2); plt.savefig(sys.argv[1], dpi=130, **({'pil_kwargs': dict(quality=88)} if sys.argv[-1].endswith('webp') else {}))
