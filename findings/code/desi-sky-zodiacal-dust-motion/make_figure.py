"""Draws figure.webp from the tables in this folder.   uv run --with numpy,matplotlib,pillow python make_figure.py"""
import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from analyse import table, fine, half_shift, GRID, OK
BLUE, ORANGE, AQUA, INK, SOFT = '#257de0', '#f47230', '#00b894', '#191919', '#666666'
plt.rcParams.update({'font.size': 13, 'font.family': 'DejaVu Sans', 'axes.edgecolor': '#bbbbbb', 'axes.labelcolor': INK, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.spines.top': False, 'axes.spines.right': False})
S, d, W, G = (table(f + '.csv') for f in ('stacks_plane', 'exposures', 'wham', 'model_grid'))
fig, (a, b) = plt.subplots(2, 1, figsize=(10.5, 11), height_ratios=[1, 1.45], constrained_layout=True)
e, m, sun, ds = fine(S['evening_90_120_0_10']), fine(S['morning_90_120_0_10']), fine(S['sun']), fine(S['sun_change_per_1000kms']/1000); one = np.ones(len(GRID))
v = 2*half_shift(S['evening_90_120_0_10'], S['morning_90_120_0_10'], S['sun'], S['sun_change_per_1000kms']/1000); f = np.linalg.lstsq(np.c_[sun, ds, one][OK], ((e + m)/2)[OK], rcond=None)[0][0]
D, X = np.where(OK, e - m, np.nan)*100, v*f*ds*100
a.axhline(0, color='#dddddd', lw=1); a.plot(GRID, X, color=INK, lw=1.3, label=f'expected if sunlight is shifted by {v:.1f} km/s'); a.plot(GRID, D, 'o-', color=BLUE, ms=3.2, lw=1.6, alpha=.9, label='DESI sky, evening side minus morning side')
a.set_xlim(4438, 4562); a.set_ylim(-4, 4.4); a.set_xlabel('Wavelength in vacuum (Å)'); a.set_ylabel('Difference (% of sky light)'); a.legend(frameon=False, loc='upper left', ncols=2, fontsize=12)
a.set_title('Sunlight in the night sky: evening minus morning', loc='left', fontsize=14, color=INK)
x = np.linspace(75, 180, 60); near = np.isclose(G['height'], 5); g = lambda ecc, tilt: np.interp(x, G['sun_angle'][near & (G['ecc_scale'] == ecc) & (G['tilt_scale'] == tilt)], G['shift'][near & (G['ecc_scale'] == ecc) & (G['tilt_scale'] == tilt)])
lo, hi = g(.12, 8), g(.3, 22)
for s in (1, -1):
    b.fill_between(s*x, s*lo, s*hi, color=AQUA, alpha=.28, lw=0, label='dust circling the Sun as the Earth does (models)' if s > 0 else None)
    b.plot(s*x, s*29.8*np.sin(np.radians(x)), '--', color=SOFT, lw=1.8, label='stars, or dust at rest' if s > 0 else None)
use = abs(d['beta']) < 10; edges = np.arange(90, 181, 10); c = (edges[1:] + edges[:-1])/2; R = []
for k in ('fit1', 'fit2', 'fit3'):
    y = np.array([[np.nanmedian(d[k][use & (s*d['dlon'] >= p) & (s*d['dlon'] < q)]) for p, q in zip(edges[:-1], edges[1:])] for s in (1, -1)]); R.append(y - y.mean())       # zero: the middle between evening and morning
R = np.array(R)
for j, s in enumerate((1, -1)): b.errorbar(s*c, R.mean(0)[j], [R.mean(0)[j] - R.min(0)[j], R.max(0)[j] - R.mean(0)[j]], fmt='o', color=BLUE, ms=9, lw=2, mec='white', mew=1.2, label='DESI, mean and spread of three programs' if s > 0 else None, zorder=5)
w = (abs(W['dlon']) >= 75) & (W['beta'] < 5); b.plot(W['dlon'][w], W['V'][w], 'D', color=ORANGE, ms=7, mec='white', mew=1, label='WHAM (Reynolds et al. 2004)', zorder=4)
b.axhline(0, color='#dddddd', lw=1, zorder=0); b.set_xlim(-182, 182); b.set_xticks([-180, -150, -120, -90, 90, 120, 150, 180]); b.set_ylim(-32, 32)
b.text(-128, 9, 'MORNING SIDE\nlines shifted to the blue', ha='center', color=INK, fontsize=12.5); b.text(128, -13, 'EVENING SIDE\nlines shifted to the red', ha='center', color=INK, fontsize=12.5); b.text(0, -29.5, 'Sun in this direction', ha='center', color=SOFT, fontsize=11)
b.set_xlabel('Angle from the Sun along the ecliptic (degrees)'); b.set_ylabel('Shift (km/s), positive = moving away'); b.set_title("Shift within 10° of the planets' plane", loc='left', fontsize=14, color=INK)
b.legend(frameon=False, loc='upper center', bbox_to_anchor=(.455, .985), fontsize=11.5)
fig.savefig('figure.png', dpi=130, facecolor='white')
from PIL import Image
Image.open('figure.png').convert('RGB').save('figure.webp', quality=82, method=6)
