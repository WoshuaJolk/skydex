"""Draws the figure from pairs.csv and counts.csv. Run: uv run --with numpy,matplotlib,pillow python make_figure.py out.webp"""
import csv, io, os, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); INK, GREY, BLUE, ORANGE = '#191919', '#666666', '#257de0', '#f47230'
plt.rcParams.update({'font.size': 11, 'axes.edgecolor': '#bbbbbb', 'axes.labelcolor': INK, 'text.color': INK, 'xtick.color': GREY, 'ytick.color': GREY, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.titlesize': 11.5, 'axes.titleweight': 'bold', 'axes.titlelocation': 'left'})
P = list(csv.DictReader(open(D + '/pairs.csv'))); T = list(csv.DictReader(open(D + '/counts.csv'))); G = {r['source_id']: float(r['parallax']) for r in csv.DictReader(open(D + '/gaia_rows.csv'))}
fig = plt.figure(figsize=(10.5, 8.6), facecolor='white'); gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.05], hspace=.42, wspace=.2, left=.075, right=.975, top=.95, bottom=.075)
# top: share moving outward
ax = fig.add_subplot(gs[0, :]); row = {(r['analysis'], r['centres']): r for r in T}
def share(rows): n = np.sum([[int(r[c]) for c in ('outward', 'sideways_a', 'inward', 'sideways_b')] for r in rows], 0); f = n[0]/n.sum(); return 100*f, 100*np.sqrt(f*(1-f)/n.sum()), n
X = [('white dwarfs\nunder 10 Myr,\nunder 500 pc', ['white dwarfs under 10 Myr, under 500 pc'], ['white dwarfs under 10 Myr, under 500 pc']), ('white dwarfs\nunder 10 Myr,\n500-770 pc', ['white dwarfs under 10 Myr, 500-770 pc'], ['white dwarfs under 10 Myr, 500-770 pc']),
     ('white dwarfs\n10-30 Myr,\nunder 500 pc', ['white dwarfs 10-30 Myr, under 500 pc'], ['white dwarfs 10-30 Myr, under 500 pc']), ('white dwarfs\n200-1,000 Myr,\nunder 500 pc', ['white dwarfs 200-1000 Myr, under 500 pc'], ['white dwarfs 200-1000 Myr, under 500 pc']), ('ordinary stars,\nsame fields,\nunder 770 pc', ['ordinary stars, under 500 pc', 'ordinary stars, 500-770 pc'], ['ordinary stars, under 500 pc', 'ordinary stars, 500-770 pc']), ('empty points beside\nthe young white\ndwarfs, under 500 pc', ['moved centres, under 500 pc'], None)]
for i, (lab, a, b) in enumerate(X):
    for names, an, c, m, dx in ((a, 'first', BLUE, 'o', -.13), (b, 'second', ORANGE, 's', .13)):
        if not names: continue
        f, e, n = share([row[an, k] for k in names]); ax.errorbar(i + dx, f, e, fmt=m, color=c, ms=9, lw=2, label={'first': 'first count', 'second': 'second count'}[an] if i == 0 else None); ax.text(i + dx*1.6, f - e - .7 if dx < 0 else f + e + .7, f'{n[0]:,} of {n.sum():,}', va='top' if dx < 0 else 'bottom', ha='center', fontsize=10)
ax.axhline(25, color=GREY, lw=1.2, ls=(0, (5, 4)), zorder=0); ax.text(-.57, 24.3, 'all directions equal', ha='left', va='top', color=GREY, fontsize=10); ax.set_xticks(range(6), [x[0] for x in X]); ax.tick_params(axis='x', labelcolor=INK, length=0, labelsize=10); ax.set_xlim(-.6, 5.6); ax.set_ylim(15, 52); ax.set_ylabel('moving outward (%)'); ax.set_title('Share of slow neighbours that move outward'); ax.legend(frameon=False, loc='upper right', ncols=2)
near = lambda r: G[r['white_dwarf']] > 2
# bottom left: directions
ax = fig.add_subplot(gs[1, 0]); E = np.arange(0, 181, 15); w = 6.2
for k, c, dx, lab in (('1', BLUE, -3.2, 'first count'), ('2', ORANGE, 3.2, 'second count')):
    h = np.histogram([abs(float(r[f'angle{k}_deg'])) for r in P if r[f'sep{k}_pc'] and near(r)], E)[0]; ax.bar((E[1:] + E[:-1])/2 + dx, h, w, color=c, label=lab)
ax.axvspan(0, 45, color='#f0f0ee', zorder=-1); ax.text(22.5, 46.5, 'outward', ha='center', fontsize=10, color=GREY); ax.set_xticks(range(0, 181, 45)); ax.set_xlim(0, 180); ax.set_ylim(0, 50); ax.set_xlabel('angle between motion and "straight away" (degrees)'); ax.set_ylabel('neighbours'); ax.set_title('Under 10 Myr and 500 pc: all directions'); ax.legend(frameon=False, loc='upper right')
# bottom right: clock
ax = fig.add_subplot(gs[1, 1]); x = np.array([.02, 20]); ax.fill_between(x, x/2, x*2, color='#f0f0ee', zorder=-2); ax.plot(x, x, color=GREY, lw=1.2, ls=(0, (5, 4)), zorder=-1); PC = 1.0227121650537077
Q = [(float(r['age1_myr']), float(r['sep1_pc'])/float(r['speed1_kms'])/PC, float(r['angle1_deg'])) for r in P if r['sep1_pc'] and near(r)]; Q = np.array(Q); o = np.abs(Q[:, 2]) < 45
ax.scatter(Q[~o, 0], Q[~o, 1], s=26, facecolor='none', edgecolor='#999999', lw=1.1, label='other directions (90)'); ax.scatter(Q[o, 0], Q[o, 1], s=42, color=BLUE, edgecolor='white', lw=1, label='moving outward (71)')
ax.set_xscale('log'); ax.set_yscale('log'); ax.set_xlim(.05, 12); ax.set_ylim(.05, 60); ax.set_xticks([.1, 1, 10], ['0.1', '1', '10']); ax.set_yticks([.1, 1, 10], ['0.1', '1', '10']); ax.set_xlabel('cooling age of the white dwarf (Myr)'); ax.set_ylabel('separation / speed (Myr)'); ax.set_title('First count, under 500 pc: the clock'); ax.legend(frameon=False, loc='upper left', fontsize=10); ax.text(.19, .125, 'within a factor 2', fontsize=10, color=GREY, rotation=30, ha='center', va='center')
print('outside the clock panel:', int(((Q[:, 0] < .05) | (Q[:, 1] < .05) | (Q[:, 1] > 60)).sum()), 'outward', int((((Q[:, 0] < .05) | (Q[:, 1] < .05) | (Q[:, 1] > 60)) & o).sum()))
b = io.BytesIO(); fig.savefig(b, dpi=130, format='png'); Image.open(b).convert('RGB').save(sys.argv[1], 'WEBP', quality=86, method=6); print(sys.argv[1], os.path.getsize(sys.argv[1])//1024, 'KB')
