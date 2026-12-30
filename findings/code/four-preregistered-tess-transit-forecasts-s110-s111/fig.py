"""Figure 1: Sector 110/111 flux around the predicted transit times, stacked and binned, against the forecast."""
import sys, os, json, glob, csv
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
W = sys.argv[1]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'score4.py'), encoding='utf8').read().split('results = {}')[0]
sys.argv = ['x', W + '/pflc', W + '/pf', W + '/pfout']; exec(src)

def stack(t, f, tcs, T14):
    xs, ys = [], []
    for tc in tcs:
        if one(t, f, tc, T14) is None: continue
        loc = np.abs(t - tc) < 3 * T14; oot = loc & (np.abs(t - tc) > 0.75 * T14)
        c = np.polyfit(t[oot] - tc, f[oot], 2)
        xs.append((t[loc] - tc) * 24); ys.append((f[loc] / np.polyval(c, t[loc] - tc) - 1) * 1e6)
    return np.concatenate(xs), np.concatenate(ys)

panels = []
E = json.load(open(glob.glob(W + '/pf/23175179/zip/*/ephemeris_final.json')[0]))
t, f, e = spoc(W + '/pflc/tic4206066_s110_lc.fits')
for s, ex in (('A', 442), ('B', 586)):
    panels.append((f'TIC 4206066 signal {s} (Rabtsevich), S110, 2-min', *stack(t, f, [x['tc_btjd'] for x in E[s]['epochs']], E[s]['T14']), E[s]['T14'], ex, 20))
pre = json.load(open(W + '/pf/24304534/prereg_S111.json'))
t, f, e = cutout(W + '/pflc/tic143901397_s111_cut.zip', 2.5)
T14 = pre['ephemeris']['duration_h'] / 24
panels.append(('TIC 143901397 (Drack), S111, FFI cutout', *stack(t, f, [x['btjd'] for x in pre['predicted_transits']], T14), T14, pre['ephemeris']['expected_depth_ppm'], 30))
for rec, tic in (('24182428', 152439533), ('24182150', 97797589)):
    row = [r for r in csv.DictReader(open(f'{W}/pf/{rec}/ephemerides.csv')) if int(r['tic']) == tic][0]
    P, T0, T14 = float(row['period_d']), float(row['t0_bjd_tdb']) - 2457000, float(row['t14_h']) / 24
    t, f, e = cutout(f'{W}/pflc/tic{tic}_s110_cut.zip', 1.5)
    n0, n1 = int(np.ceil((t.min() - T0) / P)), int(np.floor((t.max() - T0) / P))
    panels.append((f'TIC {tic} (Patil), S110, FFI cutout', *stack(t, f, [T0 + n * P for n in range(n0, n1 + 1)], T14), T14, float(row['depth_ppm']), 30))

fig, ax = plt.subplots(2, 3, figsize=(10.5, 6.2)); ax = ax.ravel()
for a, (title, x, y, T14, ex, bm) in zip(ax, panels):
    a.plot(x, y, '.', ms=1.2, color='#c9c9c9', zorder=1)
    edges = np.arange(-3 * T14 * 24, 3 * T14 * 24 + 1e-9, bm / 60); mid = (edges[1:] + edges[:-1]) / 2
    idx = np.digitize(x, edges) - 1
    mb = np.array([np.mean(y[idx == i]) if np.sum(idx == i) > 2 else np.nan for i in range(len(mid))])
    eb = np.array([np.std(y[idx == i]) / np.sqrt(np.sum(idx == i)) if np.sum(idx == i) > 2 else np.nan for i in range(len(mid))])
    a.errorbar(mid, mb, yerr=eb, fmt='o', ms=3.5, color='#2a5ea8', lw=0.8, zorder=3, label=f'{bm}-min bins')
    h = T14 * 24 / 2
    a.plot([-3 * T14 * 24, -h, -h, h, h, 3 * T14 * 24], [0, 0, -ex, -ex, 0, 0], color='#b8433f', lw=1.4, zorder=2, label=f'forecast ({ex:.0f} ppm)')
    sd = np.nanstd(mb); a.set_ylim(-max(2.2 * ex, 0) - 2 * sd, 1.3 * ex + 2 * sd)
    a.set_title(title, fontsize=8.2, loc='left'); a.set_xlabel('Hours from predicted mid-transit', fontsize=8); a.set_ylabel('Flux change (ppm)', fontsize=8)
    a.tick_params(labelsize=7.5); a.legend(fontsize=6.8, frameon=False, loc='lower left')
ax[-1].axis('off')
plt.tight_layout(); plt.savefig(W + '/pfnote/fig1.png', dpi=160); print('ok')
