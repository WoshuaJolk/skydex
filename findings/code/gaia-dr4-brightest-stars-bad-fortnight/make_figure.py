"""Draws figure.webp from displacements.csv and results.json (both written by measure.py). Usage: uv run --with matplotlib,pillow,numpy python make_figure.py OUT.webp"""
import csv, json, os, sys, datetime, io
import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, matplotlib.dates as md
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); D = [r for r in csv.DictReader(open(H+'/displacements.csv')) if r['name'] not in ('Acrux', 'Alnitak')]; R = json.load(open(H+'/results.json'))['stars']
INK, MUTE, GRID, BLUE, ORANGE, GREY, BG = '#191919', '#666666', '#e4e4e4', '#257de0', '#f47230', '#a3a3a3', '#ffffff'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11, 'axes.edgecolor': '#bdbdbd', 'axes.labelcolor': MUTE, 'xtick.color': MUTE, 'ytick.color': MUTE, 'text.color': INK})
fig = plt.figure(figsize=(9.6, 9.6)); fig.patch.set_facecolor(BG); G = fig.add_gridspec(2, 1, height_ratios=[1, 1.05], hspace=.36); top = G[0].subgridspec(1, 2, width_ratios=[1.5, 1], wspace=.04); a = fig.add_subplot(top[0]); a2 = fig.add_subplot(top[1], sharey=a); b = fig.add_subplot(G[1])
day = datetime.datetime; t = lambda r: day.strptime(r['date_tcb'], '%Y-%m-%d %H:%M'); y = lambda r: float(r['displacement_mas'])/1000; out = lambda r: r['in_fortnight'] == '1' and abs(y(r)) > .1
g = [r for r in D if not out(r)]; u = [r for r in D if out(r) and r['used_by_esa'] == '1']; n = [r for r in D if out(r) and r['used_by_esa'] == '0']
for x in (a, a2):
    x.scatter([t(r) for r in g], [y(r) for r in g], s=20, color=GREY, ec=BG, lw=.5, label=f'all other visits ({len(g)})', zorder=3)
    x.scatter([t(r) for r in n], [y(r) for r in n], s=52, color=BLUE, marker='s', ec=BG, lw=1, label=f'displaced, not used by ESA ({len(n)})', zorder=4)
    x.scatter([t(r) for r in u], [y(r) for r in u], s=64, color=ORANGE, ec=BG, lw=1, label=f'displaced, used by ESA ({len(u)})', zorder=5)
    for r in g:
        if abs(y(r)) > .15 and (t(r).year == 2018 and t(r).month < 3) == (x is a): right = r['name'] == 'Gacrux' and t(r) > day(2019, 10, 1); x.annotate(r['name'], (t(r), y(r)), (-6 if right else 7, 0), textcoords='offset points', va='center', ha='right' if right else 'left', fontsize=9.5, color=MUTE)
a.axvspan(day(2018, 1, 27), day(2018, 2, 9), color='#f1f1f1', lw=0); a.text(day(2018, 1, 26), -.95, '27 January to 9 February 2018', ha='right', va='center')
a.set_xlim(day(2017, 12, 5), day(2018, 2, 17)); a2.set_xlim(day(2018, 11, 1), day(2020, 2, 5)); a.set_ylim(-1.04, .34)
a.set_xticks([day(2017, 12, 15), day(2018, 1, 1), day(2018, 1, 15), day(2018, 2, 1), day(2018, 2, 15)]); a.xaxis.set_major_formatter(md.DateFormatter('%-d %b\n%Y')); a2.set_xticks([day(2019, 1, 1), day(2019, 7, 1), day(2020, 1, 1)]); a2.xaxis.set_major_formatter(md.DateFormatter('%b\n%Y'))
a.set_ylabel('offset along the scan (arcsec)'); a2.legend(loc='lower right', frameon=False, fontsize=9.5, handletextpad=.2, borderaxespad=.2); a.set_title('Each visit, compared with the same star’s visits outside the shaded fortnight', loc='left', fontsize=12.5, pad=10)
N = sorted([k for k in R if k not in ('Sargas', 'Castor', 'Shaula', 'Spica')], key=lambda k: np.hypot(*R[k]['published_minus_usno_mas']))
for i, k in enumerate(N):
    p, q = np.hypot(*R[k]['published_minus_usno_mas'])/1000, np.hypot(*R[k]['new_minus_usno_mas'])/1000; b.plot([q, p], [i, i], color=GRID, lw=2, zorder=1)
    b.scatter([p], [i], s=74, color=ORANGE, ec=BG, lw=1, zorder=3, label='published in Gaia DR4' if i == 0 else None); b.scatter([q], [i], s=66, color=BLUE, marker='s', ec=BG, lw=1, zorder=3, label='without the displaced visits, with Hipparcos motion and parallax' if i == 0 else None)
b.set_xscale('log'); b.set_xlim(.001, 2); b.set_xticks([.001, .01, .1, 1], ['0.001', '0.01', '0.1', '1']); b.set_yticks(range(len(N)), [k+(' *' if R[k]['usno_flag'] == 2 else '') for k in N]); b.tick_params(axis='y', labelcolor=INK, length=0); b.set_ylim(-.7, len(N)+.45)
b.set_xlabel('distance from the USNO Bright Star Catalog position (arcsec, logarithmic)'); b.legend(loc='upper left', ncol=2, frameon=False, fontsize=10, handletextpad=.2, borderaxespad=.1); b.set_title('The nine stars whose published positions used displaced visits', loc='left', fontsize=12.5, pad=10)
b.text(0, -.2, '* USNO positions from a second telescope: 0.002 to 0.044 arcsec from Gaia for unaffected bright stars too', transform=b.transAxes, fontsize=9.5, color=MUTE)
for x in (a, a2, b):
    x.set_facecolor(BG); x.grid(axis='x' if x is b else 'y', color=GRID, lw=.8); x.set_axisbelow(True); [x.spines[s].set_visible(False) for s in ('top', 'right')]
a2.spines['left'].set_visible(False); a2.tick_params(axis='y', length=0, labelleft=False)
f = io.BytesIO(); fig.savefig(f, dpi=140, bbox_inches='tight', pad_inches=.2, facecolor=BG); Image.open(f).convert('RGB').save(sys.argv[1], 'WEBP', quality=84, method=6); print(os.path.getsize(sys.argv[1]), Image.open(sys.argv[1]).size, len(g), len(n), len(u))
