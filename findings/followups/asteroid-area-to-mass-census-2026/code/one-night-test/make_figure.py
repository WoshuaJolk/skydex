"""python make_figure.py OUTPUT.webp : the page's figure, from pushes.csv. Needs matplotlib and pillow."""
import csv, os, sys, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
H = os.path.dirname(os.path.abspath(__file__)); R = [r for r in csv.DictReader(open(os.path.join(H, 'pushes.csv'))) if r['reproduced'] == '1' and float(r['snr']) >= 3]
x = [float(r['snr']) for r in R]; y = [float(r['snr_without']) for r in R]; low = [b < 3 for b in y]; INK, MUTED = '#191919', '#666666'
plt.rcParams.update({'font.size': 13, 'font.family': 'DejaVu Sans', 'text.color': INK, 'axes.edgecolor': '#b5b5b5', 'axes.labelcolor': INK, 'xtick.color': MUTED, 'ytick.color': MUTED})
f, a = plt.subplots(figsize=(8, 6.6), dpi=130); a.set_xscale('log'); a.set_yscale('log'); a.set_xlim(2.8, 170); a.set_ylim(.045, 170)
a.plot([2.8, 170], [2.8, 170], color='#b5b5b5', lw=1, zorder=1); a.axhline(3, color=INK, lw=1, ls=(0, (5, 4)), zorder=1)
k = dict(s=52, edgecolors='white', linewidths=1, zorder=3)
a.scatter([p for p, l in zip(x, low) if not l], [q for q, l in zip(y, low) if not l], color='#a3a3a3', label='stays at 3 sigma or more: %d asteroids' % (len(R)-sum(low)), **k)
a.scatter([p for p, l in zip(x, low) if l], [q for q, l in zip(y, low) if l], color='#257de0', label='falls below 3 sigma: %d asteroids' % sum(low), **k)
for n, dx, dy, ha in (('2016 TA56', 9, -4, 'left'), ('2016 PC2', 9, -4, 'left'), ('2017 TW4', 9, -8, 'left'), ('1997 YM9', 9, -4, 'left')):
    r = [q for q in R if '('+n+')' in q['name']][0]; a.annotate(n, (float(r['snr']), float(r['snr_without'])), xytext=(dx, dy), textcoords='offset points', ha=ha, fontsize=12, color=INK)
a.text(165, 3.25, '3 sigma', ha='right', va='bottom', color=INK, fontsize=12); a.text(47, 60, 'no change', ha='center', va='center', color=MUTED, fontsize=12, rotation=22)
g = FuncFormatter(lambda v, p: '%g' % v); [q.set_major_formatter(g) for q in (a.xaxis, a.yaxis)]; a.set_xticks([3, 5, 10, 20, 50, 100]); a.set_yticks([.1, .3, 1, 3, 10, 30, 100]); a.minorticks_off(); a.grid(color='#ececec', lw=.8); a.set_axisbelow(True)
a.set_xlabel('Significance of the push with all nights (sigma)'); a.set_ylabel('Without the most influential night (sigma)'); [a.spines[s].set_visible(False) for s in ('top', 'right')]
a.legend(loc='upper left', frameon=False, fontsize=12, handletextpad=.3); f.tight_layout(); f.savefig(sys.argv[1], pil_kwargs=dict(quality=88)); print(len(R), sum(low))
