"""Draws the figure of the entry: fourteen light curves with the fitted lens. Usage: uv run --with numpy,pandas,scipy,astropy,matplotlib,pillow python make_figure.py out.webp"""
import sys, io, os, numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
from lensfit import lens, level
D = os.path.dirname(os.path.abspath(__file__)) + '/'; C0, LC, S2 = [pd.read_csv(D + n + '.csv') for n in ('candidates', 'lightcurves', 'second_survey')]
plt.rcParams.update({'font.size': 9, 'font.family': 'DejaVu Sans', 'axes.edgecolor': '#bbbbbb', 'text.color': '#191919', 'axes.labelcolor': '#444444', 'xtick.color': '#666666', 'ytick.color': '#666666'}); COL = {'Gaia': '#257de0', 'ZTF': '#f47230', 'DECam': '#00b894', 'VVVX': '#8e44ad'}
year = lambda t: 2010 + (t - 55197)/365.25; mag = lambda f: 2.5*np.log10(np.maximum(f, .05)); fig, ax = plt.subplots(3, 5, figsize=(13, 7.6), sharex=True, sharey=True); ax = ax.ravel(); C = C0[C0.status != 'withdrawn'].reset_index(drop=True); fine = np.arange(56850., 58900., 2.)
for a, r in zip(ax, C.itertuples()):
    k = LC[(LC.source_id == r.source_id) & (LC.band == 'G')]; t, f = k.mjd.values, k.flux.values; e = np.hypot(k.flux_error.values, .004*f); c, _, _ = level(np.c_[lens(r, t), np.ones_like(t)], f, e, 1.05); q = c[0]/c[1]; v = np.cumsum(np.r_[0, np.diff(t) > 1]); w = 1/e**2
    a.axhline(0, c='#dddddd', lw=.8, zorder=0); a.plot(year(fine), mag(1 + q*lens(r, fine)), '-', c='#888888', lw=1.2, zorder=1)
    for i in np.unique(v): j = v == i; m = np.average(f[j], weights=w[j])/c[1]; s = max(w[j].sum()**-.5, f[j].std(ddof=1)/j.sum()**.5 if j.sum() > 2 else 0)/c[1]; a.errorbar(year(t[j].mean()), mag(m), 1.086*s/m, fmt='o', ms=3.6, c=COL['Gaia'], lw=.9, zorder=3)
    x = S2[(S2.source_id == r.source_id) & (S2.use == 1) & (S2.mjd < 58900)]
    for (sv, se, b), z in x.groupby(['survey', 'series', 'band']):
        if sv == 'ZTF' and (b != 'r' or len(z) < 20) or r.source_id == 5977912405191777664: continue       # g and i do not cover the events; 5977... is blended in DECam
        full = S2[(S2.source_id == r.source_id) & (S2.series == se) & (S2.band == b)]; m = q*lens(r, full.mjd.values); lev = np.median((full.mag.values + mag(1 + m))[m <= (np.median(m) if len(full) > 2 else 9)]); z = z.assign(g=np.floor(z.mjd/12) if sv == 'ZTF' else np.floor(z.mjd) if sv == 'VVVX' else np.arange(len(z)))
        for _, y in z.groupby('g'):
            if sv == 'ZTF' and len(y) < 3: continue       # one or two faint points scatter by half a magnitude
            a.errorbar(year(y.mjd.mean()), lev - y.mag.median(), max(1.25*y.mag.std()/len(y)**.5 if len(y) > 2 else 0, y.mag_error.median()/len(y)**.5), fmt={'ZTF': 's', 'DECam': '^', 'VVVX': 'D'}[sv], ms=6 if sv == 'DECam' else 4, c=COL[sv], mec='white', mew=.4, lw=.9, zorder=4)
    a.set_title(f'{r.source_id}' + (' (doubtful)' if r.status == 'doubtful' else ''), fontsize=8.6); a.grid(alpha=.18); [a.spines[s].set_visible(False) for s in ('top', 'right')]
ax[0].set_ylim(-.35, 1.25); ax[0].set_xlim(2014.4, 2020.4); ax[0].set_xticks([2015, 2017, 2019]); ax[5].set_ylabel('Brighter than its quiet level (magnitudes)', fontsize=10); b = ax[14]; b.axis('off')
for i, (n, m) in enumerate((('Gaia', 'o'), ('ZTF', 's'), ('DECam', '^'), ('VVVX', 'D'))): b.plot([], [], m, c=COL[n], ms=6, label={'Gaia': 'Gaia G, one point a visit', 'ZTF': 'ZTF r, 12-day medians\n(three or more points)', 'DECam': 'DECam i or VR', 'VVVX': 'VVVX Ks (infrared), nightly'}[n])
b.plot([], [], '-', c='#888888', lw=1.4, label='One gravitational lens,\nfitted to Gaia only'); b.legend(loc='center', frameon=False, fontsize=9.5, labelspacing=1); ax[9].tick_params(labelbottom=True); fig.tight_layout(h_pad=.8, w_pad=.6)
o = io.BytesIO(); fig.savefig(o, dpi=125, facecolor='white'); Image.open(o).convert('RGB').save(sys.argv[1], 'WEBP', quality=82, method=6)
