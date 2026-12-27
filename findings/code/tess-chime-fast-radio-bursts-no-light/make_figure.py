# Draws the figure from the tables in this folder (needs numpy, matplotlib and pillow). usage: make_figure.py out.webp
import sys, os, csv, io, contextlib, math
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
with contextlib.redirect_stdout(io.StringIO()): from check_numbers import B, E, G, MARGIN, limit
INK, SOFT, GREY, BLUE, ORANGE = '#191919', '#666666', '#c4c4c4', '#257de0', '#f47230'
plt.rcParams.update({'font.size': 12.5, 'text.color': INK, 'axes.labelcolor': INK, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.edgecolor': '#bbbbbb'})
fig, (a, b) = plt.subplots(1, 2, figsize=(11.6, 4.7), gridspec_kw=dict(wspace=.24, left=.06, right=.985, top=.80, bottom=.15))
k = list(range(-5, 6)); n = [sum(int(r['moment']) == i and float(r['tess_mag']) <= 15.5 + MARGIN for r in G) for i in k]
a.bar(k, n, width=.72, color=[BLUE if i == 0 else GREY for i in k]); a.set_xticks(k); a.set_ylim(0, 8); a.set_yticks(range(0, 9, 2))
for i, v in zip(k, n): a.text(i, v + .15, str(v), ha='center', color=INK if i == 0 else SOFT)
a.text(0, 7.0, 'burst', ha='center', color=INK, weight='bold'); a.set_xlabel('TESS picture, counted from the one with the burst'); a.set_ylabel('Star-like flashes found')
a.set_title('Flashes are as common without a burst\n', loc='left', fontsize=13.5, weight='bold'); a.text(0, 1.03, 'First search, 357 bursts, about magnitude 15.5 or brighter', transform=a.transAxes, color=SOFT)
M = ('14', '15.5', '16', '16.5'); x = [float(m) for m in M]
def lim(col): return [100 * limit(sum(r['moment'] == '0' and float(r['tess_mag']) <= float(m) + MARGIN + .005 for r in E)) / sum(float(r[col + m]) for r in B) for m in M]
for col, c, t, dy in (('found_worst_', ORANGE, 'poorest map\ncalibration', 1.4), ('found_', BLUE, 'usual map\ncalibration', -3.6)):
    y = lim(col); b.plot(x, y, color=c, lw=2, marker='o', ms=8, mec='white', mew=1.5, clip_on=False); b.text(16.56, y[-1], t, va='center', color=INK, fontsize=11.5)
b.set_xlim(13.8, 17.3); b.set_xticks([14, 15, 16]); b.set_ylim(0, 13); b.set_yticks([0, 5, 10]); b.set_yticklabels(['0', '5%', '10%'])
b.set_xlabel('TESS magnitude, averaged over the picture'); b.set_ylabel('Share of bursts, upper limit')
b.set_title('At most this share can have shone (95%)\n', loc='left', fontsize=13.5, weight='bold'); b.text(0, 1.03, 'Third search, 315 bursts, every flash counted as real', transform=b.transAxes, color=SOFT)
for q in (a, b):
    q.spines[['top', 'right']].set_visible(False); q.grid(axis='y', color='#ececec', lw=1); q.set_axisbelow(True); q.tick_params(length=0)
fig.savefig(sys.argv[1] + '.png', dpi=140, facecolor='white'); Image.open(sys.argv[1] + '.png').convert('RGB').save(sys.argv[1], quality=88); os.remove(sys.argv[1] + '.png')
