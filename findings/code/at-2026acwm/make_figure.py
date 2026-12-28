"""Draws figure.webp from alerts.csv, catalogue.csv and numbers.json.   uv run --with numpy,astropy,matplotlib,pillow python make_figure.py OUT.webp"""
import csv, io, json, sys
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from astropy.time import Time
from astropy.coordinates import SkyCoord, EarthLocation
from astropy.utils import iers
from PIL import Image
iers.conf.auto_download = False
SURF, INK, SOFT, GRID = '#ffffff', '#191919', '#666666', '#e4e4e4'
COL = dict(g='#00b894', r='#257de0'); GREY = '#8c8c8c'
N = json.load(open('numbers.json')); P = N['period']['minutes'] / 1440
rd = lambda n: list(csv.reader(open(n)))[1:]
a = rd('alerts.csv'); mjd = np.array([float(x[0]) for x in a]); band = np.array([x[1] for x in a]); mag = np.array([float(x[2]) for x in a])
c = rd('catalogue.csv'); cm = np.array([float(x[0]) for x in c]); cb = np.array([x[1] for x in c]); cg = np.array([float(x[2]) for x in c])
t = Time(mjd + 15 / 86400, format='mjd', scale='utc', location=EarthLocation.from_geodetic(-116.8650, 33.3564, 1712)); b = (t.tdb + t.light_travel_time(SkyCoord(326.82834, -13.47469, unit='deg'))).mjd
yr = lambda m: 2000 + (np.asarray(m) - 51544.5) / 365.25
month = (np.datetime64('1858-11-17') + np.floor(mjd).astype('timedelta64[D]')).astype('datetime64[M]').astype(int); year = month // 12 + 1970
y = np.full(len(mag), np.nan)
for k in set(zip(band, month)):
    i = (band == k[0]) & (month == k[1])
    if i.sum() >= 3: y[i] = mag[i] - np.median(mag[i])
ph = ((b - 60000) / P) % 1
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11, 'text.color': INK, 'axes.labelcolor': SOFT, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.edgecolor': '#c4c4c4', 'axes.facecolor': SURF, 'figure.facecolor': SURF})
fig = plt.figure(figsize=(10, 9)); gs = fig.add_gridspec(2, 4, height_ratios=[1, 1.05], hspace=.42, wspace=.08, left=.085, right=.985, top=.92, bottom=.085)
ax = fig.add_subplot(gs[0, :]); i = cb == 'r'
ax.scatter(yr(cm[i]), cg[i], s=16, color=GREY, lw=0, alpha=.8, label='red (r), data-release catalogue')
for k, n in (('g', 'green (g), alerts'), ('r', 'red (r), alerts')):
    i = band == k; ax.scatter(yr(mjd[i]), mag[i], s=16, color=COL[k], edgecolor=SURF, lw=.4, label=n)
ax.set_ylim(22.1, 17.7); ax.set_xlim(2018.2, 2027.1); ax.set_xticks(range(2019, 2028)); ax.set_ylabel('magnitude (brighter up)'); ax.set_xlabel('year'); ax.grid(axis='y', color=GRID, lw=.8); ax.set_axisbelow(True)
ax.annotate('named\nAT 2026acwm\nSept. 2026', (2026.72, 20.0), (2026.5, 21.4), color=INK, fontsize=10.5, va='center', ha='center', arrowprops=dict(arrowstyle='-', color=SOFT, lw=.8))
ax.legend(loc='lower left', bbox_to_anchor=(0, 1.0), ncol=3, frameon=False, handletextpad=.2, columnspacing=1.4, borderaxespad=.2)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
grid = np.linspace(0, 2, 400)
for q, Y in enumerate((2020, 2023, 2024, 2026)):
    x = fig.add_subplot(gs[1, q]); m = np.isfinite(y) & (year == Y)
    for s in (0, 1): x.scatter(ph[m] + s, y[m], s=9, color=GREY, lw=0, alpha=.55)
    B = np.floor(ph[m] * 10).astype(int); md = np.array([np.median(y[m][B == k]) if (B == k).sum() > 2 else np.nan for k in range(10)]); er = np.array([1.253 * np.std(y[m][B == k]) / np.sqrt(max(1, (B == k).sum())) for k in range(10)])
    z = (np.arange(20) + .5) / 10; x.errorbar(z, np.r_[md, md], np.r_[er, er], fmt='o-', color=COL['r'], ms=5.5, lw=2, elinewidth=1.4, mec=SURF, mew=.6)
    x.set_ylim(1.05, -1.05); x.set_xlim(0, 2); x.set_xticks([0, .5, 1, 1.5]); x.grid(axis='y', color=GRID, lw=.8); x.set_axisbelow(True); x.set_title(f'{Y}: {m.sum()} exposures', fontsize=11, color=INK, loc='left')
    for s in ('top', 'right'): x.spines[s].set_visible(False)
    if q: x.tick_params(labelleft=False)
    else: x.set_ylabel('magnitude minus month\'s median')
fig.text(.535, .018, f'cycles of {N["period"]["minutes"]:.4f} minutes (each point drawn twice; blue: medians of ten parts of the cycle)', ha='center', color=SOFT, fontsize=11)
f = io.BytesIO(); fig.savefig(f, dpi=110); Image.open(f).convert('RGB').save(sys.argv[1], 'WEBP', quality=86, method=6)
