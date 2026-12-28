"""Draws the figure from cutouts.csv, daily.csv and comparison_daily.csv (run analyse.py first). Run: uv run --with numpy,matplotlib,pillow python make_figure.py [output file]"""
import csv, io, sys
import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
INK, INK2, BLUE, ORANGE = '#191919', '#666666', '#257de0', '#f47230'
plt.rcParams.update({'font.size': 11, 'font.family': 'DejaVu Sans', 'text.color': INK, 'axes.labelcolor': INK, 'xtick.color': INK2, 'ytick.color': INK2})
Z = {}
for r in list(csv.reader(open('cutouts.csv')))[1:]: Z.setdefault(r[0], []).append([float(x) for x in r[2:]])
fig = plt.figure(figsize=(9, 7), facecolor='white'); H = 54            # 54 pixels of 20 arcsec = 0.3 degrees each way
for i, (k, t) in enumerate((('ccor1_2025', 'CCOR-1, December 2025'), ('ccor1_2026', 'CCOR-1, December 2026'), ('ccor2_2026', 'CCOR-2, December 2026'))):
    ax = fig.add_axes([.055 + i * .317, .57, .29, .29 * 9 / 7]); m = np.array(Z[k])[:, ::-1]      # ecliptic longitude grows to the left
    ax.imshow(np.arcsinh(m / .5), origin='lower', cmap='gray_r', vmin=-.6, vmax=np.arcsinh(9 if '1_' in k else 6), interpolation='nearest', extent=(H + .5, -H - .5, -H - .5, H + .5))
    ax.add_patch(plt.Circle((.2, -1.3), 7, fill=False, color=ORANGE, lw=2)); ax.set_xticks([]); ax.set_yticks([]); ax.set_title(t, fontsize=11, loc='left', color=INK)
    [s.set_color('#cccccc') for s in ax.spines.values()]
    if i == 0: ax.plot([48, 48 - 30], [-49, -49], color=INK, lw=2); ax.text(33, -46, '10 arcmin', ha='center', va='bottom', fontsize=9, bbox=dict(fc='white', ec='none', pad=1, alpha=.8))
ax = fig.add_axes([.085, .09, .89, .40]); R = list(csv.DictReader(open('daily.csv'))); K = list(csv.DictReader(open('comparison_daily.csv')))
day = lambda r: float(r['date'][-2:]); n = {}
for r in K: n.setdefault(r['star'], []).append(float(r['mag']))
star = min((s for s in n if len(n[s]) >= 17), key=lambda s: abs(np.median(n[s]) - 9.1))
for cam, c, mk, dx in (('CCOR-1', ORANGE, 's', -.12), ('CCOR-2', BLUE, 'o', .12)):
    q = [r for r in R if r['camera'] == cam and day(r) < 26]; ax.errorbar([day(r) + dx for r in q], [float(r['mag']) for r in q], [float(r['scatter_of_comparison_stars']) for r in q], fmt=mk, color=c, ms=8, lw=1.5, mec='white', mew=1, label='nova, ' + cam, zorder=3)
    q = [r for r in R if r['camera'] == cam and day(r) == 26]
    if q: ax.errorbar([day(r) + dx for r in q], [float(r['mag']) for r in q], [float(r['scatter_of_comparison_stars']) for r in q], fmt=mk, color=c, mfc='white', ms=8, lw=1.5, zorder=3); ax.annotate('one camera,\nedge of its field', (26.12, 8.7), (26.12, 8.66), ha='center', va='bottom', fontsize=9, color=INK2)
    q = [r for r in K if r['camera'] == cam and r['star'] == star]; ax.plot([day(r) + dx for r in q], [float(r['mag']) for r in q], mk, color='#9a9a9a', ms=6, mec='white', mew=.8, label='a constant star nearby' if cam == 'CCOR-2' else None, zorder=2)
ax.set_xlim(14.4, 26.8); ax.set_ylim(9.5, 8.0); ax.set_xticks(range(15, 27)); ax.set_xlabel('December 2026 (UTC day)'); ax.set_ylabel('magnitude (brighter upwards)'); ax.grid(axis='y', color='#e8e8e8', lw=.8); ax.set_axisbelow(True)
[ax.spines[s].set_visible(False) for s in ('top', 'right')]; [ax.spines[s].set_color('#bbbbbb') for s in ('left', 'bottom')]; h, l = ax.get_legend_handles_labels(); o = [i for i in range(len(l)) if 'nova' in l[i]] + [i for i in range(len(l)) if 'nova' not in l[i]]; ax.legend([h[i] for i in o], [l[i] for i in o], loc='upper left', ncol=3, frameon=False, fontsize=10)
b = io.BytesIO(); fig.savefig(b, dpi=130); out = sys.argv[1] if len(sys.argv) > 1 else 'figure.webp'; Image.open(b).convert('RGB').save(out, quality=82, method=6); Image.open(b).convert('RGB').save(out.replace('.webp', '.png')) if '--png' in sys.argv else None; print('star used:', star)
