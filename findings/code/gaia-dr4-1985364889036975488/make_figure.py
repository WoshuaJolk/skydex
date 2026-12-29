"""Draws the figure from sizes.csv (made by measure.py) and the light curves."""
import sys, os, io; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from wave import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
BLUE, ORANGE, INK, SOFT, GRID = '#257de0', '#f47230', '#191919', '#666666', '#e6e6e6'
plt.rcParams.update({'font.size': 12, 'font.family': 'sans-serif', 'font.sans-serif': ['Liberation Sans', 'DejaVu Sans'], 'text.color': INK, 'axes.labelcolor': SOFT, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.edgecolor': '#9c9c9c'})
S = pd.read_csv(H + 'sizes.csv'); fig, ax = plt.subplots(3, 2, figsize=(10.4, 8.8), gridspec_kw=dict(width_ratios=[1.65, 1], hspace=.34, wspace=.17)); X = np.linspace(-.25, 1.75, 200)
def folded(a, t, y, e, colour, mark, text, where, bins=14):
    ph = (F0*(t - ZERO)) % 1
    if len(t) > 40: u, i = np.unique(np.floor(ph*bins).astype(int), return_inverse=True); W = np.bincount(i, 1/e**2); ph, y, e = (u + .5)/bins, np.bincount(i, y/e**2)/W, 1/np.sqrt(W)
    for k in (-1, 0, 1): q = (ph + k > -.25) & (ph + k < 1.75); a.errorbar(ph[q] + k, 1e3*y[q], 1e3*e[q], fmt=mark, ms=5.5, color=colour, mec='white', mew=.6, elinewidth=1, zorder=3)
    a.plot([], [], mark, color=colour, ms=6, label=text)
def curve(a, p, colour, smear=1.): a.plot(X, 1e3*(p[0]*np.cos(TAU*X) + p[1]*np.sin(TAU*X)), color=colour, lw=1.6, alpha=.75, zorder=2)
# left: sizes
for i, (sv, title) in enumerate((('Gaia G', 'Gaia, G light'), ('TESS', 'TESS, red light'), ('ASAS-SN', 'ASAS-SN, green light (open: V light)'))):
    a = ax[i, 0]; k = S[S.survey == sv]
    if sv == 'Gaia G': k = k[~((k.from_year == 2014.5) & (k.to_year > 2016))]
    x = (k.from_year + k.to_year)/2; V = (k.band_or_sector == 'V').values; low = k.half_size_mmag < 2*k.error
    for sel, face in ((~V, BLUE), (V, 'white')):
        if sel.any(): a.errorbar(x[sel], k.half_size_mmag[sel], k.error[sel], (k.to_year - k.from_year)[sel]/2 if sv != 'TESS' else None, fmt='o', ms=7, color=BLUE, mfc=face, mec='white' if face == BLUE else BLUE, mew=1 if face == BLUE else 1.4, elinewidth=1.3, zorder=3)
    a.set_xlim(2014, 2027.4); a.set_ylim(-1.5, 46); a.set_title(title, loc='left', fontsize=12.5); a.set_xticks(range(2014, 2028, 2)); a.set_yticks(range(0, 50, 10)); a.grid(color=GRID, lw=.7); a.axhline(0, color='#9c9c9c', lw=.8)
    if i == 1: a.set_ylabel('half-size of the 109.4-minute wave (mmag)')
ax[2, 0].set_xlabel('year')
# right: folded light curves
t, m, e = gaia(); y = year(t); a = ax[0, 1]
for lo, hi, c, mk in ((2014.5, 2017.3, ORANGE, 's'), (2019.3, 2020.1, BLUE, 'o')): k = (y >= lo) & (y < hi) & (abs(m - np.median(m[(y >= lo) & (y < hi)])) < .06); p, C, r, q = fit(t[k], m[k], e[k]); folded(a, t[k], m[k] - q[0], e[k], c, mk, f'{lo:.1f} to {hi:.1f}', 0); curve(a, p, c)
d = pd.read_csv(H + 'tess.csv'); a = ax[1, 1]
for s, c, mk, tx in ((76, ORANGE, 's', 'March 2024'), (17, BLUE, 'o', 'October 2019')): t_, y_, e_, B, sm = tess(s, d); p, C, r, q = fit(t_, y_, e_, B, smear=sm); folded(a, t_, r + columns(t_)@p*sm, e_, c, mk, tx, 0); curve(a, p*sm, c)
d = pd.read_csv(H + 'asassn.csv'); v = visits(d[d.band == 'g']); Y = year(v.t.values); a = ax[2, 1]
for lo, c, mk, tx in ((2023.2, ORANGE, 's', '2023-24'), (2019.2, BLUE, 'o', '2019-20')): k = v[(Y >= lo) & (Y < lo + 1)]; O = pd.get_dummies(k.camera).values.astype(float); p, C, r, q = fit(k.t.values, k.y.values, k.e.values, O); folded(a, k.t.values, r + columns(k.t.values)@p, k.e.values, c, mk, tx, 0, 10); curve(a, p, c)
for a in ax[:, 1]:
    a.set_xlim(-.25, 1.75); a.set_ylim(58, -78); a.set_yticks((-40, 0, 40)); a.set_yticklabels(('+40', '0', '\u221240')); a.set_xticks((0, .5, 1, 1.5)); a.grid(color=GRID, lw=.7)
    h, l = a.get_legend_handles_labels(); a.legend(h[::-1], l[::-1], frameon=False, ncol=2, fontsize=10, loc='upper center', labelcolor=INK, handletextpad=.1, columnspacing=.8, borderaxespad=.1, handlelength=1.4)
ax[0, 1].set_title('Folded on the cycle, brighter upwards', loc='left', fontsize=12.5); ax[2, 1].set_xlabel('cycle')
for a in ax.ravel(): [a.spines[s].set_visible(False) for s in ('top', 'right')]
b = io.BytesIO(); fig.savefig(b, dpi=130, bbox_inches='tight', facecolor='white'); o = sys.argv[1] if len(sys.argv) > 1 else 'figure.webp'; Image.open(b).convert('RGB').save(o, quality=88, method=6); print(o, os.path.getsize(o)//1024, 'KB')
