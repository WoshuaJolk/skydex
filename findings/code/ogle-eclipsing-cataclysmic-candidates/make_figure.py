"""make_figure.py OUT.webp: draws the figure from gaia_epochs.csv, gaia_control_epochs.csv, gaia_results.csv and gaia_control_results.csv (run measure.py first)"""
import numpy as np, pandas as pd, sys, io, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image; from measure import times, beside, D
BLUE, ORANGE, AQUA, INK, SOFT = '#257de0', '#f47230', '#00a383', '#191919', '#666666'
plt.rcParams.update({'font.size': 9.5, 'text.color': INK, 'axes.labelcolor': SOFT, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.edgecolor': '#c8c8c8', 'axes.spines.top': False, 'axes.spines.right': False, 'font.family': 'DejaVu Sans'})
S = pd.read_csv(D + 'stars.csv').set_index('id'); K = pd.read_csv(D + 'control_stars.csv').set_index('id'); G = pd.concat([pd.read_csv(D + 'gaia_epochs.csv'), pd.read_csv(D + 'gaia_control_epochs.csv')]); R = pd.read_csv(D + 'gaia_results.csv'); Q = pd.read_csv(D + 'gaia_control_results.csv')
f = plt.figure(figsize=(11, 7.6), facecolor='white'); g = f.add_gridspec(2, 3, height_ratios=[1, 1.15], hspace=.24, wspace=.13, left=.082, right=.985, top=.925, bottom=.075)
def fold(ax, i, P, E, col, name):
    d = G[G.id == i]; c = (times(d.t_bjd_tcb.values) - E) / P; u = 2 * c; p = u - np.floor(u + .5); F = d.g_flux.values; F = F / beside(F, p, np.abs(p) > .15)[0]; q = (c + .25) % 1 - .25
    ax.axhspan(0, .5, color='#f1f1f1', lw=0); ax.scatter(q, F, s=20, color=col, edgecolor='white', linewidth=.5, zorder=3); ax.set_xlim(-.25, .75); ax.set_ylim(0, 1.75); ax.set_xticks([0, .5], ['eclipse 1', 'eclipse 2']); ax.set_title(name, loc='left', fontsize=9.5)
a = [f.add_subplot(g[0, k]) for k in range(3)]
fold(a[0], 'OGLE-GD-ECL-340210', S.ogle_period_d['OGLE-GD-ECL-340210'], S.mid_eclipse_hjd_utc['OGLE-GD-ECL-340210'], BLUE, 'Candidate GD-ECL-340210')
fold(a[1], 'OGLE-GD-ECL-028353', S.ogle_period_d['OGLE-GD-ECL-028353'], S.mid_eclipse_hjd_utc['OGLE-GD-ECL-028353'], ORANGE, 'Known: the old nova BT Mon')
fold(a[2], 'OGLE-GD-ECL-353407', K.ogle_period_d['OGLE-GD-ECL-353407'], K.primary_eclipse_hjd_utc['OGLE-GD-ECL-353407'], AQUA, 'Ordinary pair GD-ECL-353407')
a[0].set_ylabel('Gaia G light (beside eclipse = 1)'); a[0].text(.25, .07, 'more than half the light gone', ha='center', color=SOFT, fontsize=8.5)
for x in a[1:]: x.set_yticklabels([])
f.text(.082, .972, "On the period OGLE lists, both eclipses would hide more than half of the light. Two steady round stars cannot do that.", fontsize=10.5, weight='bold')
def rows(ax, v, lab):
    y = 0; T = []
    for grp, col, name in v:
        for r in grp.itertuples(): ax.plot([r.x - r.e, r.x + r.e], [y, y], color=col, lw=2, solid_capstyle='round', zorder=2) if r.e > 0 else None; ax.scatter(r.x, y, s=34, color=col, edgecolor='white', linewidth=.8, zorder=3); T.append((y, r.name)); y += 1
        y += .8
    ax.set_ylim(y - .6, -.8); ax.set_xlabel(lab); ax.grid(axis='x', color='#ececec', lw=.8); ax.set_axisbelow(True); ax.set_yticks([t[0] for t in T], [t[1] for t in T], fontsize=7.6); ax.tick_params(axis='y', length=0)
ax = f.add_subplot(g[1, 0:2]); mk = lambda d: pd.DataFrame(dict(x=100 * d.loss_sum, e=100 * d.loss_sum_err, name=d.id.str.replace('OGLE-', '').str.replace('-ECL', ''))).sort_values('x', ascending=False); n = R[R.group == 'candidate']; A = mk(R[(R.group == 'apart') & R.loss_sum.notna()])
N, W = mk(n[n.loss_sum.notna()]), mk(R[R.group == 'known']); W['name'] = W.name.replace({'GD-028353': 'BT Mon', 'GD-058007': 'J0734-1706'}); rows(ax, [(N, BLUE, ''), (A, BLUE, ''), (W, ORANGE, '')], 'Light lost in the two eclipses together, Gaia G (% of the light just beside the eclipse)'); k = len(N) + .8; ax.scatter(A.x, k + np.arange(len(A)), s=34, facecolor='white', edgecolor=BLUE, linewidth=1.6, zorder=4)
e = len(N) + len(A) + len(W) + 2.4; rng = np.random.default_rng(5); T = list(zip(ax.get_yticks(), [t.get_text() for t in ax.get_yticklabels()]))
for h, (grp, lab) in enumerate((('ordinary pair', 'ordinary pairs'), ('stretched pair', "stretched pairs, over 105% in Gaia's own table"))):
    v = Q[(Q.group == grp) & Q.loss_sum.notna()]; y = e + .8 + 2.9 * h; ax.scatter(100 * v.loss_sum, y + rng.uniform(-.85, .85, len(v)), s=26, color=AQUA, edgecolor='white', linewidth=.7, zorder=3); ax.text(102, y, f'{len(v)} {lab}', va='center')
ax.set_ylim(e + 5.2, -.8); ax.axvline(100, color=INK, lw=1.2); ax.set_xlim(54, 182)
ax.text(180, 8, f'{len(N)} candidates', ha='right', va='center'); ax.text(180, k, 'not counted: under 3 sigma everywhere', ha='right', va='center'); ax.text(102, k + len(A) + .8, f'{len(W)} known cataclysmic variables', va='center'); ax.text(98.5, 1.2, '100%: the limit for\ntwo steady round stars', ha='right', va='center', fontsize=8.5, color=SOFT)
b = f.add_subplot(g[1, 2]); rng = np.random.default_rng(3)
for y, (d, col, name) in enumerate(((n[n.n_outside >= 40], BLUE, 'candidates'), (R[R.group == 'known'], ORANGE, 'known'), (Q, AQUA, 'ordinary and stretched pairs'))):
    b.scatter(100 * d.scatter_outside, y + rng.uniform(-.14, .14, len(d)), s=34, color=col, edgecolor='white', linewidth=.8, zorder=3); b.text(24, y - .27, f'{len(d)} {name}', ha='right')
b.set_ylim(2.5, -.6); b.set_xlim(0, 24.5); b.set_yticks([]); b.grid(axis='x', color='#ececec', lw=.8); b.set_axisbelow(True); b.spines['left'].set_visible(False); b.set_xlabel('Flicker outside eclipse, Gaia G (%)')
m = io.BytesIO(); f.savefig(m, dpi=130, facecolor='white'); m.seek(0); Image.open(m).convert('RGB').save(sys.argv[1], 'WEBP', quality=82, method=6)
