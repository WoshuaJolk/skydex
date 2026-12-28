"""Draws the figure from the attached tables. Run: uv run --with scipy,matplotlib,pillow python make_figure.py OUT.webp"""
import csv, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
from scipy.stats import chi2

INK, SOFT, GRID, BLUE, ORANGE = '#191919', '#666666', '#e4e4e4', '#257de0', '#f47230'
read = lambda f: list(csv.DictReader(open(f)))
limits = lambda n: (chi2.ppf(.025, 2 * n) / 2 if n else 0., chi2.ppf(.975, 2 * n + 2) / 2)
orbits = {'strict': read('strict_list.csv'), 'looser': read('looser_orbits.csv')}
distance = read('light_by_separation.csv')

def by_mass(s, lo, hi):
    k = [r for r in orbits[s] if lo <= float(r['dark_mass']) < hi]
    return sum(r['third_star_id'] != '' for r in k), sum(int(r['ordinary_with_third']) for r in k) / sum(int(r['ordinary']) for r in k) * len(k)
def by_distance(s, lo, hi):
    r = next(r for r in distance if (r['orbits_set'], int(r['au_from']), int(r['au_to'])) == (s, lo, hi))
    return int(r['with_third']), int(r['ordinary_with_third']) / int(r['ordinary']) * int(r['orbits'])

plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 12, 'text.color': INK, 'axes.labelcolor': INK, 'xtick.color': INK, 'ytick.color': SOFT})
fig, axes = plt.subplots(1, 2, figsize=(12, 5.8), gridspec_kw=dict(width_ratios=[1, 1.3], wspace=.13, left=.065, right=.99, top=.80, bottom=.14))
panels = ((axes[0], by_mass, [('below 0.8', 0, .8), ('0.85-1.2', .85, 1.2), ('1.2-2.5', 1.2, 2.5)], 'By mass of the dark companion', 'Mass (Suns)'),
          (axes[1], by_distance, [('under 1,000', 0, 1000), ('1,000-3,000', 1000, 3000), ('3,000-10,000', 3000, 10000), ('10,000-20,000', 10000, 20000)], 'Below 0.8 Suns, by distance of the third star', 'Projected distance (au)'))
for ax, f, groups, title, xlabel in panels:
    ax.axhline(1, color=SOFT, lw=1.5, ls=(0, (6, 4)), zorder=1)
    for i, (t, lo, hi) in enumerate(groups):
        for s, dx, color, mark in (('strict', -.24, BLUE, 'o'), ('looser', .24, ORANGE, 's')):
            n, e = f(s, lo, hi)
            a, b = limits(n)
            ax.plot([i + dx] * 2, [a / e, b / e], color=color, lw=2, solid_capstyle='round', zorder=2)
            ax.plot(i + dx, n / e, mark, ms=10, mfc=color, mec='white', mew=2, zorder=3, label={'strict': 'Strict set', 'looser': 'Looser set'}[s] if i == 0 else None)
            low = n / e < .5   # beside the mark, so that the number does not sit on the dashed line
            ax.annotate(f'{n} / {e:.0f}', (i + dx, n / e if low else b / e), xytext=(-9, 0) if low else (0, 4), textcoords='offset points',
                        ha='right' if low else 'center', va='center' if low else 'bottom', fontsize=10.5, color=SOFT)
    ax.set_xticks(range(len(groups)), [g[0] for g in groups]); ax.set_xlim(-.6, len(groups) - .4); ax.set_ylim(0, 3.8)
    ax.set_title(title, loc='left', fontsize=13, pad=14, weight='bold'); ax.set_xlabel(xlabel)
    ax.grid(axis='y', color=GRID, lw=.8); ax.set_axisbelow(True); ax.tick_params(length=0)
    for k in ('top', 'right', 'left'): ax.spines[k].set_visible(False)
    ax.spines['bottom'].set_color('#bdbdbd')
axes[0].set_ylabel('Third stars seen / expected')
fig.legend(*axes[0].get_legend_handles_labels(), loc='upper left', bbox_to_anchor=(.055, .985), ncol=2, frameon=False, fontsize=12, handletextpad=.3, columnspacing=1.5)
fig.text(.33, .945, 'Small numbers: seen / expected.  Dashed line: as many as beside ordinary binaries.', ha='left', va='center', fontsize=11, color=SOFT)
out = sys.argv[1]
fig.savefig(out + '.png', dpi=130, facecolor='white')
Image.open(out + '.png').convert('RGB').save(out, quality=88, method=6)
