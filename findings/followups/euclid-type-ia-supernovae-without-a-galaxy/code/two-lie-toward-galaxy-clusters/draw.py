"""Draws the picture of this follow-up from neighbors.csv: how far from an X-ray cluster do the supernovae lie?
usage: python3 draw.py      writes distance-from-clusters.webp where it is started. Needs matplotlib and pillow."""
import csv, os
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
rows = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'neighbors.csv'))))
far = lambda empty: sum(r['distance_in_R500'] == '' and r['empty_place'] == empty for r in rows)
near = lambda empty: [float(r['distance_in_R500']) for r in rows if r['distance_in_R500'] and r['empty_place'] == empty]
ink, gray, orange = '#1f2430', '#b4b8bf', '#eb6834'; TOP, X = 9.4, 6.35                      # X: middle of the bar for "none"
plt.rcParams.update({'font.size': 19, 'text.color': ink, 'axes.labelcolor': ink, 'xtick.color': ink, 'ytick.color': ink, 'axes.edgecolor': '#c9ccd1'})
fig, ax = plt.subplots(figsize=(9.6, 7.4))
ax.hist(near('no'), [i / 2 for i in range(11)], color=gray, edgecolor='white', lw=2, zorder=2)
ax.bar(X, 7, 1.6, color=gray, zorder=2)
for y in (5.9, 6.15): ax.plot((X - .92, X + .92), (y - .12, y + .12), color='white', lw=5, zorder=3)
ax.text(X, 7.15, f"{far('no')} others", ha='center', va='bottom')
ax.plot((2, 2), (0, 8.3), color=ink, lw=1.5, ls=(0, (4, 3)), zorder=1); ax.text(2.08, 8.3, 'our limit, chosen after\nthe count had begun', va='top', fontsize=17)
for name, y, x0 in (('2021aaga', 6.7, .08), ('2017iyk', 4.4, .64)):
    x = next(float(r['distance_in_R500']) for r in rows if r['name'] == name)
    ax.plot((x, x), (0, y), color=orange, lw=3, zorder=4); ax.plot(x, y, 'o', color=orange, ms=15, zorder=5); ax.text(x0, y + .32, f'SN {name}', color=ink, fontsize=17, fontweight='bold', va='bottom', ha='left')
for i, name in enumerate(('2016itl', '2023grm')):
    ax.plot(X - .56, 2.7 - 1.1 * i, 'o', color=orange, ms=15, zorder=5, clip_on=False); ax.text(X - .37, 2.7 - 1.1 * i, name, fontweight='bold', va='center', fontsize=16, zorder=5)
ax.set(xlim=(0, 7.25), ylim=(0, TOP), ylabel='supernovae', xticks=[0, 1, 2, 3, 4, 5, X], xticklabels=['0', '1', '2', '3', '4', '5', 'none\nwithin 5'], yticks=[0, 2, 4, 6])
ax.set_xlabel('distance from the nearest cluster, in R500', x=.36); ax.spines[['top', 'right']].set_visible(False); ax.tick_params(length=0)
ax.plot(.18, 9.05, 'o', color=orange, ms=15); ax.text(.36, 9.05, 'empty place', va='center'); ax.add_patch(plt.Rectangle((2.55, 8.85), .25, .4, color=gray)); ax.text(2.92, 9.05, 'other supernova', va='center')
fig.tight_layout(); fig.savefig('distance-from-clusters.webp', dpi=115, pil_kwargs={'quality': 90})
