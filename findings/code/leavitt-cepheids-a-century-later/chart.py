"""Draws swings.webp from history.csv: how far eight stars swing, year by year from 1992 to 2026. Needs matplotlib and Pillow.   python3 chart.py [output file]"""
import csv, io, os, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROWS = list(csv.DictReader(open(os.path.join(HERE, 'history.csv'))))
INK, GRAY = '#1f2430', '#8a93a3'
LOOK = {'MACHO': ('#4a3aa7', 'D'), 'OGLE catalogue of 1999': ('#2a78d6', 'v'), 'OGLE': ('#2a78d6', 'o'), 'Gaia': ('#eb6834', 's'), 'ATLAS': ('#1baf7a', '^')}
STARS = [('LMC-CEP-1451', 'grows, then sinks again'), ('SMC-CEP-2046', 'falls, comes back (known)'),
         ('LMC-CEP-2716', 'swells up, then dies down'), ('SMC-CEP-3043', 'falls almost silent (known)'),
         ('LMC-CEP-3066', 'loses two fifths'), ('LMC-CEP-0388', 'loses two fifths'),
         ('LMC-CEP-2319', 'a slow, small wave'), ('LMC-CEP-3057', 'for comparison: a steady one')]

plt.rcParams.update({'font.size': 10, 'font.family': 'DejaVu Sans', 'text.color': INK, 'axes.labelcolor': INK, 'xtick.color': INK, 'ytick.color': INK})
fig, axes = plt.subplots(4, 2, figsize=(9.4, 11.4), sharex=True)
for ax, (star, words) in zip(axes.ravel(), STARS):
    top = 0
    for telescope, (color, mark) in LOOK.items():
        L = [(float(r['year']), float(r['swing']), float(r['error'])) for r in ROWS if r['star'] == 'OGLE-' + star and r['telescope'] == telescope]
        if L:
            ax.errorbar(*zip(*L), fmt=mark, ms=5.5, c=color, mec='white', mew=.7, elinewidth=1.1, label=telescope.replace('OGLE catalogue of 1999', "OGLE's catalogue of 1999"))
            top = max([top] + [v for _, v, _ in L])
    ax.set(ylim=(0, top * 1.22), xlim=(1991.5, 2027))
    ax.set_title(f'{star}: {words}', fontsize=10.5, loc='left', color=INK)
    ax.grid(axis='y', color='#e6e8ec', lw=.8)
    ax.set_axisbelow(True)
    ax.spines[['top', 'right']].set_visible(False)
    ax.spines[['left', 'bottom']].set_color(GRAY)
marks = {}
for ax in axes.ravel():
    for handle, label in zip(*ax.get_legend_handles_labels()):
        marks.setdefault(label, handle)
fig.legend(marks.values(), marks.keys(), loc='upper center', ncol=5, frameon=False, bbox_to_anchor=(.5, .985))
fig.supylabel('How far the star swings in one beat (magnitudes, infrared light)', fontsize=10.5, x=.015)
fig.tight_layout(rect=(.02, 0, 1, .965))
memory = io.BytesIO()
fig.savefig(memory, dpi=130)
Image.open(memory).convert('RGB').save(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'swings.webp'), quality=84, method=6)
