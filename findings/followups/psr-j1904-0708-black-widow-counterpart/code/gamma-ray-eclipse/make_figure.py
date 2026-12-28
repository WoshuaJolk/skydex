"""Draws the figure of the page from photons.csv, gaia.csv and the ZTF table of the parent entry. make_figure.py OUT.webp"""
import csv, io, os, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__)); P, C, H = .22806183, 57805.4778, .078; INK, SOFT, BLUE, ORANGE = '#191919', '#666666', '#257de0', '#f47230'
rows = lambda f: list(csv.DictReader(open(f))); ph = lambda t: ((t - C) / P + .5) % 1 - .5
p = np.array([[float(r['mjd_tdb']), float(r['weight'])] for r in rows(os.path.join(HERE, 'photons.csv'))]); p = p[p[:, 1] > .08]; q, w = ph(p[:, 0]), p[:, 1]
N = 24; h = 1 / N; A = np.linspace(0, 3, 601); X, Y, L, U = [], [], [], []
for k in range(N):
    i = (q >= -.5 + k * h) & (q < -.5 + (k + 1) * h); n = A * h + 1 - h; y = np.array([np.log(1 - w[i] + w[i] * a / m).sum() + np.log(1 - w[~i] + w[~i] / m).sum() for a, m in zip(A, n)]); ok = A[y > y.max() - .5]; a = A[y.argmax()]; X.append(-.5 + (k + .5) * h); Y.append(a); L.append(a - ok.min()); U.append(ok.max() - a)
X, Y, L, U = map(np.array, (X, Y, L, U))
z = np.array([[float(r['mjd']) + 69.184 / 86400, float(r['mag'])] for r in rows(os.path.join(HERE, '../../../../code/psr-j1904-0708-black-widow-counterpart/ztf_spider.csv')) if r['filter'] == 'zr']); g = rows(os.path.join(HERE, 'gaia.csv')); s = np.array([[float(r['mjd_tdb']), float(r['g_mag'])] for r in g if r['g_mag']]); miss = np.array([float(r['mjd_tdb']) for r in g if not r['g_mag']])
plt.rcParams.update({'font.size': 11, 'font.family': 'DejaVu Sans', 'text.color': INK, 'axes.labelcolor': INK, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.edgecolor': '#c8c8c8'})
fig, ax = plt.subplots(2, 1, figsize=(8.4, 7.4), sharex=True, gridspec_kw=dict(height_ratios=[1, 1.25], hspace=.2)); two = lambda x: np.r_[x, x + 1]
for a in ax:
    for c in (0, 1): a.axvspan(c - H / 2, c + H / 2, color='#e4e4e4', lw=0, zorder=0)
    a.spines[['top', 'right']].set_visible(False); a.grid(axis='y', color='#eeeeee', lw=.8); a.set_axisbelow(True)
ax[0].axhline(1, color=SOFT, lw=.8, ls=(0, (4, 3))); ax[0].errorbar(two(X), np.r_[Y, Y], yerr=[np.r_[L, L], np.r_[U, U]], xerr=h / 2, fmt='o', ms=5.5, color=BLUE, lw=1.6, mec='white', mew=.7)
ax[0].set_ylim(-.08, 2.05); ax[0].set_ylabel('Gamma-ray flux\n(rest of the orbit = 1)'); ax[0].set_title('Gamma rays of 4FGL J1904.7-0708 (Fermi, 2008 to 2026)', loc='left', fontsize=11.5)
ax[1].plot(two(ph(z[:, 0])), np.r_[z[:, 1], z[:, 1]], 'o', ms=3.6, color=BLUE, alpha=.45, mew=0, label='ZTF r'); ax[1].plot(two(ph(s[:, 0])), np.r_[s[:, 1], s[:, 1]], 'D', ms=6, color=ORANGE, mec='white', mew=.8, label='Gaia G')
ax[1].plot(two(ph(miss)), np.full(2 * len(miss), 21.55), 'v', ms=6, mfc='none', mec=ORANGE, mew=1.2, label='Gaia looked, star not recorded'); ax[1].set_ylim(21.8, 18.1); ax[1].set_ylabel('Brightness of the star (magnitudes)'); ax[1].set_title('The star Gaia DR4 4205482687504597632 on the same clock', loc='left', fontsize=11.5)
ax[1].set_xlabel('Orbits of 5.4735 hours, counted from the middle of the gamma-ray eclipse (two shown)'); ax[1].set_xlim(-.5, 1.5); ax[1].legend(loc='upper center', bbox_to_anchor=(.5, -.16), ncol=3, frameon=False, fontsize=10, handletextpad=.3)
b = io.BytesIO(); fig.savefig(b, dpi=130, bbox_inches='tight', facecolor='white'); im = Image.open(b).convert('RGB'); im.save(sys.argv[1], 'WEBP', quality=88, method=6); print(im.size, os.path.getsize(sys.argv[1]) // 1024, 'KB; two bins in the eclipse:', Y[N // 2 - 1:N // 2 + 1].round(2), 'others', Y.min().round(2), np.sort(Y)[2:].min().round(2), Y.max().round(2))
