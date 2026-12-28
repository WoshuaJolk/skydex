"""Draws figure.webp from the attached tables (uv run --with numpy,matplotlib,pillow python make_figure.py OUTPUT.webp); shares come from check.py's functions."""
import sys, io, os, contextlib
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
out = os.path.abspath(sys.argv[1])
with contextlib.redirect_stdout(io.StringIO()) as txt: import check
S = {}
for line in txt.getvalue().split('TESS tess_draw1')[0].splitlines() + txt.getvalue().split('known period')[1].splitlines():
    if 'beyond chance' in line: S[line.split(' N ')[0].strip()] = [float(x) for x in line.split('beyond chance')[1].split('+-')]
BLUE, ORANGE, GREY, INK, SOFT = '#257de0', '#f47230', '#9a9a9a', '#191919', '#666666'
plt.rcParams.update({'font.size': 12.5, 'font.family': 'DejaVu Sans', 'text.color': INK, 'axes.edgecolor': '#cccccc', 'axes.labelcolor': INK, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.spines.top': False, 'axes.spines.right': False})
f, (a, b) = plt.subplots(1, 2, figsize=(12.8, 7), gridspec_kw={'left': .06, 'right': .985, 'top': .87, 'bottom': .09, 'wspace': .62, 'width_ratios': [1.25, 1]})
x = np.geomspace(.2, 90, 50)
for h in (1, 2, .5): a.plot(x, h * x, color='#cfcfcf', lw=1.2, zorder=1)
good = (check.P < 20) & (check.lf < -10); a.plot(check.K[~good], check.P[~good], '.', ms=3.2, color=BLUE, alpha=.35, mew=0, zorder=2, rasterized=True); a.plot(check.K[good], check.P[good], 'o', ms=4.6, color=ORANGE, mec='white', mew=.4, zorder=3)
a.set(xscale='log', yscale='log', xlim=(.25, 80), ylim=(.25, 80), xlabel='Rotation period from Kepler (days)', ylabel='Period in Gaia DR4 (days)'); a.text(.27, 60, 'pile-ups at 32 and 47 days', fontsize=11, color=SOFT, va='center'); a.text(31, 74, 'Gaia twice', fontsize=11, color=SOFT, ha='right', va='top'); a.text(76, 24, 'Gaia half', fontsize=11, color=SOFT, ha='right', va='top')
for z in (a.xaxis, a.yaxis): z.set_major_locator(matplotlib.ticker.FixedLocator([.3, 1, 3, 10, 30])); z.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f'{v:g}')); z.set_minor_locator(matplotlib.ticker.NullLocator())
a.set_title('6,200 stars with a clear Kepler period', loc='left', fontsize=14, fontweight='bold', pad=32)
a.plot([], [], 'o', color=ORANGE, label='under 20 days, false-alarm probability < 1e-10'); a.plot([], [], 'o', ms=4, color=BLUE, label='all others'); a.legend(frameon=False, loc='lower left', bbox_to_anchor=(-.03, 1.0), ncol=2, fontsize=11, handletextpad=.2, columnspacing=1, borderaxespad=0.1)
bars = [('Kepler rotators', 'Kepler rotators', GREY), ('K2 rotators', 'K2 rotators', GREY), ('Gold, 5 or more', 'Gold, 5 or more', BLUE), ('Gold, 4', 'Gold, 4', BLUE), ('Gold, 3', 'Gold, 3', BLUE), ('Gold, 2 agreeing segments', 'Gold, 2', BLUE), ('Silver', 'Silver', BLUE), ('Bronze', 'Bronze', BLUE)]
y = np.array([0, 1, 2.6, 3.6, 4.6, 5.6, 7.2, 8.8])
for yy, (k, n, c) in zip(y, bars): v, e = S[k]; b.barh(yy, 100 * v, height=.66, color=c, zorder=2); b.errorbar(100 * v, yy, xerr=100 * e, color=INK, lw=1.3, capsize=0, zorder=3); b.text(100 * (v + e) + 1.5, yy, f'{100*v:.0f}%', va='center', fontsize=13)
b.set_yticks(y, [n for _, n, _ in bars]); b.tick_params(axis='y', length=0, labelcolor=INK); b.set_ylim(9.5, -.7); b.set_xlim(0, 112); b.set_xticks([0, 25, 50, 75, 100]); b.grid(axis='x', color='#ececec', zorder=0); b.set_axisbelow(True)
b.set_xlabel('Periods that fit TESS, beyond chance (%)'); b.plot([], [], 's', ms=9, color=GREY, label='known rotators (control)'); b.plot([], [], 's', ms=9, color=BLUE, label='Gaia class, agreeing segments'); b.legend(frameon=False, loc='lower left', bbox_to_anchor=(-.42, 1.0), ncol=2, fontsize=11, handletextpad=.2, columnspacing=1, borderaxespad=0.1); b.set_title('53,098 random stars and TESS', x=-.42, ha='left', fontsize=14, fontweight='bold', pad=32)
m = io.BytesIO(); f.savefig(m, dpi=125, format='png'); m.seek(0); im = Image.open(m).convert('RGB'); im.save(out, 'WEBP', quality=84, method=6); print(im.size, os.path.getsize(out) // 1024, 'KB')
