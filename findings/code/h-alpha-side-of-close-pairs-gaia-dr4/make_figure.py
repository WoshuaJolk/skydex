"""Draws the figure from the tables in this folder.   uv run --with numpy --with pandas --with matplotlib --with pillow python make_figure.py OUT.webp"""
import sys, io, numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
BLUE, ORANGE, GREY, INK, SOFT = '#257de0', '#f47230', '#9a9a9a', '#191919', '#5c5c5c'
plt.rcParams.update({'font.size': 10.5, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#b5b5b5', 'text.color': INK, 'axes.labelcolor': INK, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.titlesize': 11, 'axes.titleweight': 'bold', 'axes.titlelocation': 'left'})
R = lambda f: pd.read_csv(f, dtype={'gaia_dr4_id': str}); e, k, t = R('emission_pairs.csv'), R('control_pairs.csv'), R('truth_cases.csv'); k = k[k.clean == 1]; V = pd.read_csv('visits_emission.csv')
fig, ax = plt.subplots(2, 2, figsize=(11, 8.6)); fig.subplots_adjust(hspace=.30, wspace=.24, left=.075, right=.985, top=.945, bottom=.075)
def visits(a, gid, col, title, note):
    n = e.index[e.gaia_dr4_id == gid][0]; r = e.loc[n]; g = V[V['row'] == n]; p = g['shift'].values - np.median(g['shift']); s = np.radians(g.scan_deg.values); ok = abs(p) < 8 * 1.48 * np.median(abs(p)); p, s = p[ok], s[ok]
    w, v = r.sep_mas * np.cos(s - np.radians(r.pa_deg)), r.sep_mas * np.sin(s - np.radians(r.pa_deg)); a.axhline(0, color='#dddddd', lw=1, zorder=0); a.scatter(w, p, s=14, color=col, alpha=.35, lw=0)
    for x, y, c, mk, z in ((v, p - r.b2 * w, GREY, 's', 3), (w, p, col, 'o', 4)):
        b = np.array_split(np.argsort(x), 7); X, Y, E = [np.array([f(q) for q in b]) for f in (lambda q: x[q].mean(), lambda q: np.median(y[q]), lambda q: 1.25 * y[q].std() / len(q) ** .5)]; a.errorbar(X, Y, E, fmt=mk, color=c, ms=7, mec='white', mew=1.2, lw=1.6, zorder=z)
    x = np.array([-r.sep_mas, r.sep_mas]); a.plot(x, r.b2 * x, color=col, lw=2); a.set_title(title); a.set_xlabel('How far the fainter star leads along the scan (mas)'); a.set_ylabel('Shift of H-alpha (mas × line height)')
    a.text(*note, 'large dots: the pair, in 7 bins\ngrey squares: pair turned by 90°,\nafter removing the fitted slope', transform=a.transAxes, fontsize=9.3, color=SOFT, va='top'); q = np.percentile(abs(p), 99) * 1.1; a.set_ylim(-q, q)
visits(ax[0, 0], '5864320033538103808', ORANGE, '[SLN74] 949: toward the star listed as fainter', (.03, .97)); visits(ax[0, 1], '464601391399372800', BLUE, 'DR4 464601391399372800: toward the brighter star', (.53, .97))
a = ax[1, 0]; m = e[e.measured == 1]; a.axhline(0, color='#dddddd', lw=1, zorder=0); a.axvline(0, color='#dddddd', lw=1, zorder=0); a.plot([-.2, .2], [-.2, .2], color='#cccccc', lw=1, zorder=0)
a.scatter(k.b1, k.b2, s=12, color=GREY, lw=0, alpha=.7)
for sd, c in (('brighter', BLUE), ('fainter', ORANGE)):
    q = m[m.stronger == sd]; o = q.delta_g >= .6; a.scatter(q.b1[~o], q.b2[~o], s=30, fc='white', ec=c, lw=1.5, zorder=3); a.scatter(q.b1[o], q.b2[o], s=34, color=c, ec='white', lw=.8, zorder=4)
a.set_xscale('symlog', linthresh=.01, linscale=.8); a.set_yscale('symlog', linthresh=.01, linscale=.8); T = [-.1, -.01, 0, .01, .1]
for f in (a.set_xticks, a.set_yticks): f(T, [str(x).replace('-', '−') for x in T])
a.set_xlim(-.22, .22); a.set_ylim(-.22, .22); a.set_xlabel('First analysis: shift × line height, per mas of separation'); a.set_ylabel('Second analysis: the same'); a.set_title('112 pairs with emission, 234 without')
a.text(.485, .03, '← toward the brighter star', transform=a.transAxes, color=SOFT, fontsize=9.3, ha='right'); a.text(.515, .03, 'toward the fainter star →', transform=a.transAxes, color=SOFT, fontsize=9.3); [a.annotate(nm, (e.b1[e.gaia_dr4_id == g].iloc[0], e.b2[e.gaia_dr4_id == g].iloc[0]), xy, textcoords='offset points', fontsize=9, color=INK, ha='left', va='center', arrowprops=dict(arrowstyle='-', color='#b5b5b5', lw=.9, shrinkA=0, shrinkB=4)) for nm, g, xy in (('[SLN74] 949', '5864320033538103808', (-86, 14)), ('[B60] +63 358', '511918290185716992', (0, -44)))]; h = [plt.Line2D([], [], marker='o', ls='', color=INK, ms=6), plt.Line2D([], [], marker='o', ls='', mfc='white', mec=INK, mew=1.5, ms=6), plt.Line2D([], [], marker='o', ls='', color=GREY, ms=4)]; a.legend(h, ['listed 0.6 mag or more apart', 'closer in brightness', 'pairs without emission'], frameon=False, fontsize=9, loc='upper left', handletextpad=.2, borderaxespad=.1)
a = ax[1, 1]; a.axvline(0, color='#b5b5b5', lw=1, zorder=0); STY = ((1, .27, '#1d1d1d', 'o'), (2, .09, '#5f5f5f', 'D'), (3, -.09, '#8d8d8d', '^'), (4, -.27, '#b0603a', 's'))
t = t.set_index('system').loc[['nu Gem', 'beta Cep', 'WR 146', 'WR 86']].reset_index(); W = lambda x: (x + 180) % 360 - 180
for i, r in t.iterrows():
    y = 3 - i; lo, hi = r.published_pa_low - r.published_pa, r.published_pa_high - r.published_pa; a.plot([lo - .5, hi + .5], [y, y], color='#d6d6d6', lw=30, solid_capstyle='butt', zorder=1)
    for n, d, c, mk in STY:
        if r[f'pa{n}'] == r[f'pa{n}']: a.errorbar(W(r[f'pa{n}'] - r.published_pa), y + d, xerr=r[f'pa{n}_err'], fmt=mk, color=c, ms=6.5, mec='white', mew=.9, lw=1.6, zorder=3)
a.set_yticks([3, 2, 1, 0], [f'{r.system}\n{r.published_sep_mas} mas'.replace('about ', '~').replace(' to ', '–') for r in t.itertuples()], color=INK, fontsize=9.5); a.set_ylim(-.62, 4.1); a.set_xlim(-103, 38); a.set_xlabel('Measured minus published direction (degrees)'); a.set_title('Four known systems, outside the 112')
h = [plt.Line2D([], [], marker=mk, ls='', color=c, ms=6) for n, d, c, mk in STY] + [plt.Line2D([], [], color='#d6d6d6', lw=8)]; a.legend(h, ['analysis 1', 'analysis 2', 'analysis 3', 'analysis 4', 'published range'], frameon=False, fontsize=9, loc='upper left', borderaxespad=.1)
a.text(-83, .12, 'pair too wide for\nthis simple fit', fontsize=9, color=SOFT, ha='center', va='center'); a.text(-24, 1.93, 'axis only', fontsize=9, color=SOFT, ha='right', va='center')
b = io.BytesIO(); fig.savefig(b, dpi=125, facecolor='white'); Image.open(b).convert('RGB').save(sys.argv[1], 'WEBP', quality=84, method=6)
