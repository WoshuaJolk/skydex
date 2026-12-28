"""Draws the figure from the tables beside this file (numpy, matplotlib, pillow)."""
import csv, os, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: list(csv.DictReader(open(os.path.join(H, f)))); num = lambda R, k: np.array([float(r[k]) if r[k] else np.nan for r in R])
BLUE, ORANGE, INK, SOFT, GRID = '#257de0', '#f47230', '#191919', '#666666', '#e4e4e4'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 12, 'axes.edgecolor': '#b5b5b5', 'axes.labelcolor': SOFT, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.spines.top': False, 'axes.spines.right': False})
fig = plt.figure(figsize=(13, 9.4), facecolor='white'); gs = fig.add_gridspec(2, 2, hspace=.36, wspace=.16, left=.065, right=.985, top=.885, bottom=.075)
fig.text(.065, .952, 'Four luminous stars in nearby galaxies', fontsize=16, color=INK, weight='bold')
X = rd('spectra.csv')
for i, (n, vel, L) in enumerate([('NGC 253', 60, [(4861.3, 'Hβ', 0), (5018.4, 'Fe II', .1), (5890, 'Na I (absorbed)', .1)]), ('NGC 300', 180, [(4861.3, 'Hβ', 0), (5754.6, '[N II]', .1), (5875.6, 'He I', .3)]), ('NGC 5023', 340, [(4861.3, 'Hβ', 0), (7300, '[Ca II]', 0), (8542.1, 'Ca II', 0)])]):
    a = fig.add_subplot(gs[i // 2, i % 2]); R = [r for r in X if r['star'] == n]; w = num(R, 'wavelength_air'); f = num(R, 'flux'); k = (w > 4760) & (w < (6880 if n != 'NGC 5023' else 8950)); w, f = w[k], f[k]
    md = np.array([np.nanmedian(f[max(0, j - 120):j + 121]) for j in range(len(f))]); r = f / md; r = np.convolve(r, np.ones(3) / 3, 'same'); r[:2] = r[-2:] = np.nan; a.plot(w / 10, r, color=BLUE, lw=1.1); a.set_ylim(0, 5); a.set_xlim(w[0] / 10, w[-1] / 10); a.grid(axis='y', color=GRID, lw=.8); a.set_axisbelow(True)
    for l, tx, dy in L:
        x = l * (1 + vel / 299792); top = np.nanmax(r[np.abs(w - x) < 9]); a.text(x / 10, min(top + .15 + dy, 4.4), tx, ha='left' if tx == 'Hβ' else 'center', fontsize=11.5, color=INK)
    a.annotate('Hα, off the scale', (656.3 * (1 + vel / 299792), 4.75), xytext=(-8, 0), textcoords='offset points', ha='right', va='center', fontsize=11.5, color=INK); a.set_title(f'Star in {n}', loc='left', fontsize=13, color=INK); a.set_xlabel('Wavelength (nm)')
    if i % 2 == 0: a.set_ylabel('Light (starlight = 1)')
a = fig.add_subplot(gs[1, 1]); M = rd('hubble_ngc1313.csv'); m0 = num(M, 'F555W_2003_88'); d = num(M, 'F547M_2016_12') - m0; T = num(M, 'target') == 1; g = ~T & (m0 < 21.5)
a.axhline(0, color='#b5b5b5', lw=1); a.plot(m0[g], -d[g], 'o', ms=7, color='#9a9a9a', mec='white', mew=.8); a.plot(m0[T], -d[T], 'o', ms=11, color=ORANGE, mec='white', mew=.8)
a.annotate('the star', (m0[T][0], -d[T][0]), xytext=(11, 0), textcoords='offset points', va='center', fontsize=12, color=INK); a.text(20.62, .32, f'{g.sum()} other stars in the field', fontsize=11.5, color=INK, ha='center')
a.set_xlim(19.1, 21.6); a.set_ylim(-1.2, 1.2); a.grid(axis='y', color=GRID, lw=.8); a.set_axisbelow(True); a.set_title('Star in NGC 1313: brightness change, 2003 to 2016', loc='left', fontsize=13, color=INK); a.set_xlabel('Magnitude in November 2003 (Hubble)'); a.set_ylabel('Brighter by (mag)')
o = sys.argv[1] if len(sys.argv) > 1 else 'figure'; fig.savefig(o + '.png', dpi=100); Image.open(o + '.png').convert('RGB').save(o + '.webp', quality=84, method=6); print(os.path.getsize(o + '.webp') // 1024, 'KB')
