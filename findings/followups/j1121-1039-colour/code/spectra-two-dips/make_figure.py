"""Draws figure.webp from the tables here (run check.py first, it writes dip_depths.csv and dips_by_phase.csv). Needs numpy, matplotlib, pillow."""
import csv, os
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)) + '/'; F0 = 1440 / 117.4054584; T0 = 58499.5
ink, mut, sf, blue, orange = '#0b0b0b', '#52514e', '#fcfcfb', '#2a78d6', '#eb6834'
B = np.loadtxt(H + 'dips_by_phase.csv', delimiter=',', skiprows=1); x = B[:, 0]; Y = B[:, 1:].T
E = np.genfromtxt(H + 'exposures.csv', delimiter=',', names=True); t = E['mjd_bjd_tdb']; ph = (F0 * (t - T0)) % 1
fig = plt.figure(figsize=(12.5, 7.2), facecolor=sf); gs = fig.add_gridspec(2, 2, width_ratios=[1.25, 1], left=.06, right=.985, top=.93, bottom=.085, wspace=.17, hspace=.42)
a, b, c = fig.add_subplot(gs[:, 0]), fig.add_subplot(gs[0, 1]), fig.add_subplot(gs[1, 1])
for q in (a, b, c):
    q.set_facecolor(sf); q.tick_params(colors=mut, labelsize=9.5)
    for s in ('top', 'right'): q.spines[s].set_visible(False)
    for s in ('left', 'bottom'): q.spines[s].set_color('#c9c8c3')
n = 12; x3 = x[:102].reshape(-1, 3).mean(1); edge = np.abs(x - 7340) > 175
for i in range(n + 1):
    y = Y[i % n]; y = y / np.polyval(np.polyfit(x[edge], y[edge], 1), x); a.plot(x3, y[:102].reshape(-1, 3).mean(1) - 1 + (n - i) * .2, color=ink if i < n else '#a5a49f', lw=1.4)
for v, k in ((7320.4, blue), (7411.6, orange)): a.axvspan(v - 17, v + 17, color=k, alpha=.16, lw=0)
a.text(7320, 2.62, '7,320 Å', color=ink, ha='center', fontsize=10); a.text(7412, 2.62, '7,412 Å', color=ink, ha='center', fontsize=10)
a.set_yticks([(n - i) * .2 for i in range(0, n + 1, 3)]); a.set_yticklabels(['%.2f' % ((i + .5) / n % 1) for i in range(0, n + 1, 3)]); a.set_xlim(7083, 7592); a.set_ylim(-.32, 2.74)
a.set_xlabel('Wavelength (Å)', color=ink, fontsize=10); a.set_ylabel('Part of the turn (one turn downwards, first spectrum repeated in grey)', color=ink, fontsize=10); a.set_title('Red light through one turn: dips at two places take turns', loc='left', fontsize=11.5, color=ink)
D = np.loadtxt(H + 'dip_depths.csv', delimiter=',', skiprows=1)
for k, col, name in ((1, blue, 'dip at 7,320 Å'), (3, orange, 'dip at 7,412 Å')): b.errorbar(np.r_[D[:, 0], D[:, 0] + 1], 100 * np.r_[D[:, k], D[:, k]], 100 * np.r_[D[:, k + 1], D[:, k + 1]], fmt='o-', color=col, ms=5.5, lw=1.8, mec=sf, mew=.6, label=name)
b.set_ylabel('Depth (% of the light)', color=ink, fontsize=10); b.set_ylim(-3, 38); b.set_xlim(0, 2); b.legend(frameon=False, fontsize=9.5, ncol=2, loc='upper left', labelcolor=ink); b.set_xlabel('Turn', color=ink, fontsize=10); b.set_title('Depth of the dips', loc='left', fontsize=11.5, color=ink)
z = list(csv.DictReader(open(H + 'ztf_parent.csv'))); W = {}
for f in 'gr':
    q = [u for u in z if u['band'] == f]; T = np.array([float(u['hjd_minus_2458500']) for u in q]); o = np.array([u['oid'] for u in q]); e = np.array([float(u['err']) for u in q]); p = 2 * np.pi * F0 * T
    A = np.column_stack([o == v for v in np.unique(o)] + [np.cos(p), np.sin(p)]).astype(float); W[f] = np.linalg.lstsq(A / e[:, None], np.array([float(u['mag']) for u in q]) / e, rcond=None)[0][-2:]
w = W['g'] - W['r']; g, h = E['green_4100_5500'], E['red_5700_7300']; x15 = np.array([q[2:] for q in list(csv.reader(open(H + 'wide_15A.csv')))[1:]], float); ok = np.median(x15[0::2] / np.maximum(x15[1::2], 1e-9), 1) > 8
col = -2.5 * np.log10(g / h); p = 2 * np.pi * F0 * (t[ok] - T0); mid = np.linalg.lstsq(np.column_stack([np.ones(ok.sum()), np.cos(p), np.sin(p)]), col[ok], rcond=None)[0][0]
c.plot(np.r_[ph[ok], ph[ok] + 1], np.r_[col[ok], col[ok]] - mid, 'o', color=mut, ms=4.5, mec=sf, mew=.5, label='each SDSS spectrum, green and red at the same moment'); u = np.linspace(0, 2, 300); c.plot(u, w[0] * np.cos(2 * np.pi * u) + w[1] * np.sin(2 * np.pi * u), color=blue, lw=2, label="expected from the parent entry's ZTF waves, not a fit")
c.set_ylim(-.45, .75); c.set_xlim(0, 2); c.legend(frameon=False, fontsize=9.5, loc='upper left', labelcolor=ink); c.set_xlabel('Turn', color=ink, fontsize=10); c.set_ylabel('Green minus red (mag), redder upwards', color=ink, fontsize=10); c.set_title('Colour within single exposures', loc='left', fontsize=11.5, color=ink)
plt.savefig(H + 'figure.png', dpi=115, facecolor=sf); Image.open(H + 'figure.png').convert('RGB').save(H + 'figure.webp', 'WEBP', quality=72, method=6); print(os.path.getsize(H + 'figure.webp') // 1000, 'kB')
