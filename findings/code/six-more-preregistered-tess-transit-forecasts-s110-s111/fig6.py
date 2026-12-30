"""Figure 1 of the second note: stacked flux around the predicted transit times for the six forecasts."""
import sys, os, json, csv, zipfile, io
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
W = sys.argv[1]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'score4.py'), encoding='utf8').read().split('results = {}')[0]
sys.argv = ['x', W + '/pflc2', W + '/pf2', W + '/pfout2']; exec(src)
R = json.load(open(W + '/pfout2/results6.json'))

def stack(t, f, tcs, T14):
    xs, ys = [], []
    for tc in tcs:
        if one(t, f, tc, T14) is None: continue
        loc = np.abs(t - tc) < 3 * T14; oot = loc & (np.abs(t - tc) > 0.75 * T14)
        c = np.polyfit(t[oot] - tc, f[oot], 2)
        xs.append((t[loc] - tc) * 24); ys.append((f[loc] / np.polyval(c, t[loc] - tc) - 1) * 1e6)
    return np.concatenate(xs), np.concatenate(ys)

P_ = []
for rec, tic, secs in (('23293798', 458191673, (111,)), ('24045879', 65973133, (110, 111)), ('24040695', 66979777, (110,)), ('24040695', 49773023, (110,))):
    if rec == '23293798':
        T14, ex = 1.68 / 24, 802
    else:
        par = json.load(open(f'{W}/pf2/{rec}/TIC{tic}_parameters.json')); T14, ex = par['t14_h'][1] / 24, par['depth_ppm_model']
    t = np.concatenate([cutout(f'{W}/pflc2/tic{tic}_s{s}_cut.zip', 1.5)[0] for s in secs]); f = np.concatenate([cutout(f'{W}/pflc2/tic{tic}_s{s}_cut.zip', 1.5)[1] for s in secs])
    tcs = [x[0] for x in R[f'TIC {tic}']['per_transit']]
    who = 'Barve' if rec == '23293798' else 'Bastidas Acosta'
    P_.append((f'TIC {tic} ({who}), S{"+".join(map(str, secs))}', *stack(t, f, tcs, T14), T14, ex))
t, f, e = cutout(f'{W}/pflc2/tic50099421_s110_cut.zip', 1.5)
P_.append(('TIC 50099421 (Barve), S110', *stack(t, f, [4354.4482, 4365.5231], 2.6 / 24), 2.6 / 24, 889))
z = zipfile.ZipFile(W + '/pf2/23297362/preregistration_package.zip'); pre = json.loads(z.read('prereg/prereg_TOI-6284.json')); kn = pre['known'][0]
xs, ys = [], []
for lab, (t, f) in (('a', spoc(W + '/pflc2/tic286763141_s110_lc.fits')[:2]), ('b', cutout(W + '/pflc2/tic286763141_s111_cut.zip', 2.0)[:2])):
    ph_ = ((t - kn['t0']) / kn['p'] + 0.5) % 1 - 0.5; m = np.abs(ph_ * kn['p']) > (kn['dur_h'] / 24 / 2 + 0.03); t, f = t[m], f[m]
    key = 'TOI-6284 S110 2-min' if lab == 'a' else 'TOI-6284 S111 FFI'
    x, y = stack(t, f, [r[0] for r in R[key]['per_transit'] if r[1] is not None], pre['T14_h'] / 24); xs.append(x); ys.append(y)
P_.append(('TOI-6284 (Brown), S110 2-min + S111 FFI', np.concatenate(xs), np.concatenate(ys), pre['T14_h'] / 24, pre['k2_ppm']))

fig, ax = plt.subplots(2, 3, figsize=(10.5, 6.2)); ax = ax.ravel()
for a, (title, x, y, T14, ex) in zip(ax, P_):
    bm = 30
    a.plot(x, y, '.', ms=1.2, color='#c9c9c9', zorder=1)
    edges = np.arange(-3 * T14 * 24, 3 * T14 * 24 + 1e-9, bm / 60); mid = (edges[1:] + edges[:-1]) / 2
    idx = np.digitize(x, edges) - 1
    mb = np.array([np.mean(y[idx == i]) if np.sum(idx == i) > 2 else np.nan for i in range(len(mid))])
    eb = np.array([np.std(y[idx == i]) / np.sqrt(np.sum(idx == i)) if np.sum(idx == i) > 2 else np.nan for i in range(len(mid))])
    a.errorbar(mid, mb, yerr=eb, fmt='o', ms=3.5, color='#2a5ea8', lw=0.8, zorder=3, label=f'{bm}-min bins')
    h = T14 * 24 / 2
    a.plot([-3 * T14 * 24, -h, -h, h, h, 3 * T14 * 24], [0, 0, -ex, -ex, 0, 0], color='#b8433f', lw=1.4, zorder=2, label=f'forecast ({ex:.0f} ppm)')
    sd = np.nanstd(mb); a.set_ylim(-2.2 * ex - 2 * sd, 1.3 * ex + 2 * sd)
    a.set_title(title, fontsize=8.2, loc='left'); a.set_xlabel('Hours from predicted mid-transit', fontsize=8); a.set_ylabel('Flux change (ppm)', fontsize=8)
    a.tick_params(labelsize=7.5); a.legend(fontsize=6.8, frameon=False, loc='lower left')
plt.tight_layout(); plt.savefig(W + '/pfnote2/fig1.png', dpi=160); print('ok')
