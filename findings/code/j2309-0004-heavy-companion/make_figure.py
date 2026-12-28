"""Figure of the entry: K2 light and velocities folded on the 11.735-hour orbit. Run orbit.py first (needs numbers.json)."""
import csv, json, sys
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from orbit import load_light, waves, T0
n = json.load(open('numbers.json')); f, ph, K, g = n['f_orb'], n['phase'], n['K'][0], n['gamma'][0]; INK, SEC, BLUE, ORANGE, GRID = '#191919', '#666666', '#257de0', '#f47230', '#e6e6e6'
plt.rcParams.update({'font.size': 12, 'text.color': INK, 'axes.edgecolor': '#b0b0b0', 'axes.labelcolor': SEC, 'xtick.color': SEC, 'ytick.color': SEC, 'font.family': 'DejaVu Sans'})
t, y, s, S = load_light()['K2']; W = waves(t, f); c = np.linalg.lstsq(np.c_[W, S], y, rcond=None)[0]; r = 1e3*(y-S@c[4:]); r -= r.mean(); p = (f*(t-T0)-ph) % 1
nb = 24; b = (p*nb).astype(int); m = np.array([r[b == i].mean() for i in range(nb)]); e = np.array([r[b == i].std()/np.sqrt((b == i).sum()) for i in range(nb)]); x = (np.arange(nb)+.5)/nb
fig, (a1, a2) = plt.subplots(2, 1, figsize=(9, 9.2), sharex=True, gridspec_kw=dict(height_ratios=(1, 1.35), hspace=.22, left=.115, right=.97, top=.94, bottom=.075))
q = np.linspace(-.03, 2.03, 801); Q = waves(T0+(q+ph)/f, f)@c[:4]*1e3
a1.plot(q, Q, color=SEC, lw=2, zorder=2)
for k in (0, 1): a1.errorbar(x+k, m, e, fmt='o', color=BLUE, ms=7, mec='white', mew=1, elinewidth=1.3, zorder=3)
a1.set_ylabel('brightness, parts per thousand'); a1.set_title('Light (K2, December 2016 to March 2017): two humps per orbit, one higher', loc='left', fontsize=13, color=INK)
V = n['velocities']; T = {i['exposure']: float(i['bjd_tdb_minus_2450000']) for i in csv.DictReader(open('exposures.csv'))}; so = np.array([[float(z) for z in i.values()] for i in csv.DictReader(open('soar_2018.csv'))])
a2.plot(q, g-K*np.cos(2*np.pi*q), color=SEC, lw=2, zorder=2)
for k in (0, 1):
    a2.errorbar((f*(so[:, 0]-T0)-ph) % 1+k, so[:, 1], so[:, 2], fmt='o', mfc='white', mec='#8c8c8c', ecolor='#b8b8b8', ms=6, mew=1.4, elinewidth=1.1, zorder=3, label='SOAR 2018, published (not used in the fit)' if k == 0 else None)
    for y0, col, lab in (('2000', BLUE, 'SDSS, 2000 (one night)'), ('202', ORANGE, 'SDSS, 2022 and 2024')):
        z = [i for i in V if i.startswith(y0)]; a2.errorbar([(f*(T[i]-T0)-ph) % 1+k for i in z], [V[i][0] for i in z], [V[i][1] for i in z], fmt='o' if y0 == '2000' else 'D', color=col, ms=9, mec='white', mew=1.2, elinewidth=1.6, zorder=5, label=lab if k == 0 else None)
a2.set_ylabel('velocity, km/s (minus = toward us)'); a2.set_xlabel('orbital phase (0 and 1 = moving toward us fastest; one orbit = 11.735 hours; shown twice)'); a2.set_title('Speed along our line of sight: once around per orbit, 200 ± 10 km/s to each side', loc='left', fontsize=13, color=INK); a2.set_ylim(-320, 245)
h, l = a2.get_legend_handles_labels(); o = [l.index(z) for z in ('SDSS, 2000 (one night)', 'SDSS, 2022 and 2024', 'SOAR 2018, published (not used in the fit)')]; a2.legend([h[i] for i in o], [l[i] for i in o], loc='upper center', ncol=3, frameon=False, fontsize=10.5, handletextpad=.2, columnspacing=1.2)
for a in (a1, a2): a.grid(color=GRID, lw=.8); a.set_axisbelow(True); a.spines[['top', 'right']].set_visible(False); a.set_xlim(-.03, 2.03)
fig.savefig(sys.argv[1] if len(sys.argv) > 1 else 'figure.png', dpi=130)
