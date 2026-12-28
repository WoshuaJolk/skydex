"""Draws figure.webp from the files in this folder.   uv run --with numpy,pandas,scipy,matplotlib,pillow python make_figure.py"""
import numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter1d
from scipy.interpolate import CubicSpline
from PIL import Image
import io, contextlib, runpy
INK, SOFT, GRID, BLUE, ORANGE, GREEN, VIOLET = '#191919', '#666666', '#e6e6e6', '#257de0', '#e0601c', '#1aa574', '#4a3aa7'   # blue = VLT, orange = SDSS, violet = Gaia, green = ZTF
plt.rcParams.update({'font.size': 9.5, 'text.color': INK, 'axes.labelcolor': SOFT, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.edgecolor': '#bbbbbb', 'axes.spines.top': False, 'axes.spines.right': False, 'axes.titlesize': 10, 'axes.titlelocation': 'left', 'axes.titlecolor': INK})
S, V = pd.read_csv('spectrum_sdss.csv'), pd.read_csv('spectrum_vlt.csv')
x = np.arange(3760, 7880, 1.5); bad = ((x > 6858) & (x < 6938)) | ((x > 7583) & (x < 7722))
PEAKS = ((3770, 3850), (4000, 4090), (4175, 4245), (4275, 4350), (4435, 4480), (4495, 4615), (4625, 4680), (4820, 4885), (5112, 5134), (5435, 5495), (6235, 6410), (6942, 7000), (7075, 7130), (7280, 7370), (7455, 7550))
def flat(d, s):                                               # the smooth curve runs through the parts without peaks
    y = np.interp(x, d.wave_vac, d.flux); g = lambda a, w: gaussian_filter1d(a, w/1.5); m = np.where(bad, 0, 1.)
    for lo, hi in PEAKS: m[(x > lo) & (x < hi)] = 0
    t = y/np.polyval(np.polyfit(x[m > 0], y[m > 0], 4), x); c = g(t*m, 60)/np.maximum(g(m, 60), 1e-9); none = bad | (np.abs(x[:, None] - d.wave_vac.to_numpy()[None]).min(1) > 3); z = 100*(g(np.where(none, 0, t), s)/np.maximum(g(1. - none, s), 1e-6)/c - 1); z[none] = np.nan; return z
v, s = flat(V, 2), flat(S, 4); B = 61.
H = pd.read_csv('hydrogen_lines.csv'); L = []; FAST = []       # FAST: lines that move by more than 12 A per million gauss
for (low, q, up), g in H.groupby(['low', 'q', 'up']):
    g = g.sort_values('field_MG'); u = np.log(g.field_MG); w, f, dw = float(CubicSpline(u, g.wave_vac)(np.log(B))), float(CubicSpline(u, g.f)(np.log(B))), float(CubicSpline(u, g.wave_vac)(np.log(B), 1))/B
    if (low, q, up) == ('2s0', -1, 1): LIM = CubicSpline(u, g.wave_vac)(np.linspace(np.log(5), np.log(150), 30001)).max()   # reddest place of the line drawn up close
    if f > .05 and abs(dw) < 12 or (low, q, up) == ('2s0', -1, 2): L.append(w)
    elif f > .05: FAST.append(w)
fig = plt.figure(figsize=(10, 9.6)); gs = fig.add_gridspec(3, 6, left=.065, right=.985, top=.965, bottom=.055, hspace=.42, wspace=1.05, height_ratios=(1, 1, .95))
for r, (lo, hi) in enumerate(((3960, 5560), (5960, 7560))):
    a = fig.add_subplot(gs[r, :]); k = (x >= lo) & (x <= hi); a.plot(x[k], v[k] + 14, color=BLUE, lw=1.1); a.plot(x[k], s[k], color=ORANGE, lw=1.1); top = 50
    for q, c, st in ((L, INK, '-'), (FAST, '#8a8a8a', (0, (1.6, 1.2)))):
        for w in q:
            if lo < w < hi: a.plot([w, w], [top - 5, top - 1], color=c, lw=1.2, ls=st, solid_capstyle='butt', dash_capstyle='butt')
    a.set(xlim=(lo, hi), ylim=(-6, top), ylabel='% above the smooth curve'); a.grid(axis='y', color=GRID, lw=.7); a.set_axisbelow(True); a.set_yticks((0, 10, 20, 30, 40))
    tx = (5148, 6450)[r]; a.text(tx, 18, 'VLT, 2.7 hours (raised by 14)', color=INK, fontsize=8.5); a.text(tx, 4.6 if r == 0 else 3.6, 'SDSS, 12 nights', color=INK, fontsize=8.5); a.text(1, 1.03, ('Marks: hydrogen at 61 million gauss. Black: H beta and H gamma. Dotted grey: H alpha lines that move fast with field' if r == 0 else 'Marks: hydrogen at 61 million gauss (H alpha)'), transform=a.transAxes, ha='right', va='bottom', color=SOFT, fontsize=8.5)
    a.set_title('Blue part of the spectrum' if r == 0 else 'Red part of the spectrum'); a.set_xlabel('wavelength in vacuum (Å)')
a = fig.add_subplot(gs[2, :2]); k = (V.wave_vac > 7060) & (V.wave_vac < 7130); w, f = V.wave_vac[k].to_numpy(), V.flux[k].to_numpy(); e = (w < 7078) | (w > 7116); f = 100*(f/np.polyval(np.polyfit(w[e] - 7090, f[e], 1), w - 7090) - 1)
a.plot(w, f, color=BLUE, lw=1.3, drawstyle='steps-mid'); a.axvline(LIM, color=INK, lw=1, ls=(0, (4, 3))); a.set(xlim=(7062, 7128), ylim=(-4, 38), title='One line up close (VLT)', xlabel='wavelength in vacuum (Å)', ylabel='% above the surroundings'); a.text(LIM - 1.5, 36.5, 'reddest place\\nin the\\ncalculation'.replace('\\n', '\n'), ha='right', va='top', fontsize=8.5)
a.grid(axis='y', color=GRID, lw=.7); a.set_axisbelow(True)
P, T0 = 149.601, 59000.; D = pd.read_csv('epochs.csv'); a = fig.add_subplot(gs[2, 2:4]); z = np.linspace(0, 2, 300); n = 8
for bands, c, m, lab, o in ((('Gaia G',), VIOLET, 'D', 'Gaia G', -.012), (('ZTF g', 'ZTF r'), GREEN, '^', 'ZTF g and r', .012)):
    q = D[D.band.isin(bands)]; ph = (q.bmjd.to_numpy() - T0)*1440/P % 1; wt = 1/(q.err.to_numpy()**2 + .01**2); y = 100*q.dmag.to_numpy(); X = np.column_stack([np.ones(len(y)), np.cos(2*np.pi*ph), np.sin(2*np.pi*ph)]); c3 = np.linalg.solve((X*wt[:, None]).T@X, X.T@(wt*y)); y = y - c3[0]; b = (ph*n).astype(int)
    my = np.array([np.average(y[b == j], weights=wt[b == j]) for j in range(n)]); ey = np.array([np.sqrt(np.average((y[b == j] - my[j])**2, weights=wt[b == j])/(b == j).sum()) for j in range(n)]); a.plot(z, c3[1]*np.cos(2*np.pi*z) + c3[2]*np.sin(2*np.pi*z), color=c, lw=1.1)
    for i in (0, 1): a.errorbar((np.arange(n) + .5)/n + i + o, my, ey, fmt=m, ms=5.5, color=c, mec='white', mew=.6, elinewidth=1, label=lab if i == 0 else None)
a.set(xlim=(0, 2), ylim=(3.1, -3.3), title='Light (fainter downwards)', xlabel='phase of the 149.601-minute cycle', ylabel='change in 0.01 mag'); a.legend(loc='upper right', ncol=2, frameon=False, fontsize=8.5, handletextpad=.2, columnspacing=.9, borderaxespad=0)
a.grid(axis='y', color=GRID, lw=.7); a.set_axisbelow(True)
import sys; sys.argv = ['check_cycle.py']
with contextlib.redirect_stdout(io.StringIO()): C = runpy.run_path('check_cycle.py')
ph, st, es, tel = C['ph'] % 1, 100*C['st'], 100*C['es'], C['I'].telescope.to_numpy(); a = fig.add_subplot(gs[2, 4:]); u = tel == 'VLT'; b = (ph*n).astype(int)
for i in (0, 1):
    my = np.array([np.average(st[~u & (b == j)], weights=es[~u & (b == j)]**-2) for j in range(n)]); ey = np.array([(es[~u & (b == j)]**-2).sum()**-.5 for j in range(n)])
    a.errorbar((np.arange(n) + .5)/n + i, my, ey, fmt='s', ms=5.5, color=ORANGE, mec='white', mew=.6, elinewidth=1, label='SDSS' if i == 0 else None); a.errorbar(ph[u] + i, st[u], es[u], fmt='o', ms=6, color=BLUE, mec='white', mew=.6, elinewidth=1, label='VLT' if i == 0 else None)
a.set(xlim=(0, 2), ylim=(68, 140), title='Strength of the emission lines', xlabel='phase of the 149.601-minute cycle', ylabel='% of the mean'); a.legend(loc='upper right', ncol=2, frameon=False, fontsize=8.5, handletextpad=.2, columnspacing=.9, borderaxespad=0)
a.grid(axis='y', color=GRID, lw=.7); a.set_axisbelow(True)
fig.savefig('figure.png', dpi=150); Image.open('figure.png').convert('RGB').save('figure.webp', quality=82, method=6)
