"""Draws figure.webp from nights.csv and gaia_g.csv (run check.py first). Needs numpy, matplotlib, pillow."""
import os
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)) + '/'
ink, mut, sf, blue, orange = '#0b0b0b', '#52514e', '#fcfcfb', '#2a78d6', '#eb6834'
N = np.genfromtxt(H + 'nights.csv', delimiter=',', names=True, dtype=None, encoding='utf8'); year = lambda m: 2000 + (np.asarray(m, float) - 51544.5) / 365.25
G = np.genfromtxt(H + 'gaia_g.csv', delimiter=',', names=True); v = np.concatenate([[0], np.cumsum(np.diff(G['mjd']) > 3)]); VT = np.array([G['mjd'][v == i].mean() for i in np.unique(v)])
VG = (np.array([np.median(G['g_flux'][v == i]) for i in np.unique(v)]) - np.median(G['g_flux'][G['mjd'] < 57500])) * 3631e6 * 10**(-.4 * 25.7189)
fig, ax = plt.subplots(3, 1, figsize=(9.4, 10.2), facecolor=sf, gridspec_kw=dict(height_ratios=[1.25, 1.25, 1], hspace=.36, left=.085, right=.985, top=.955, bottom=.06))
for q in ax:
    q.set_facecolor(sf); q.tick_params(colors=mut, labelsize=9.5); q.axhline(0, color='#c9c8c3', lw=1, zorder=0)
    for s in ('top', 'right'): q.spines[s].set_visible(False)
    for s in ('left', 'bottom'): q.spines[s].set_color('#c9c8c3')
m = np.arange(57592, 57860); late = VT > 57530; gc = np.exp(np.interp(m, VT[late], np.log(np.maximum(VG[late], 1))))
gm = [d for d in VT if 57600 < d < 57860]
for q, f, col, title in ((ax[0], 'cyan', blue, 'Cyan filter (420 to 650 nm)'), (ax[1], 'orange', orange, 'Orange filter (560 to 820 nm)')):
    k = (N['filter'] == f) & (N['mjd'] > 57500) & (N['mjd'] < 57850); ratio = np.median((N['predicted_from_gaia_uJy'] / np.interp(N['mjd'], m, gc))[k])
    q.plot(m, gc * ratio, color=mut, lw=1.8, label="expected from Gaia's dates and a 25,000 K black body, not a fit")
    q.plot(gm, np.interp(gm, m, gc * ratio), '|', color=mut, ms=15, mew=1.6, label='dates of the Gaia measurements')
    one = N['exposures'] == 1; e = N['err_uJy']; y1, y2 = N['flare_zero_before_uJy'], N['flare_zero_after_uJy']; ok = k & (e < 60)
    q.errorbar(N['mjd'][ok & ~one], y1[ok & ~one], e[ok & ~one], fmt='o', color=col, ms=6.5, mec=sf, mew=.6, lw=1.4, zorder=3, label='ATLAS nights, zero from before the flare')
    q.errorbar(N['mjd'][ok & one], y1[ok & one], e[ok & one], fmt='o', color=col, ms=6.5, mfc=sf, mew=1.5, lw=1.4, zorder=3, label='the same, night with a single exposure')
    q.plot(N['mjd'][ok], y2[ok], '_', color=col, ms=9, mew=1.8, zorder=2, label='the same nights, zero from winter 2018/19')
    q.set_xlim(57608, 57842); q.set_ylim(-45, 470 if f == 'cyan' else 390); q.set_ylabel('Light of the flare (µJy)', color=ink, fontsize=10); q.set_title(title, loc='left', fontsize=11.5, color=ink)
    d = ['2016-09-01', '2016-10-01', '2016-11-01', '2016-12-01', '2017-01-01', '2017-02-01', '2017-03-01']; q.set_xticks([(np.datetime64(s) - np.datetime64('1858-11-17')).astype(int) for s in d]); q.set_xticklabels(['Sept 2016', 'Oct', 'Nov', 'Dec', 'Jan 2017', 'Feb', 'March'])
    if f == 'cyan': h, l = q.get_legend_handles_labels(); o = [l.index(x) for x in sorted(l, key=lambda x: ('ATLAS' not in x, 'same' not in x, 'dates of' in x))]; q.legend([h[i] for i in o], [l[i] for i in o], frameon=False, fontsize=9.3, loc='upper right', labelcolor=ink)
q = ax[2]; ok = N['err_uJy'] < 25
for f, col in (('cyan', blue), ('orange', orange)): k = ok & (N['filter'] == f); q.errorbar(year(N['mjd'][k]), N['flare_zero_before_uJy'][k], N['err_uJy'][k], fmt='o', color=col, ms=4, mec=sf, mew=.4, lw=.9, label='ATLAS ' + f)
q.set_ylim(-60, 410); q.set_xlim(2015.65, 2019.32); q.set_xticks([2016, 2017, 2018, 2019]); q.set_xticklabels(['2016', '2017', '2018', '2019']); q.set_ylabel('Light above the level\nbefore the flare (µJy)', color=ink, fontsize=10); q.legend(frameon=False, fontsize=9.3, loc='upper right', labelcolor=ink)
q.set_title('October 2015 to March 2019, nights with errors below 25 µJy: one flare', loc='left', fontsize=11.5, color=ink)
plt.savefig(H + 'figure.png', dpi=110, facecolor=sf); Image.open(H + 'figure.png').convert('RGB').save(H + 'figure.webp', 'WEBP', quality=80, method=6); print(os.path.getsize(H + 'figure.webp') // 1000, 'kB')
