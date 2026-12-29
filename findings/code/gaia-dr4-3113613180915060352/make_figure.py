"""Draws the figure from the tables and results.json (run measure.py first).   python make_figure.py OUT.png"""
import sys, json
import numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
R = json.load(open('results.json')); S = pd.read_csv('field_stars.csv').iloc[0]; z = pd.read_csv('ztf_release.csv'); al = pd.read_csv('ztf_alerts.csv'); M = pd.read_csv('colour_models.csv')
BLUE, ORANGE, AQUA, INK, SOFT, GRID = '#257de0', '#f47230', '#00a888', '#191919', '#666666', '#e4e4e4'; year = lambda m: 2000 + (np.asarray(m, float) - 51544.5)/365.25
col, zero = R['colour_term']['r'], R['ztf_others_r']['zero']; c0 = S.ps_g - S.ps_r
change = lambda m: (m + col*c0 - zero - S.ps_r)/(1 - .46*col)          # ZTF r to change on the Pan-STARRS scale; the star reddens by 0.46 mag for each magnitude it dims in r
def nightly(d, m): q = d.assign(m=m, n=np.floor(d.mjd)).groupby('n').agg(t=('mjd', 'mean'), m=('m', 'median')); return year(q.t), change(q.m)
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11, 'text.color': INK, 'axes.edgecolor': GRID, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.labelcolor': SOFT})
fig = plt.figure(figsize=(10, 9.6)); a = fig.add_axes([.07, .50, .915, .37]); b = fig.add_axes([.07, .07, .52, .33])
for ax in (a, b): ax.grid(axis='y', color=GRID, lw=1); ax.set_axisbelow(True); [ax.spines[q].set_visible(False) for q in ('top', 'right', 'left')]; ax.tick_params(length=0)
a.axhline(0, color='#b5b5b5', lw=1.5, zorder=1)
a.fill_between([2010, 2014.2], -S.ps_r_scatter, S.ps_r_scatter, color=INK, lw=0, zorder=2); a.annotate('Pan-STARRS mean,\n2010 to 2014', (2011.2, .03), (2008.2, .43), fontsize=9.5, color=SOFT, ha='center', arrowprops=dict(arrowstyle='-', color='#b5b5b5', lw=.8))
P = [(1998.90, 'SDSS 1998-11-23 r'), (2007.90, 'IGAPS 2007-11-23 r'), (2012.05, 'VPHAS+ January 2012 r2'), (2013.12, 'VPHAS+ 2013-02-14 r'), (2016.01, 'IGAPS 2016-01-06 r')]
a.errorbar([p[0] for p in P], [R['surveys'][p[1]][0] for p in P], [R['surveys'][p[1]][1] for p in P], fmt='s', ms=7, color=BLUE, mec='white', mew=.9, elinewidth=1.3, label='SDSS, IGAPS, VPHAS+ (r)', zorder=4)
g = {float(k): v for k, v in R['gaia'].items()}; a.plot(list(g), [v[0] for v in g.values()], '^', ms=7, color=AQUA, mec='white', mew=.9, label='Gaia (G), half-year medians', zorder=5)
t, y = nightly(z[z.band == 'r'], z[z.band == 'r'].mag); a.plot(t, y, 'o', ms=4, color=ORANGE, alpha=.55, mew=0, label='ZTF (r), nights', zorder=3)
q = al[(al.band == 'r') & (abs(al.reference - R['alert_constant']['r'][0]) < .006)]; F = 10**(-.4*(q.magpsf_corr - 18)) + R['alert_constant']['r'][1]; t, y = nightly(q, 18 - 2.5*np.log10(F)); a.plot(t, y, 'o', ms=4, color=ORANGE, alpha=.55, mew=0, zorder=3)
a.text(2003.3, .12, 'no optical data, 1999 to 2006', ha='center', fontsize=9.5, color=SOFT); a.set_xlim(1997.8, 2027.6); a.set_ylim(1.95, -.18); a.set_yticks([0, .5, 1, 1.5]); a.set_xticks(range(2000, 2027, 5)); a.set_title('Fainter than in 2010 to 2014, magnitudes', loc='left', fontsize=11, color=SOFT); a.legend(loc='lower left', frameon=False, fontsize=10, handletextpad=.4, borderaxespad=.2)
x = np.array([0, 1.85]); mean = lambda k: np.mean(R['models'][k][:2])
L = [('dust R_V 3.1', 'average interstellar dust'), ('star cools, size fixed', 'star that only cools'), ('grey screen', 'grey screen')]
for (k, lab), ls, c in zip(L, ('-', '--', ':'), ('#8a8a8a', '#8a8a8a', '#8a8a8a')): b.plot(x, mean(k)*x, ls, color=c, lw=2, zorder=1)
b.plot(x, R['ratio_alerts']['ratio']*x, color=ORANGE, lw=2, zorder=2)
V = [(v['change'], v['err']) for k, v in R['ztf'].items() if k.startswith('alerts') or float(k.split()[1]) < 2019.4]
b.errorbar([v[0]['r'] for v in V], [v[0]['g'] for v in V], [v[1]['g'] for v in V], [v[1]['r'] for v in V], fmt='o', ms=7, color=ORANGE, mec='white', mew=.9, elinewidth=1.3, zorder=4)
yr = R['ratio_alerts']['ratio']
for v, lab, d in ((yr*1.85, 'this star, %.2f times' % yr, .06), (mean('dust R_V 3.1')*1.85, 'average interstellar dust, 1.31 to 1.38', .0), (mean('star cools, size fixed')*1.85, 'star that only cools, 1.31 to 1.35', -.13), (1.85, 'grey screen, 1.00', 0)): b.text(1.88, v + d, lab, fontsize=10, color=INK, va='center', clip_on=False)
b.set_xlim(0, 1.85); b.set_ylim(0, 2.8); b.set_xticks([0, .5, 1, 1.5]); b.set_yticks([0, 1, 2]); b.set_xlabel('dimming in red light (r), magnitudes'); b.set_title('Dimming in green light (g) against red light, half-year medians of ZTF', loc='left', fontsize=11, color=SOFT)
fig.text(.02, .962, 'A star in Monoceros that held steady, then dimmed by about 1.6 magnitudes', fontsize=14.5, weight='bold'); fig.text(.02, .935, 'Gaia DR4 3113613180915060352. Bars: scatter of similar stars (blue), error of the median (lower panel).', fontsize=10, color=SOFT)
fig.savefig(sys.argv[1], dpi=125, facecolor='white')
