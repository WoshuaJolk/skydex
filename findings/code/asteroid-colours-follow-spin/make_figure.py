"""Draws the figure from the csv files and results.json (run measure.py first). usage: python make_figure.py [figure.webp]"""
import json, sys, numpy as np, measure as m
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
BLUE, ORANGE, INK, SOFT, GRID = '#257de0', '#f47230', '#191919', '#666666', '#e4e4e4'
plt.rcParams.update({'font.size': 13, 'font.family': 'DejaVu Sans', 'text.color': INK, 'axes.labelcolor': INK, 'axes.edgecolor': '#bbbbbb', 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.titlesize': 14, 'axes.titleweight': 'bold', 'axes.titlelocation': 'left'})
R = json.load(open(m.D + 'results.json')); fig = plt.figure(figsize=(11.6, 9.4), dpi=120); g = fig.add_gridspec(2, 2, hspace=.4, wspace=.24, left=.08, right=.985, top=.945, bottom=.075, height_ratios=[1.15, 1]); ax0 = None; x = np.arange(0, 361, 3); rng = np.random.default_rng(1)
for i, n in enumerate((533, 542)):
    ax = fig.add_subplot(g[0, i], sharey=ax0); ax0 = ax0 or ax; ax.axhline(0, color='#999999', lw=1); wave = lambda d: d['dx'] * np.cos(np.radians(x)) + d['dy'] * np.sin(np.radians(x))
    k = m.choose(n, 'main'); d = m.gaia(n, 'main', 9, rng); y = m.V['colour_main'][k]; e = m.V['err_main'][k]; lon, la = m.V['lon'][k], np.radians(m.V['lat'][k]); B = np.stack([np.ones(len(k)), np.sin(la), (m.V['phase'][k] - m.V['phase'][k].mean()) / 5, np.cos(la) * np.cos(np.radians(lon)), np.cos(la) * np.sin(np.radians(lon))], 1); q = np.linalg.lstsq(B / e[:, None], y / e, rcond=None)[0]; y = y - B[:, :3] @ q[:3]
    ax.errorbar(lon, y, e, fmt='o', ms=5, color=BLUE, mec='white', mew=.6, elinewidth=.8, alpha=.55, label='Gaia BP-RP, one visit each'); ax.plot(x, wave(d), color=BLUE, lw=2.4)
    z = m.ztf(n, 'chosen', 'D6', 1); c = 2 * z['colour'] * np.where(z['band'] == 'g', 1, -1); b = (z['lon'] // 45).astype(int); W = z['w'] ** 2; X, Y, E = [], [], []
    for j in range(8): s = b == j; X.append(j * 45 + 22.5); Y.append(np.average(c[s], weights=W[s])); E.append(1.25 * 1.4826 * np.median(abs(c[s] - np.median(c[s]))) / np.sqrt(s.sum()))
    ax.errorbar(X, Y, E, fmt='D', ms=8, color=ORANGE, mec='white', mew=1, elinewidth=1.8, label=f"ZTF g-r, mean of about {len(c) // 8} points each", zorder=5); ax.plot(x, wave(z), color=ORANGE, lw=2.4, ls='--')
    ax.set_title(f'({n}) {m.NAME[n].capitalize()}, turns in {m.P[n]:.2f} h'); ax.set_xlim(0, 360); ax.set_xticks(range(0, 361, 90)); ax.set_xlabel('Longitude on the asteroid facing us (degrees)'); ax.grid(axis='y', color=GRID, lw=.8); ax.set_axisbelow(True); ax.set_ylim(-68, 92)
    if i == 0: ax.set_ylabel('Colour (0.001 mag), redder upwards')
    ax.legend(loc='upper left', frameon=False, fontsize=12, handletextpad=.3, borderaxespad=.1)
ax = fig.add_subplot(g[1, 0]); T = ('true spin', "another asteroid's spin", 'half the period'); lab = ('true spin', "another\nasteroid's spin", 'half the\nspin period')
for v, c, o in (('main', '#0f3d78', -.19), ('simple', '#9dc3f2', .19)):
    h = [R[f'Gaia, {v} correction, {t}']['above_99'] for t in T]; ax.bar(np.arange(3) + o, h, .35, color=c, label=v + ' correction'); [ax.text(j + o, max(q, 12) + 1, q, ha='center', color=INK) for j, q in enumerate(h)]
ex = R['Gaia, main correction, true spin']['expected_99']; ax.axhline(ex, color=INK, lw=1.6, ls=':', label=f'expected by chance: {ex:.0f}'); ax.set_xticks(range(3), lab); ax.tick_params(axis='x', length=0, labelcolor=INK); ax.set_ylabel('Asteroids'); ax.set_title('Beating 99% of wrong spins in Gaia'); ax.legend(frameon=False, loc='upper right'); ax.set_ylim(0, 1.18 * max(R[f'Gaia, {v} correction, true spin']['above_99'] for v in ('main', 'simple')))
ax = fig.add_subplot(g[1, 1]); ax.axhline(0, color='#999999', lw=1)
for j, (s, c) in enumerate((('chosen', ORANGE), ('quiet', '#8f8f8f'))):
    P = []
    for n in dict.fromkeys(int(q) for q in m.Z[s]['number']): d = m.gaia(n, 'main', 9, rng); u = np.array([d['dx'], d['dy']]) / m.size(d); z = m.ztf(n, s, 'D6', 1); P.append((*m.along(np.array([z['dx'], z['dy']]), z['C'], u), n))
    P.sort(); X = j * 1.25 + np.linspace(-.46, .46, len(P)); ax.errorbar(X, [p[0] for p in P], [p[1] for p in P], fmt='o', ms=6, color=c, mec='white', mew=.6, elinewidth=1.2); q = R[f'ZTF, {s}, D6']; ax.plot([j * 1.25 - .5, j * 1.25 + .5], [q['mean_mmag']] * 2, color=INK, lw=2); ax.text(j * 1.25 - .5, 47, f"mean {q['mean_mmag']:.1f} ± {q['error']:.1f}", color=INK)
    for xx, p in zip(X, P):
        if p[2] in (533, 542): ax.annotate(m.NAME[p[2]].capitalize(), (xx, p[0]), (xx - .33, p[0] + (13 if p[2] == 542 else 7)), color=INK, fontsize=11.5, arrowprops=dict(arrowstyle='-', color='#999999', lw=.8, shrinkB=4))
ax.set_xticks([0, 1.25], ['25 chosen from\nGaia alone', '25 with no wave\nin Gaia']); ax.tick_params(axis='x', length=0, labelcolor=INK); ax.set_title('Test with ZTF'); ax.set_ylabel("ZTF g-r wave along Gaia's\nred side (0.001 mag)"); ax.grid(axis='y', color=GRID, lw=.8); ax.set_axisbelow(True); ax.set_ylim(-42, 54)
o = sys.argv[1] if len(sys.argv) > 1 else 'figure.webp'; fig.savefig(o, pil_kwargs={'quality': 84, 'method': 6}); print(o)
