"""Draws the picture of this follow-up from steady_stars.csv and nameless_test.csv: where did the extra light stand against its star?
usage: python3 draw.py      writes place-of-the-extra-light.webp where it is started. Needs matplotlib and pillow."""
import csv, os
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__)); read = lambda n: list(csv.DictReader(open(os.path.join(HERE, n + '.csv'))))
ink, gray, orange, blue = '#1f2430', '#9aa0a8', '#eb6834', '#2a78d6'; X, Y, EX, EY, LIMIT = .1, .8, 1.2, 1.3, 3.4          # recount.py, part 1
plt.rcParams.update({'font.size': 19, 'text.color': ink, 'axes.labelcolor': ink, 'xtick.color': ink, 'ytick.color': ink, 'axes.edgecolor': '#c9ccd1'})
fig, ax = plt.subplots(figsize=(8.8, 8.6)); Z = read('steady_stars'); T = next(r for r in read('nameless_test') if r['star'] == 'C')
ax.add_patch(plt.Circle((0, 0), LIMIT, color=orange, alpha=.16, lw=0, zorder=0))
ax.plot([float(r['X_mas']) for r in Z], [float(r['Y_mas']) for r in Z], 'o', color=gray, ms=9, mec='white', zorder=2)
ax.errorbar(X, Y, EY, EX, 'o', color=orange, ms=14, lw=3.5, zorder=4)
hx, hy, fx, fy = (float(T[k]) for k in ('hidden_X_mas', 'hidden_Y_mas', 'found_X_mas', 'found_Y_mas'))
ax.plot(hx, hy, 'o', color='white', mec=blue, mew=3, ms=20, zorder=2); ax.plot(fx, fy, 'o', color=blue, ms=9, zorder=3)
ax.annotate("this star's\nextra light", (X + .6, Y + 1.0), (4.6, 8.0), color=ink, fontweight='bold', va='center', arrowprops=dict(arrowstyle='-', color=orange, lw=2), zorder=5)
ax.text(-16.3, 6.6, 'gray: 19 steady\nstars, as a test', va='center'); ax.text(3.2, -5.2, 'shaded: 95 percent\nlimit', va='center')
ax.text(hx + 1.5, hy, 'test: a hidden light (ring)\nand where it was found', va='center', color=ink)
ax.plot((-16, -16 + 5 / .85), (13.6, 13.6), color=ink, lw=3); ax.text(-16, 14.1, '5 times Earth to Sun', va='bottom')
ax.plot(0, 0, '+', color=ink, ms=16, mew=2.5, zorder=6)
ax.set(xlim=(-17, 17), ylim=(-17.5, 17), aspect='equal', xticks=(-15, -10, -5, 0, 5, 10, 15), yticks=(-15, -10, -5, 0, 5, 10, 15), xlabel='east of the star, thousandths of an arcsecond', ylabel='north of the star')
ax.spines[['top', 'right']].set_visible(False); fig.tight_layout(); fig.savefig('place-of-the-extra-light.webp', dpi=110, pil_kwargs={'quality': 90})
