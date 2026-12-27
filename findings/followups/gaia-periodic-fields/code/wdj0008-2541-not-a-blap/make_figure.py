"""Draws the figure from brightness.csv and colours.csv. usage: make_figure.py <output.webp>. Needs numpy, matplotlib, pillow."""
import csv, os, sys, io, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)) + '/'; P = 2187.54748 / 86400; TM = 2458000.51567; A = .0582     # Gaia alone: period, maximum light, half-size (check.py)
INK, SOFT, BLUE, ORANGE, GRID = '#191919', '#666666', '#257de0', '#f47230', '#e3e3e3'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 12.5, 'text.color': INK, 'axes.labelcolor': INK, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.edgecolor': '#bbbbbb', 'axes.spines.top': False, 'axes.spines.right': False})
R = list(csv.DictReader(open(H + 'brightness.csv'))); fig = plt.figure(figsize=(12, 6.9), dpi=110); g = fig.add_gridspec(4, 2, width_ratios=[1.12, 1], left=.075, right=.985, top=.90, bottom=.105, hspace=.16, wspace=.2, height_ratios=[1.35, 1, 1, 1]); x = np.linspace(0, 2, 300); first = None
for i, (sv, lab, nb) in enumerate((('gaia', 'Gaia, 77 of 78 visits (2014 to 2019)', 0), ('ps1', 'Pan-STARRS, 43 points in 8 averages (2010 to 2014)', 8), ('skymapper', 'SkyMapper, 26 points in 5 averages (2015 to 2021)', 5), ('ztf', 'ZTF, 80 of 86 points in 8 averages (2018 to 2022)', 8))):
    ax = fig.add_subplot(g[i, 0], sharex=first); first = first or ax; ph, m, e = [], [], []
    for b in sorted({r['band'] for r in R if r['survey'] == sv}):
        a = np.array([[float(r[k]) for k in ('bjd_tdb', 'mag', 'err')] for r in R if r['survey'] == sv and r['band'] == b]); p = ((a[:, 0] - TM) / P) % 1; w = 1 / (a[:, 2]**2 + .01**2)
        X = np.column_stack([np.ones(len(p)), np.cos(2 * np.pi * p), np.sin(2 * np.pi * p)]); c = np.linalg.lstsq(X * np.sqrt(w)[:, None], a[:, 1] * np.sqrt(w), rcond=None)[0][0] if len(p) > 6 else np.average(a[:, 1], weights=w)
        c = np.median(a[:, 1]) if sv == 'ztf' else c; ph += list(p); m += list(c - a[:, 1]); e += list(np.hypot(a[:, 2], .01))
    ph, m, e = map(np.array, (ph, m, e))
    if sv == 'ztf': k = abs(m) < .3; ph, m, e = ph[k], m[k], e[k]         # as in the second ZTF test of check.py
    if nb: k = (ph * nb).astype(int); w = 1 / e**2; ph, m, e = np.array([(np.average(ph[k == j], weights=w[k == j]), np.average(m[k == j], weights=w[k == j]), w[k == j].sum()**-.5) for j in range(nb) if (k == j).any()]).T
    if sv == 'gaia': k = e < .2; ph, m, e = ph[k], m[k], e[k]      # one visit with an error of 0.28 mag is left out of the drawing only
    ax.axhline(0, color=GRID, lw=1, zorder=0); ax.plot(x, A * np.cos(2 * np.pi * x), color=ORANGE, lw=2, zorder=2)
    for o in (0, 1): ax.errorbar(ph + o, m, e, fmt='o', ms=6 if nb else 4.5, color=BLUE, ecolor='#9cc3f0', elinewidth=1.3, mec='white', mew=.7, zorder=3)
    ax.set_ylim(-.19, .30) if i else ax.set_ylim(-.23, .26); ax.set_xlim(0, 2); ax.set_yticks([-.1, 0, .1] if i else [-.2, -.1, 0, .1]); ax.text(.012, .97, lab, transform=ax.transAxes, va='top', fontsize=12); ax.tick_params(labelbottom=i == 3, length=3)
    if i == 0: ax.annotate('wave fitted to Gaia alone', (1.0, .0582), (1.16, .135), fontsize=11, color=SOFT, arrowprops=dict(arrowstyle='-', color=SOFT, lw=.8))
ax.set_xlabel('cycles of 36.459 minutes (two shown)'); fig.text(.012, .5, 'magnitudes brighter than average', rotation=90, va='center'); fig.text(.075, .945, 'One 36-minute wave in four surveys', fontsize=14, weight='bold')
ax = fig.add_subplot(g[:, 1]); C = list(csv.DictReader(open(H + 'colours.csv'))); lam, obs, err, dust = [np.array([float(r[k]) for r in C]) for k in ('wavelength_A', 'mag_ab', 'err', 'dust_per_ebv')]; red = np.array([r['band'].split()[-1] in 'griz' for r in C]); o = np.argsort(lam)
mod = lambda T: np.array([float(r[f'tmap7_{T}']) for r in C]); d = obs - .0174 * dust; n = lambda y: -(y - mod(35)) + np.average((y - mod(35))[red], weights=1 / (err**2 + .03**2)[red])
for T, c, off in ((35, SOFT, (6, 7)), (60, SOFT, (6, 5)), (150, ORANGE, (6, 5))): ax.plot(lam[o], n(mod(T))[o], color=c, lw=2, ls='-' if T != 60 else (0, (5, 3)), zorder=2)
ax.errorbar(lam, n(d), np.hypot(err, np.where(red, .03, .07)), fmt='o', ms=8, color=BLUE, ecolor='#9cc3f0', elinewidth=1.6, mec='white', mew=1, zorder=3)
ax.set_xscale('log'); ax.set_xticks([1500, 2500, 4000, 6000, 9000]); ax.set_xticklabels(['1500', '2500', '4000', '6000', '9000']); ax.minorticks_off(); ax.set_xlim(1400, 9800); ax.set_ylim(-.17, .92); ax.set_axisbelow(True); ax.grid(axis='y', color=GRID, lw=1); ax.tick_params(length=3)
ax.text(2600, .60, 'this star, ten brightnesses', fontsize=12); ax.text(1480, -.055, '35,000 K: the hottest of that class', fontsize=12, color=SOFT); ax.text(1480, .185, '60,000 K', fontsize=12, color=SOFT)
ax.annotate('150,000 K fits best', (2620, .36), (4050, .47), fontsize=12, arrowprops=dict(arrowstyle='-', color=SOFT, lw=.8))
ax.set_xlabel('wavelength (angstrom)'); ax.set_ylabel('magnitudes brighter than a 35,000 K star\nof the same visible light'); fig.text(.555, .945, 'Too hot for a blue large-amplitude pulsator', fontsize=14, weight='bold')
b = io.BytesIO(); fig.savefig(b, format='png', facecolor='white'); Image.open(b).convert('RGB').save(sys.argv[1], 'WEBP', quality=86, method=6); print(sys.argv[1].split('/')[-1], os.path.getsize(sys.argv[1]), 'bytes')
