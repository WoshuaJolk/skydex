"""Draws the figure from the files in this folder.   uv run --with numpy,pandas,scipy,matplotlib,pillow python make_figure.py
With a folder of the three coadd images (first data block of roman/public/1059/L3/*158m61x38y74_{f106,f158,f213}_coadd.asdf as .npy, tangent reference as .json) as argument it also makes the Roman cut-out."""
import sys, os, json, glob
import numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.ndimage import map_coordinates
from PIL import Image
src = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else None; os.chdir(os.path.dirname(os.path.abspath(__file__))); A = os.path.abspath(os.getcwd().replace('/code/', '/assets/')); os.makedirs(A, exist_ok=True)
star = (159.27708, -59.12854)
if src:                                                                                    # 40" around J103706.5-590743, north up, east left
    n = 512; o = (np.arange(n) - (n - 1) / 2) * 40 / n; EX, NO = np.meshgrid(-o, -o); de = star[1] + NO / 3600; ra = star[0] + EX / 3600 / np.cos(np.radians(de)); ch = []
    for f in ('f213', 'f158', 'f106'):
        w = json.load(open(glob.glob(f'{src}/158m61x38y74_{f}_v*.json')[0])); im = np.load(glob.glob(f'{src}/158m61x38y74_{f}_v*.npy')[0], mmap_mode='r'); a, d, d0 = np.radians(ra - w['ra_ref']), np.radians(de), np.radians(w['dec_ref']); q = np.sin(d0) * np.sin(d) + np.cos(d0) * np.cos(d) * np.cos(a)
        x = w['x_ref'] - np.degrees(np.cos(d) * np.sin(a) / q) / w['pixel_scale_ref']; y = w['y_ref'] + np.degrees((np.cos(d0) * np.sin(d) - np.sin(d0) * np.cos(d) * np.cos(a)) / q) / w['pixel_scale_ref']
        x0, y0 = int(x.min()) - 3, int(y.min()) - 3; z = np.nan_to_num(np.array(im[y0:int(y.max()) + 4, x0:int(x.max()) + 4], float)); z = sum(map_coordinates(z, [y - y0 + i, x - x0 + j], order=1) for i in (-.7, 0, .7) for j in (-.7, 0, .7)) / 9; ch.append(z - np.median(z)); print(f, np.median(z).round(3), np.percentile(ch[-1], [16, 84, 99]).round(3))
    s = [1.0, 0.80, 0.62]; c = np.stack([np.arcsinh(np.clip(v * k, -.02, None) / .06) / np.arcsinh(6 / .06) for v, k in zip(ch, s)], -1); Image.fromarray((np.clip(c, 0, 1) ** .9 * 255).astype('uint8')).save(A + '/cutout.webp', 'WEBP', quality=80, method=6)
plt.rcParams.update({'font.family': 'Liberation Sans', 'font.size': 11, 'axes.edgecolor': '#666666', 'axes.linewidth': .8, 'xtick.color': '#666666', 'ytick.color': '#666666', 'text.color': '#191919', 'axes.labelcolor': '#666666'})
C0 = (159.214, -59.129); c = (159.29, -59.153); h = np.arange(-500, 501, 4.); GX, GY = np.meshgrid(h, h); m = 0
def am(ra, de): return (np.asarray(ra) - C0[0]) * np.cos(np.radians(np.asarray(de))) * 60, (np.asarray(de) - C0[1]) * 60
for b in 'ab': T = pd.read_csv(f'herschel_250_{b}.csv', index_col=0); e = T.index.values.astype(float); z = map_coordinates(T.values, [(GY - e[0]) / 9, (GX - e[0]) / 9], order=1); m = m + (z - np.median(z)) / 2
f, a = plt.subplots(1, 2, figsize=(11.6, 6.3), gridspec_kw={'width_ratios': [1.35, 1]}); p = a[0]
im = p.imshow(m, origin='lower', extent=[h[0] / 60, h[-1] / 60, h[0] / 60, h[-1] / 60], cmap='Greys', vmin=-60, vmax=190, interpolation='bilinear'); R = pd.read_csv('red_stars_8arcmin.csv'); X, Y = am(R.ra, R.dec); k = np.hypot(X, Y) < 8
p.plot(X[k], Y[k], 'o', ms=5, mfc='#f47230', mec='white', mew=.6, ls='none', label='red'); t = np.linspace(0, 2 * np.pi, 200); x, y = am(*c); p.plot(x + 1.5 * np.cos(t), y + 1.5 * np.sin(t), color='#257de0', lw=2); p.annotate('the entry\'s circle,\nposition corrected', (x + 1.5 * np.cos(-1.0), y + 1.5 * np.sin(-1.0)), (5.4, -6.6), ha='center', va='center', color='#191919', arrowprops=dict(arrowstyle='-', color='#257de0', lw=1.2), bbox=dict(fc='white', ec='none', alpha=.85, pad=2))
x, y = am([159.290659, 159.286601, 159.138050, 159.141771, 159.290659], [-59.165812, -59.089533, -59.091491, -59.167775, -59.165812]); p.plot(x, y, color='#191919', lw=1.2, ls=(0, (4, 3))); p.text(x[2] - .15, y[2] + .15, 'the entry\'s sky cell', ha='right', va='bottom', bbox=dict(fc='white', ec='none', alpha=.85, pad=1.5))
x, y = am(159.2504, -59.1875); p.annotate('nearby galaxy\nHIZOA J1036−59', (x - .15, y - .3), (x - 2.6, y - 2.2), ha='center', va='center', arrowprops=dict(arrowstyle='-', color='#191919', lw=1), bbox=dict(fc='white', ec='none', alpha=.85, pad=1.5))
x, y = am(*star); p.annotate('J103706.5', (x, y), (x + 3.2, y + 1.5), ha='center', va='center', arrowprops=dict(arrowstyle='-', color='#191919', lw=1), bbox=dict(fc='white', ec='none', alpha=.85, pad=1.5))
p.set_xlim(8.2, -8.2); p.set_ylim(-8.2, 8.2); p.set_xlabel('arcminutes east of RA 159.214'); p.set_ylabel('arcminutes north of Dec −59.129'); p.set_title('Red Roman sources (orange) on Herschel dust (dark = brighter at 250 µm)', loc='left', fontsize=11.5, color='#191919')
q = a[1]; N = pd.read_csv('stars_rebuilt_circle_and_knot.csv'); K = pd.read_csv('knots.csv'); k0 = K.iloc[(K.ra - 159.2745).abs().argmin()]; X, Y = am(N.ra, N.dec); x, y = am(k0.ra, k0.dec); r = np.hypot(X - x, Y - y) * 60; e = np.arange(-.4, 1.01, .1); v = N.x158[r < 18].dropna(); w = N.x158[(r > 60) & (r < 120)].dropna(); n = np.histogram(v, e)[0]; g = np.histogram(w, e)[0] / len(w) * len(v)
q.bar(e[:-1] + .05, n, width=.09, color='#f47230', label=f'within 18″ of the knot at J103706.5 ({len(v)} sources)'); q.stairs(g, e, color='#191919', lw=2, label='same number, 60″ to 120″ away'); q.set_xlabel('F158−F213 redder than stars of the same brightness (mag)'); q.set_ylabel('sources'); q.set_ylim(0, 1.32 * max(n.max(), g.max())); q.legend(frameon=False, loc='upper right', fontsize=10.5); q.set_title('Shifts in one knot are spread from 0 to 0.9 mag', loc='left', fontsize=11.5, color='#191919')
for s in ('top', 'right'): q.spines[s].set_visible(False)
q.annotate(f'J103706.5: {v.max():.1f} mag', (1.0, 1.2), (1.0, 8.0), ha='right', color='#666666'); q.annotate('', (1.0, 6.7), (.86, 6.7), arrowprops=dict(arrowstyle='->', color='#666666')); print('beyond the plot', v[v > 1].tolist())
plt.tight_layout(w_pad=2.5); plt.savefig(A + '/f.png', dpi=130); Image.open(A + '/f.png').convert('RGB').save(A + '/figure.webp', 'WEBP', quality=84, method=6); os.remove(A + '/f.png'); print({x: os.path.getsize(A + '/' + x) for x in os.listdir(A)})
