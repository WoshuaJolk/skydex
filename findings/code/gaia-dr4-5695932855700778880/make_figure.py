"""draws the figure from gaia.csv, asassn_v.csv and skymapper_ratios.json (run measure.py first)
usage: uv run --with numpy,matplotlib,pillow python make_figure.py figure.webp"""
import sys, csv, json
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
BL, OR, INK, GR = '#257de0', '#f47230', '#191919', '#555555'
plt.rcParams.update({'font.size': 10.5, 'axes.edgecolor': '#bbbbbb', 'axes.labelcolor': GR, 'xtick.color': GR, 'ytick.color': GR, 'text.color': INK, 'axes.spines.top': False, 'axes.spines.right': False, 'font.family': 'DejaVu Sans'})
yr = lambda m: 2018 + (np.asarray(m) - 58119)/365.25
g = list(csv.DictReader(open('gaia.csv'))); D = {}
for k in ('star', 'neighbour'):
    t, f, b = np.array([(float(r['mjd_tcb']), float(r['g_flux']), int(r['rejected_ccds'])) for r in g if r['star'] == k]).T
    q = ((t < 58070) | (t > 58300)) & (b == 0); D[k] = (t, 100*f/np.median(f[q]), b == 0)
fig = plt.figure(figsize=(9.6, 9.4), dpi=125); G = fig.add_gridspec(3, 2, hspace=.52, wspace=.24, left=.085, right=.985, top=.905, bottom=.065, height_ratios=[1, 1.15, 1])
def tidy(a): a.grid(axis='y', color='#eeeeee', lw=.8); a.set_axisbelow(True)
def head(a, s): a.set_title(s, loc='left', fontsize=10.5, color=INK, weight='bold', pad=7)

a = fig.add_subplot(G[0, :]); tidy(a); head(a, 'Gaia, every visit from 2014 to 2020')
for k, c, ms, z in (('neighbour', OR, 4, 2), ('star', BL, 5, 3)): t, y, ok = D[k]; a.plot(yr(t[ok]), y[ok], 'o', color=c, ms=ms, mec='white', mew=.5, zorder=z)
a.set_ylim(40, 114); a.set_yticks([50, 75, 100]); a.set_ylabel('% of normal light'); a.set_xlabel('year'); a.set_xlim(2014.7, 2020.2)

a = fig.add_subplot(G[1, :]); tidy(a); head(a, 'The same for 20 to 25 January 2018: both stars, up to eight visits a day')
for k, c, ms in (('neighbour', OR, 6), ('star', BL, 7)):
    t, y, ok = D[k]; j = (t > 58138) & (t < 58144); d = t - 58118; a.plot(d[j & ok], y[j & ok], '-', color=c, lw=1.1, alpha=.45, zorder=2); a.plot(d[j & ok], y[j & ok], 'o', color=c, ms=ms, mec='white', mew=.7, zorder=3)
    if k == 'star': a.plot(d[j & ~ok], y[j & ~ok], 'o', mfc='white', mec=c, ms=ms - .5, mew=1.3, zorder=3)
a.set_ylim(40, 109); a.set_yticks([50, 75, 100]); a.set_xlim(20.2, 26.15); a.set_ylabel('% of normal light'); a.set_xlabel('January 2018, day (UT)')
a.annotate('from 54% to 70%\nin 1.8 hours', (25.262, 69.5), xytext=(24.62, 86), fontsize=9.5, color=INK, ha='center', va='center', arrowprops=dict(arrowstyle='-', color='#888888', lw=.9, shrinkB=5))

a = fig.add_subplot(G[2, 0]); tidy(a); head(a, 'SkyMapper images: star divided by neighbour')
R = json.load(open('skymapper_ratios.json'))
for i, f in enumerate('griz'):
    o = [r for r in R if r['filter'] == f and not r['image'].startswith('20180102')]; e = [r for r in R if r['filter'] == f and r['image'].startswith('20180102')][0]
    a.plot(i + np.linspace(-.2, .2, len(o)), [r['ratio'] for r in o], 'o', color='#8a8a8a', ms=5, mec='white', mew=.6); a.errorbar([i], [e['ratio']], [e['err']], fmt='D', color=BL, ms=8, mec='white', mew=.8, elinewidth=1.4)
a.set_xticks(range(4), ['green (g)', 'red (r)', 'infrared (i)', 'infrared (z)']); a.set_ylim(.07, .27); a.set_xlim(-.45, 3.45); a.set_ylabel('ratio of light')
a.plot([], [], 'D', color=BL, ms=7, label='2 January 2018'); a.plot([], [], 'o', color='#8a8a8a', ms=5, label='other nights, 2014 to 2020'); a.legend(frameon=False, loc='upper left', fontsize=9, handletextpad=.2, borderaxespad=0)

a = fig.add_subplot(G[2, 1]); tidy(a); head(a, 'ASAS-SN: both stars together, by 30 days')
F = {}
for r in csv.DictReader(open('asassn_v.csv')): F.setdefault(r['gaia_dr4'], {}).setdefault(r['cam'], []).append((int(r['night']), float(r['flux_mjy'])))
def bins(k):
    T, Y = [], []
    for v in F[k].values(): v = np.array(v); q = (v[:, 0] < 58058) | (v[:, 0] > 58270); T.append(v[:, 0]); Y.append(100*v[:, 1]/np.median(v[q, 1]))
    T, Y = np.concatenate(T), np.concatenate(Y); o = []
    for x in range(57398, 58390, 30):
        j = (T >= x) & (T < x + 30)
        if j.sum() >= 6: o.append((T[j].mean(), np.median(Y[j]), Y[j].std(ddof=1)/np.sqrt(j.sum())))
    return np.array(o).T
S, N = '5695932855700778880', '5695932855700778496'
for k in F:
    if k not in (S, N): x, y, _ = bins(k); a.plot(yr(x), y, '-', color='#cccccc', lw=1, zorder=1)
x, y, e = bins(S); a.errorbar(yr(x), y, e, fmt='o', color=BL, ms=6, mec='white', mew=.6, elinewidth=1.2, zorder=3)
a.set_ylim(90, 107); a.set_yticks([92, 96, 100, 104]); a.set_xticks([2016, 2017, 2018]); a.set_xlim(2015.95, 2018.85); a.set_ylabel('% of normal light'); a.set_xlabel('year')
a.plot([], [], 'o', color=BL, ms=6, label='the two stars'); a.plot([], [], '-', color='#bbbbbb', lw=1.3, label='10 comparison stars'); a.legend(frameon=False, loc='lower left', fontsize=9, handletextpad=.4, borderaxespad=0)
h = [plt.Line2D([], [], marker='o', ls='', color=c, ms=7) for c in (BL, OR)] + [plt.Line2D([], [], marker='o', ls='', mfc='white', mec=BL, ms=6.5, mew=1.3)]
fig.legend(h, ['the star that faded', 'its neighbour, 2.9 arcsec away', 'visit with rejected detectors'], frameon=False, loc='upper left', bbox_to_anchor=(.075, .968), ncol=3, fontsize=9.5, handletextpad=.2, columnspacing=1.5)
fig.text(.085, .978, 'A star near half its light, changing within hours', fontsize=13.5, weight='bold', va='center')
fig.savefig(sys.argv[1], pil_kwargs=dict(quality=84, method=6) if sys.argv[1].endswith('webp') else {})
