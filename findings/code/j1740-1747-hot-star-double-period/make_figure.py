"""Draws the figure from the CSV files and numbers.json (run measure.py first)."""
import csv, io, json, os, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
H = os.path.dirname(os.path.abspath(__file__))+'/'; N = json.load(open(H+'numbers.json')); P, T0 = N['cycle_d'], N['T0']; TAU = 2*np.pi
BLUE, ORANGE, AQUA, INK, SOFT, GRID = '#257de0', '#f47230', '#00b894', '#191919', '#666666', '#e6e6e6'
plt.rcParams.update({'font.size': 12, 'font.family': 'sans-serif', 'font.sans-serif': ['Liberation Sans', 'DejaVu Sans'], 'text.color': INK, 'axes.labelcolor': SOFT, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.edgecolor': '#9c9c9c'})
D = {}
for r in csv.DictReader(open(H+'light_curves.csv')): D.setdefault(r['survey'], []).append((float(r['bjd_tdb']), float(r['mag']), float(r['err']), r['camera']))
D = {k: [np.array(v) for v in zip(*q)] for k, q in D.items()}; z = np.loadtxt(H+'tess_s92.csv', delimiter=',', skiprows=1); D['TESS'] = [z[:, 0], z[:, 1], np.full(len(z), .047), np.full(len(z), '-')]
des = lambda t: np.column_stack([g(k*TAU*(t-T0)/P) for k in (1, 2, 3, 4) for g in (np.cos, np.sin)])
def fit(n):
    t, y, e, c = D[n]; e = np.hypot(e, .002 if n == 'Gaia_G' else 0); k = np.isin(c, [u for u in np.unique(c) if (c == u).sum() >= 40]); t, y, e, c = t[k], y[k], e[k], c[k]
    for _ in range(5):
        u = np.unique(c); Z = np.column_stack([(c == a)*1. for a in u]); A = np.column_stack([Z, des(t)]); x = np.linalg.lstsq(A/e[:, None], y/e, rcond=None)[0]; r = y-A@x; s = 1.4826*np.median(abs(r-np.median(r))); k = abs(r) < 4*s
        if k.all(): break
        t, y, e, c = t[k], y[k], e[k], c[k]
    return t, y-Z@x[:Z.shape[1]], e*r.std()/np.sqrt(np.mean(e**2)), x[Z.shape[1]:]
F = {n: fit(n) for n in ('Gaia_G', 'ASASSN_V', 'ASASSN_g', 'ZTF_g', 'ZTF_r', 'TESS')}; a0 = np.hypot(*F['Gaia_G'][3][2:4])
fig, ax = plt.subplots(2, 2, figsize=(11, 8.2), gridspec_kw=dict(width_ratios=[1.45, 1], hspace=.36, wspace=.33)); X = np.linspace(-.25, 1.25, 400)
def panel(a, ph, y, e, title):
    for k in (-1, 0, 1): q = (ph+k > -.25) & (ph+k < 1.25); a.errorbar(ph[q]+k, 1e3*y[q], 1e3*e[q], fmt='o', ms=6, color=BLUE, mec='white', mew=.7, elinewidth=1, zorder=3)
    m = 1e3*des(T0+X*P)@F['Gaia_G'][3]; a.plot(X, m, color=INK, lw=1.3, alpha=.55, zorder=2); d = [1e3*(des(np.array([T0+p*P]))@F['Gaia_G'][3])[0] for p in (0, .5)]
    a.axhline(d[0], color=ORANGE, lw=1.4, ls=(0, (5, 3)), zorder=1); a.axhline(d[1], color=AQUA, lw=1.4, ls=(0, (5, 3)), zorder=1); a.set_ylim(102, -76); a.set_xlim(-.25, 1.25); a.set_title(title, loc='left', fontsize=12.5); a.grid(color=GRID, lw=.7); a.set_ylabel('fainter   (mmag)   brighter')
    a.text(0, d[0]+6, 'deeper dip', ha='center', va='top', color=INK, fontsize=11); a.text(.5, d[0]+6, 'shallower dip', ha='center', va='top', color=INK, fontsize=11)
t, y, e, x = F['Gaia_G']; panel(ax[0, 0], ((t-T0)/P) % 1, y, e, 'Gaia, 62 visits, 2014 to 2020')
S = [np.zeros(24), np.zeros(24), np.zeros(24)]
for n in list(F)[1:]: t, y, e, x = F[n]; k = a0/np.hypot(*x[2:4]); i = np.floor((((t-T0)/P) % 1)*24).astype(int); w = 1/(e*k)**2; S[0] += np.bincount(i, w, 24); S[1] += np.bincount(i, w*y*k, 24); S[2] += np.bincount(i, w*(((t-T0)/P) % 1), 24)
panel(ax[1, 0], S[2]/S[0], S[1]/S[0], S[0]**-.5, 'ASAS-SN, ZTF and TESS together, averages'); ax[1, 0].set_xlabel('position in the 4.4496-hour cycle')
a = ax[0, 1]; nm = [('Gaia_G', 'Gaia G'), ('ASASSN_V', 'ASAS-SN V'), ('ASASSN_g', 'ASAS-SN g'), ('ZTF_g', 'ZTF g'), ('ZTF_r', 'ZTF r'), ('TESS', 'TESS')]
for i, (n, l) in enumerate(nm): a.errorbar(N['dip_difference_mmag_'+n], -i, xerr=N['dip_difference_err_'+n], fmt='o', ms=7, color=BLUE, mec='white', mew=.8, elinewidth=1.6)
a.axvline(0, color=INK, lw=1); a.text(.7, .62, 'equal dips', color=SOFT, fontsize=11, va='center'); a.set_yticks([-i for i in range(6)], [l for _, l in nm]); a.set_ylim(-5.6, 1); a.set_xlim(-3, 34); a.grid(axis='x', color=GRID, lw=.7); a.set_title('How much deeper is the deeper dip?', loc='left', fontsize=12.5); a.set_xlabel('mmag, in each survey\'s own light'); a.tick_params(axis='y', length=0)
a = ax[1, 1]; C = list(csv.DictReader(open(H+'control_stars.csv'))); q = [(float(r['balmer_jump_mag']), float(r['bp_rp_amplitude_ratio'])) for r in C if r['kind'] == 'delta Scuti' and r['balmer_jump_mag']]; b = [(float(r['balmer_jump_mag']), float(r['published_teff'])) for r in C if r['kind'] == 'B star']
a.scatter(*zip(*q), s=38, color=ORANGE, edgecolor='white', linewidth=.7, zorder=3); a.errorbar(N['jump'], N['ratio_Gaia_BP_Gaia_RP'][0], yerr=N['ratio_Gaia_BP_Gaia_RP'][1], fmt='D', ms=9, color=BLUE, mec='white', mew=.8, elinewidth=1.6, zorder=4)
for j, T in b: a.plot([j, j], [.9, .945], color=AQUA, lw=2)
a.text(N['jump']+.05, N['ratio_Gaia_BP_Gaia_RP'][0], 'J1740-1747', va='center'); a.text(1.2, 1.93, f'{len(q)} delta Scuti pulsators', ha='center', va='center'); a.text(.43, .975, f'{len(b)} B stars, {min(T for _, T in b)/1e3:.0f},000 to {max(T for _, T in b)/1e3:.0f},000 K', va='center')
a.set_ylim(.9, 2.0); a.set_xlim(.35, 1.72); a.grid(color=GRID, lw=.7); a.set_title('Not like the pulsators', loc='left', fontsize=12.5); a.set_xlabel('Balmer jump in Gaia\'s spectrum (mag)'); a.set_ylabel('size of the wave, blue / red')
for a in ax.ravel(): a.set_axisbelow(True); [a.spines[s].set_visible(False) for s in ('top', 'right')]
b = io.BytesIO(); fig.savefig(b, dpi=130, bbox_inches='tight', facecolor='white'); out = sys.argv[1] if len(sys.argv) > 1 else H+'figure.webp'; Image.open(b).convert('RGB').save(out, 'WEBP', quality=86, method=6); print(out, os.path.getsize(out)//1000, 'kB')
