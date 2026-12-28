"""Draws chances.png from data/candidates.csv. Needs matplotlib."""
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from lens import DATA

rows = list(csv.DictReader(open(DATA / 'candidates.csv')))
ink, soft, blue, paper = '#0b0b0b', '#52514e', '#2a78d6', '#fcfcfb'
plt.rcParams.update({'font.family': 'sans-serif', 'font.sans-serif': ['Helvetica Neue', 'Helvetica', 'Arial', 'DejaVu Sans'], 'font.size': 12})
fig, axes = plt.subplots(1, 2, figsize=(9.6, 5.9), dpi=150, sharey=True)
fig.patch.set_facecolor(paper)
x = [100 * float(r['chance_listed']) for r in rows]
for a, col, title in ((axes[0], 'chance_repaired', "With the paper's brightness curve"), (axes[1], 'chance_repaired_older_curve', 'With an older brightness curve')):
    y = [100 * float(r[col]) for r in rows]
    a.set_facecolor(paper)
    a.grid(color='#e1e0d9', lw=0.8, zorder=0)
    a.plot([0, 100], [0, 100], color=soft, lw=1.5, zorder=3)
    a.scatter(x, y, s=13, color=blue, alpha=0.35, lw=0, zorder=2)
    a.text(60, 53, 'no change', color=ink, rotation=45, rotation_mode='anchor', ha='left', va='top', fontsize=11.5,
           bbox={'facecolor': paper, 'edgecolor': 'none', 'pad': 1.5}, zorder=4)
    a.text(98, 5, 'Sum of all chances:\n{:,.0f}'.format(sum(y) / 100), color=ink, ha='right', va='bottom', fontsize=12.5, weight='bold')
    a.set_title(title, loc='left', color=ink, fontsize=12.5, pad=8)
    a.set_xlabel('Chance printed in the list (sum: 2,165)', color=soft)
    a.set_xlim(-2, 102)
    a.set_ylim(-2, 102)
    a.set_aspect('equal')
    for s in a.spines.values():
        s.set_visible(False)
    a.tick_params(length=0, colors=soft)
    a.set_xticks([0, 25, 50, 75, 100], ['0%', '25', '50', '75', '100%'])
    a.set_yticks([0, 25, 50, 75, 100], ['0%', '25', '50', '75', '100%'])
axes[0].set_ylabel('Chance by the repaired formula', color=soft)
fig.text(0.012, 0.965, 'Chance that a candidate is a real lens', color=ink, fontsize=15, weight='bold', va='top')
fig.text(0.012, 0.912, 'Each dot is one of 4,110 candidates. Above the line: higher than printed.', color=soft, fontsize=12, va='top')
fig.tight_layout(rect=(0, 0, 1, 0.885))
fig.savefig(DATA.parent / 'chances.png', facecolor=paper)
