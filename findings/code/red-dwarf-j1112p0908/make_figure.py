"""Draws the figure from the tables in this folder, after measure.py.   uv run --with numpy,matplotlib,pillow python make_figure.py OUT.webp"""
import sys, io, csv, json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
INK, SEC, GRID, BLUE, ORANGE, GREY = '#191919', '#666666', '#e7e7e7', '#257de0', '#f47230', '#b4b4b4'; N = json.load(open('numbers.json'))
plt.rcParams.update({'font.size': 12, 'font.family': 'DejaVu Sans', 'axes.edgecolor': '#c2c2c2', 'axes.labelcolor': INK, 'xtick.color': SEC, 'ytick.color': SEC, 'text.color': INK, 'axes.spines.top': False, 'axes.spines.right': False})
fig = plt.figure(figsize=(13, 8.6)); gs = fig.add_gridspec(2, 2, width_ratios=[1, 1.35], left=.06, right=.985, top=.875, bottom=.08, wspace=.17, hspace=.42); a = fig.add_subplot(gs[0, 0]); v = fig.add_subplot(gs[1, 0]); r = fig.add_subplot(gs[:, 1])
for x in (a, v, r): x.grid(axis='y', color=GRID, lw=.8); x.set_axisbelow(True)
P, T0 = N['period_days'], N['main_maximum_BJD_TDB'] - 2455197.5
for s, c, off in (('B', ORANGE, 3.10), ('A', BLUE, 0)):
    d = np.array([[float(q[k]) for k in ('time_tcb', 'g_flux', 'g_flux_error')] for q in csv.DictReader(open('gaia_visits.csv')) if q['star'] == s and q['clean'] == '1']); t = d[:, 0] - 1.550519768e-8 * (d[:, 0] + 2455197.5 - 2443144.5003725); p = ((t - T0) / P) % 1; g = 25.6273 - 2.5 * np.log10(d[:, 1]) + off
    for k in (0, 1): a.plot(p + k, g, 'o', ms=5.5, c=c, mec='white', mew=.6)
a.set_ylim(17.75, 16.93); a.set_xlim(0, 2); a.set_xlabel('cycles of 3.9218 hours (two shown)'); a.set_ylabel('Gaia G (magnitude)'); a.set_title('Light: two humps in every cycle', loc='left', fontsize=13); a.text(.02, 16.985, 'K star, moved down by 3.1 mag', color=SEC, fontsize=10.5); a.text(.60, 17.27, 'red dwarf', color=SEC, fontsize=10.5, ha='left')
D = np.genfromtxt('colour.csv', delimiter=',', names=True); W = D['wavelength_nm']; C = np.array([[float(x) for x in l[2:]] for l in csv.reader(q for q in open('comparison_curves.csv') if q[0] != '#') if l[0] != 'band']); B = np.array([l[0] == 'bp' for l in csv.reader(q for q in open('comparison_curves.csv') if q[0] != '#') if l[0] != 'band'])
cut = int(np.where(np.diff(W) < 0)[0][0]) + 1 if (np.diff(W) < 0).any() else int((W < 645).sum()); parts = (slice(0, cut), slice(cut, None))
for n, (s, b) in enumerate(zip(parts, (B, ~B))):
    c = C[b]; c = c[np.argsort(c[:, 0])]
    for j in range(19): r.plot(c[:, 0], c[:, 1 + 2 * j], c=GREY, lw=1, alpha=.75, label='19 other red variable stars' if n + j == 0 else None)
    k = W[s] > 455 if n == 0 else W[s] > 0; r.errorbar(W[s][k], D['star_B_ratio'][s][k], D['star_B_error'][s][k], c=ORANGE, lw=2, label='K star next to it, same visits' if n == 0 else None); r.errorbar(W[s][k], D['ratio'][s][k], D['ratio_error'][s][k], c=BLUE, lw=2.4, elinewidth=1.2, label='J1112+0908' if n == 0 else None)
r.set_xlim(445, 1020); r.set_ylim(-.15, 2.25); r.set_xlabel('wavelength (nanometres)'); r.set_ylabel('added light / faint light, for each doubling of G'); r.set_title('Colour of the added light', loc='left', fontsize=13)
h, l = r.get_legend_handles_labels(); o = [l.index(x) for x in ('J1112+0908', 'K star next to it, same visits', '19 other red variable stars')]; r.legend([h[i] for i in o], [l[i] for i in o], frameon=False, loc='upper right', fontsize=11)
Q = np.genfromtxt('velocity_scan.csv', delimiter=',', names=True); x = Q['velocity_kms']
for j, c, X, h_, tx in ((1, '#9cc5f5', -45, 'center', 'first exposure'), (2, BLUE, -240, 'center', '21 minutes later')): q = Q[f'misfit_exposure{j}']; z = (q.max() - q) / (q.max() - q.min()); v.plot(x, z, c=c, lw=2.4); v.text(X, 1.035, tx, ha=h_, fontsize=10.5)
v.axvline(53.1, c=ORANGE, lw=2, ls=(0, (4, 3))); v.text(62, 1.035, 'K star (Gaia)', fontsize=10.5); v.set_xlim(-400, 300); v.set_ylim(0, 1.13); v.set_xlabel('velocity along our line of sight (km/s)'); v.set_ylabel('match with a red dwarf (1 = best)'); v.set_title('SDSS spectra: the red dwarf changes velocity', loc='left', fontsize=13)
fig.text(.02, .945, 'J1112+0908: added light in bands of colour, and a fast-moving red dwarf', fontsize=16, weight='bold')
z = io.BytesIO(); fig.savefig(z, dpi=120); im = Image.open(z).convert('RGB'); im.save(sys.argv[1], quality=86, method=6); print(im.size)
