"""figure.webp from the tables in this folder: python make_figure.py out.webp"""
import sys, csv, numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from orbit import delay, P_IN, T_PAIR
BLUE, INK, GREY, HAIR = '#257de0', '#191919', '#666666', '#e4e4e4'; P = 664.79; T3 = 2460063.0; PUB, T3_PUB = 667.354, 2460062.966
col = lambda f: {k: np.array([r[k] for r in csv.DictReader(open(f))]) for k in next(csv.reader(open(f)))}
plt.rcParams.update({'font.size': 13, 'font.family': 'DejaVu Sans', 'text.color': INK, 'axes.labelcolor': GREY, 'xtick.color': GREY, 'ytick.color': GREY})
g = col('gaia_transits.csv'); tg, y = g['bjd_tdb'].astype(float), g['g_mag'].astype(float); ph = 2*np.pi*(tg-delay(tg)-T_PAIR)/P_IN
X = np.column_stack([np.ones(len(tg))]+[q(n*ph) for n in range(1, 5) for q in (np.cos, np.sin)]); u = np.ones(len(y), bool)
for _ in range(6): r = y-X@np.linalg.lstsq(X[u], y[u], rcond=None)[0]; s = 1.4826*np.median(np.abs(r[u])); u = np.abs(r) < 4*s
d = col('tess_dip.csv'); tt, f = d['bjd_tdb'].astype(float), d['relative_flux'].astype(float); q = np.abs(tt-T3); f = f-np.median(f[(q > .55) & (q < 1.2)]); b = np.floor(tt*24)
tt, f = (np.array([v[b == k].mean() for k in np.unique(b)]) for v in (tt, f))
a = col('asassn_visits.csv'); keep = a['images'].astype(int) >= 2; ta, ra, ea, fl = (a[k].astype(float)[keep] for k in ('bjd_tdb', 'fainter_mag', 'err_mag', 'flagged'))
grid = np.linspace(-.8, .8, 400); shape = np.exp(-np.abs(grid/.262)**2.6)
fig, axes = plt.subplots(4, 1, figsize=(9.6, 11.6), sharex=True, sharey=True)
def panel(ax, k, title, t, m, e=None, flag=None, depth=55, size=8):
    T = T3+k*P; x = t-T; w = (x > -4.2) & (x < 9.7); ax.axhline(0, color=HAIR, lw=1, zorder=0)
    if depth: ax.plot(grid, depth*shape, color='#a8a8a8', lw=2, zorder=1)
    if e is not None: ax.errorbar(x[w], m[w], e[w], fmt='none', ecolor=BLUE, elinewidth=1.2, alpha=.55, zorder=2)
    o = w if flag is None else w & (flag == 0); ax.plot(x[o], m[o], 'o', ms=size, color=BLUE, mec='white', mew=1 if size > 5 else 0, zorder=3)
    if flag is not None: o = w & (flag > 0); ax.plot(x[o], m[o], 'o', ms=size, mfc='white', mec=BLUE, mew=1.5, zorder=3)
    old = T3_PUB+k*PUB-T
    if k and -4 < old < 6.5: ax.axvspan(old-k*.691, old+k*.691, color='#f1f1f1', lw=0, zorder=-1); ax.axvline(old, color=GREY, lw=1.5, ls=(0, (6, 4)), zorder=1); side = -1 if old > 4 else 1; ax.text(old+.1*side, 92, 'published date', color=GREY, fontsize=12, va='bottom', ha='left' if side > 0 else 'right')
    ax.set_title(title, loc='left', fontsize=14, color=INK, pad=6)
    for side in ('top', 'right'): ax.spines[side].set_visible(False)
    for side in ('left', 'bottom'): ax.spines[side].set_color('#c8c8c8')
panel(axes[0], -4, 'Gaia, 16 January 2016', tg, r*1e3, depth=43)
panel(axes[1], 0, 'TESS, 28 April 2023 (already published)', tt, -1085.74*np.log(1+f), depth=None, size=4.5)
panel(axes[2], 1, 'ASAS-SN, 21 February 2025', ta, ra*1e3, ea*1e3, fl)
panel(axes[3], 2, 'ASAS-SN, December 2026: not confirmed', ta, ra*1e3, ea*1e3, fl)
axes[0].annotate('one Gaia visit', (.1, 43), (.75, 52), color=INK, fontsize=12, va='center'); axes[0].text(-4.1, 92, 'published date: 10 days earlier, off the plot', color=GREY, fontsize=12, va='bottom')
axes[2].text(-.35, 66, 'two cameras, six images\n(the two points overlap)', color=INK, fontsize=12, va='center', ha='right')
axes[3].annotate('dip expected\n18 December', (.2, 45), (.45, 66), color=GREY, fontsize=12, va='center')
alt = 2461400.62-(T3+2*P); axes[3].axvline(alt, color=GREY, lw=1.5, ls=(0, (2, 3)), zorder=1); axes[3].text(alt-.1, 92, 'its alternative', color=GREY, fontsize=12, va='bottom', ha='right')
axes[0].set_ylim(98, -60); axes[0].set_xlim(-4.2, 9.7); axes[3].set_xlabel('days from the line-ups of a 664.79-day orbit'); fig.supylabel('fainter by (thousandths of a magnitude)', fontsize=13, color=GREY, x=.012)
fig.tight_layout(rect=(.02, 0, 1, 1), h_pad=1.2); fig.savefig(sys.argv[1], dpi=100, pil_kwargs=dict(quality=88))
