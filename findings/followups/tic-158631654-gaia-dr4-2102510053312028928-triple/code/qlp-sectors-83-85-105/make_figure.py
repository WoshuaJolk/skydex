"""Figure, from files.csv. uv run --with numpy,matplotlib,pillow python make_figure.py out.webp"""
import csv, os, sys
import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
F = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'files.csv')))); INK, INK2, GRID, BLUE, ORANGE = '#191919', '#666666', '#e7e7e7', '#257de0', '#f47230'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11, 'text.color': INK, 'axes.edgecolor': '#c2c2c2', 'xtick.color': INK2, 'ytick.color': INK2, 'axes.labelcolor': INK2})
fig, A = plt.subplots(3, 1, figsize=(10, 9.2), dpi=120); fig.subplots_adjust(left=.085, right=.985, top=.865, bottom=.065, hspace=.52); C = [f'{a}-{b}' for a in range(1, 5) for b in range(1, 5)]
fig.text(.02, .968, 'QLP clock error, chip by chip', fontsize=14.5, weight='bold'); fig.text(.02, .938, 'Each bar: range of the time error over all stars and exposures on that chip. Blue: as published. Orange: after the repair.', color=INK2)
for ax, s, t, l in zip(A, ('83', '85', '105'), ('Sector 83, second orbit', 'Sector 85, second orbit', 'Sector 105, both orbits (v01)'), (32, 200, 560)):
    n = 0
    for i, c in enumerate(C):
        q = [r for r in F if r['sector'] == s and f"{r['camera']}-{r['ccd']}" == c]; q2 = [r for r in q if r['lo2'] != '']
        if s != '105' and not q2: ax.text(i, 0, 'no data', ha='center', va='center', color=INK2, fontsize=9.5, backgroundcolor='white'); continue
        k = ('lo1', 'hi1', 'lo2', 'hi2') if s == '105' else ('lo2', 'hi2'); v = [float(r[x]) for r in q2 for x in k]; a = [float(r[x]) for r in q2 for x in ('left_lo', 'left_hi')]; n += len(q2); h = l / 40   # smallest bar drawn
        for x, y0, y1, col in ((i - .16, min(v), max(v), BLUE), (i + .16, min(a), max(a), ORANGE)): m = (y0 + y1) / 2; w = max((y1 - y0) / 2, h / 2); ax.vlines(x, m - w, m + w, color=col, lw=9, zorder=3)
    ax.axhline(0, color='#c2c2c2', lw=1, zorder=1); ax.set_xticks(range(16), C); ax.set_xlim(-.6, 15.6); ax.set_ylim(*((-32, 26) if s == '83' else (-200, 30) if s == '85' else (-560, 380))); ax.grid(axis='y', color=GRID, lw=.8); ax.set_axisbelow(True); ax.tick_params(length=0); [ax.spines[x].set_visible(False) for x in ('top', 'right', 'left')]
    for x in (3.5, 7.5, 11.5): ax.axvline(x, color=GRID, lw=.8)
    ax.set_ylabel('seconds'); ax.set_title(f'{t}: {n} stars', loc='left', fontsize=12, weight='bold')
A[-1].set_xlabel('camera-CCD')
fig.savefig(sys.argv[1] + '.png'); im = Image.open(sys.argv[1] + '.png').convert('RGB'); im.save(sys.argv[1], 'WEBP', quality=88, method=6); os.remove(sys.argv[1] + '.png'); print(im.size, os.path.getsize(sys.argv[1]) // 1000, 'kB')
