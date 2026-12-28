"""draws figure.webp from the tables here. uv run --with numpy,scipy,matplotlib,pillow python make_figure.py OUTPUT"""
import sys, io, csv, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image; from analyze import read, table, EDGE, WIN, H, SIX
INK, SOFT, GRID, BLUE, ORANGE = '#191919', '#666666', '#e6e6e6', '#257de0', '#f47230'; plt.rcParams.update({'font.size': 12, 'axes.edgecolor': '#bbbbbb', 'text.color': INK, 'axes.labelcolor': INK, 'xtick.color': SOFT, 'ytick.color': SOFT, 'font.family': 'DejaVu Sans'})
S = read(); T = table(); full = dict(zip(SIX, ('J0732+6623', 'J0413-0613', 'J0633+5614', 'J0731+4136', 'J1651+3744', 'J1320+3249'))); fig, ax = plt.subplots(4, 2, figsize=(11, 11.4), sharex=True, gridspec_kw=dict(height_ratios=[1.05, 1, 1, 1]))
def level(w, f, v): c = (((w >= 7340) & (w <= 7385)) | ((w >= 7510) & (w <= 7585))); X = np.array([w**0, (w - 7470)/100]); return f/(np.linalg.solve((X[:, c]*v[c])@X[:, c].T, (X[:, c]*v[c])@f[c])@X) - 1
def binned(w, y, v, step): e = np.arange(7330, 7592, step); i = np.digitize(w, e); k = [j for j in range(1, len(e)) if (i == j).any()]; return np.array([e[j-1] + step/2 for j in k]), np.array([100*np.average(y[i == j], weights=v[i == j]) for j in k])
for a in ax.ravel(): a.axvspan(*WIN, color='#efeff2', lw=0, zorder=0); a.axvline(EDGE, color=SOFT, lw=1.5, ls=(0, (4, 2.7)), zorder=1); a.grid(axis='y', color=GRID, lw=.8); a.set_axisbelow(True); [a.spines[s].set_visible(False) for s in ('top', 'right')]
a = ax[0, 0]; t = T['2p-1', -1, 0]; b = np.linspace(50, 200, 600); a.plot(np.interp(b, t[:, 0], t[:, 1]), b, color=INK, lw=2); a.set_ylim(55, 200); a.set_ylabel('Field (million gauss)'); a.set_title('Where the line can be, computed', loc='left', fontsize=12.5); a.text(EDGE + 8, 117, 'no field puts it here', va='center', fontsize=11.5, color=INK); a.text(EDGE - 4, 187, 'limit 7,449.5 Å', ha='right', fontsize=11.5, color=INK)
c = np.array([[float(x) for x in r.values()] for r in csv.DictReader(open(H + 'control_mean.csv'))]); a = ax[0, 1]; a.plot(c[:, 0], c[:, 1], color=BLUE, lw=2); a.set_ylim(-11, 27); a.set_title('Mean of 4,196 ordinary white dwarfs, DESI', loc='left', fontsize=12.5)
for a, k in zip(ax[1:].ravel(), SIX):
    a.axhline(0, color='#bbbbbb', lw=1, zorder=1)
    for src, col, step in (('SDSS', ORANGE, 8), ('DESI', BLUE, 4)):
        q = [s for s in S if s[0] == k and ((s[1] == 'DESI') if src == 'DESI' else (s[1] != 'DESI' and k in ('0731', '1320')))]
        if q: z = [(S[s][0], level(*S[s]), S[s][2]) for s in q]; x, y = binned(np.concatenate([u[0] for u in z]), np.concatenate([u[1] for u in z]), np.concatenate([u[2]*np.median(S[s][1])**2 for u, s in zip(z, q)]), step); a.plot(x, y, color=col, lw=2, solid_joinstyle='round', label=src if k in ('0731', '1320') else None, zorder=3 if src == 'DESI' else 2)
    a.set_ylim(-11, 27); a.set_title('WD' + full[k], loc='left', fontsize=12.5)
    if k in ('0731', '1320'): a.legend(frameon=False, loc='upper right', fontsize=11, handlelength=1.4)
for a in ax[1:, 0]: a.set_ylabel('Light above level (%)')
ax[0, 1].set_ylabel('Light above level (%)'); ax[0, 0].set_xlim(7335, 7588); [a.set_xlabel('Wavelength (Å, vacuum)') for a in ax[3]]
plt.tight_layout(h_pad=1.1, w_pad=1.6); f = io.BytesIO(); plt.savefig(f, dpi=120); Image.open(f).convert('RGB').save(sys.argv[1], 'WEBP', quality=88, method=6)
