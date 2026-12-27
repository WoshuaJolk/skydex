"""make_figure.py OUT.webp : the light curve figure from brightness.csv, asassn.csv and spherex.csv. Run inside this folder: uv run --with numpy,pandas,matplotlib,pillow python make_figure.py figure.webp"""
import sys, io, numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
B = pd.read_csv('brightness.csv'); A = pd.read_csv('asassn.csv'); S = pd.read_csv('spherex.csv'); Y = lambda m: 2000 + (np.asarray(m, float) - 51544.5) / 365.25
INK, SOFT = '#191919', '#666666'; C = dict(g='#257de0', r='#f47230', G='#00b894', i='#191919'); I = {'2.2': '#f2a600', '3.4': '#6a4ce2', '4.6': '#ec4647'}
plt.rcParams.update({'font.size': 11, 'text.color': INK, 'axes.edgecolor': '#bbbbbb', 'axes.labelcolor': INK, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.spines.top': False, 'axes.spines.right': False})
fig, ax = plt.subplots(2, 2, figsize=(11, 8.4), sharex='col', gridspec_kw=dict(width_ratios=[1, 5.2], wspace=.04, hspace=.16))
def both(row, x, y, **k):
    for a in ax[row]: a.plot(x, y, **k)
for t, b, mk in (('Gaia', 'G', '.'), ('Pan-STARRS', 'g', 's'), ('Pan-STARRS', 'r', 's'), ('Pan-STARRS', 'i', 's'), ('ZTF', 'g', 'o'), ('ZTF', 'r', 'o'), ('ZTF images', 'r', 'o')):
    q = B[(B.telescope == t) & (B.band == b)]; both(0, Y(q.mjd), q.mag, ls='', marker=mk, ms=4.5 if mk != '.' else 6, color=C[b], mec='white', mew=.3)
q = B[B.telescope == 'plate']; 
for b in ('g', 'r', 'i', 'R'): u = q[q.band == b]; both(0, Y(u.mjd), u.mag, ls='', marker='D', ms=6, mfc='white', mec=C[b.lower()], mew=1.5)
a = A[(A.band == 'g') & A.mjd.between(59500, 59740)]; k = np.floor(a.mjd / 8); z = a.groupby(k).agg(m=('mjd', 'mean'), f=('flux', 'median'), n=('flux', 'size')); z = z[(z.n >= 5) & (z.f + .24 > .1)]; both(0, Y(z.m), 16.4 - 2.5 * np.log10(z.f + .24), ls='', marker='x', ms=4.5, color=C['g'], mew=1)
w = B[B.telescope == 'WISE'].sort_values('mjd'); zp = {'W1': 309.54, 'W2': 171.787}
for b, n in (('W1', '3.4'), ('W2', '4.6')): v = w[w.band == b]; both(1, Y(v.mjd), 1e3 * zp[b] * 10**(-.4 * v.mag), ls='-', lw=1.2, marker='o', ms=5, color=I[n])
both(1, [Y(51211.1)], [1e3 * 666.7 * 10**(-.4 * 13.724)], ls='', marker='D', ms=6, mfc='white', mec=I['2.2'], mew=1.5)
t = S[S.star == 'target']
for (lo, hi), n in (((2.02, 2.31), '2.2'), ((3.2, 3.5), '3.4'), ((4.5, 4.7), '4.6')):
    q = t[t.wavelength_um.between(lo, hi)]; p = [(x.mjd.mean(), x.flux_mjy.median()) for d0, d1 in ((60950, 60975), (60980, 61010), (61120, 61170), (61310, 61360)) if len(x := q[q.mjd.between(d0, d1)])]; both(1, Y([x[0] for x in p]), [x[1] for x in p], ls='-', lw=1.2, marker='s', ms=5.5, mfc='white', mec=I[n], mew=1.5, color=I[n])
for r in (0, 1):
    ax[r, 0].set_xlim(1950, 2001); ax[r, 1].set_xlim(2009.3, 2027.6); ax[r, 1].spines['left'].set_visible(False); ax[r, 1].tick_params(axis='y', length=0, labelleft=False, which='both'); ax[r, 0].set_xticks([1960, 1980, 2000]); ax[r, 1].set_xticks(range(2010, 2028, 2))
    for x in ax[r]: x.grid(axis='y', color='#e6e6e6', lw=.8); x.set_axisbelow(True)
for x in ax[0]: x.set_ylim(21.3, 13.2)
for x in ax[1]: x.set_yscale('log'); x.set_ylim(.6, 1100); x.set_yticks([1, 10, 100, 1000]); x.set_yticklabels(['1', '10', '100', '1000'])
ax[1, 1].tick_params(labelleft=False)
ax[0, 0].set_ylabel('Visible light, magnitude (fainter downwards)'); ax[1, 0].set_ylabel('Infrared light, millijansky')
for r in (0, 1):
    ax[r, 1].axvspan(2022.0, 2022.27, color='#efefef', zorder=0)
T = lambda a, x, y, s, **k: a.text(x, y, s, fontsize=10, color=k.pop('color', INK), **k)
T(ax[0, 1], 2022.45, 14.0, 'Visible light collapses\nJanuary to April 2022', va='center'); T(ax[0, 1], 2017.2, 18.0, 'Dimming with little change\nof colour, 2015 to 2017', ha='center', va='center', color=SOFT)
T(ax[1, 1], 2019.0, 620, 'Infrared starts to fade, late 2018', va='center'); T(ax[1, 1], 2024.1, 42, 'Second infrared drop,\nautumn 2025', va='bottom', ha='left')
from matplotlib.lines import Line2D as L
h = lambda c, l, m='o', o=False: L([], [], ls='', marker=m, ms=6, color=c, mfc='white' if o else c, mec=c, mew=1.5 if o else 0, label=l)
ax[0, 1].legend(handles=[h(C['g'], 'green (g)'), h(C['r'], 'red (r)'), h(C['G'], 'Gaia G, broad band'), h(C['i'], 'far red (i)'), h(C['g'], 'ASAS-SN g, 8 days', 'x'), h(SOFT, 'old sky photographs', 'D', True)], loc='lower left', bbox_to_anchor=(0, -.02), ncol=2, fontsize=9.5, frameon=False, labelcolor=INK, handletextpad=.3, columnspacing=1.2)
ax[0, 1].get_legend().legend_handles[4].set_markeredgewidth(1.4)
ax[1, 1].legend(handles=[h(I['4.6'], '4.6 micron'), h(I['3.4'], '3.4 micron'), h(I['2.2'], '2.2 micron'), h(SOFT, 'WISE'), h(SOFT, 'SPHEREx', 's', True), h(SOFT, '2MASS, 1999', 'D', True)], loc='lower left', ncol=2, fontsize=9.5, frameon=False, labelcolor=INK, handletextpad=.3, columnspacing=1.2)
fig.suptitle('IRAS 07230-2420: a bright phase of at least 12 years, faint since 2022', x=.075, y=.955, ha='left', fontsize=14, fontweight='bold')
b = io.BytesIO(); fig.savefig(b, dpi=125, bbox_inches='tight', facecolor='white'); Image.open(b).convert('RGB').save(sys.argv[1], 'WEBP', quality=86, method=6)
