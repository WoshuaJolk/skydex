"""Recomputes the numbers quoted in the entry from the tables beside this file (numpy only, a few seconds)."""
import csv, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: list(csv.DictReader(open(os.path.join(H, f)))); num = lambda R, k: np.array([float(r[k]) if r[k] else np.nan for r in R]); C0 = 299792.458; mad = lambda x: 1.4826 * np.median(np.abs(x - np.median(x)))


def gauss_fit(w, f, lines, v0, half, keep):
    """One velocity and one width (km/s, full width at half maximum) for all lines; heights and a sloping level by least squares."""
    k = np.abs(w - lines[0][0] * (1 + v0 / C0)) < half; w, f = w[k], f[k]

    def model(v, s):
        g = lambda a: np.exp(-.5 * ((w - a * (1 + v / C0)) / (a * s / C0 / 2.3548)) ** 2); A = np.column_stack([sum(g(a) * q for a, q in L) for L in keep] + [np.ones(len(w)), w - w.mean()]); q = np.linalg.lstsq(A, f, rcond=None)[0]; r = f - A @ q; return (r ** 2).sum(), q, A, r
    V, S = np.arange(v0 - 120, v0 + 121, 10.), np.arange(40, 420, 10.)
    for _ in range(2): b = min((model(v, s)[0], v, s) for v in V for s in S); V, S = b[1] + np.arange(-10, 11, 1.), np.maximum(b[2] + np.arange(-10, 11, 1.), 10)
    _, q, A, r = model(b[1], b[2]); far = np.abs(w - lines[0][0] * (1 + v0 / C0)) > 12; e = mad(r[far]) * np.sqrt(np.diag(np.linalg.inv(A.T @ A))); return b[1], b[2], q, e


print('1. Spectra of three stars')
X = rd('spectra.csv'); LN = {'Fe II 4924': 4923.9, '[O III] 5007': 5006.8, 'Fe II 5018': 5018.4, 'Fe II 5169': 5169.0, 'Fe II 5317': 5316.6, 'Fe II 6456': 6456.4, '[N II] 5755': 5754.6, 'He I 5876': 5875.6, '[Ca II] 7291': 7291.5, 'Ca II 8498': 8498.0, 'Ca II 8542': 8542.1, 'Ca II 8662': 8662.1}
for name, v0 in (('NGC 253', 60), ('NGC 300', 180), ('NGC 5023', 350)):
    R = [r for r in X if r['star'] == name]; w = num(R, 'wavelength_air'); f = num(R, 'flux'); gas = num(R, 'surroundings'); k = np.abs(w - 6567) < 16; i = np.flatnonzero(k)[f[k].argmax()]; c = (np.abs(w - w[i]) > 35) & (np.abs(w - w[i]) < 80); print(f'   {name}: H alpha {f[i]/np.median(f[c]):.1f} times the starlight')
    for lab, y in (('star', f), ('gas beside it', gas)):
        if np.isfinite(y).sum() < 10: continue
        v, s, q, e = gauss_fit(w, y, [(6562.8, 1)], v0, 60, [[(6562.8, 1)], [(6583.5, 1), (6548.1, 1 / 2.95)]]); u = (w / 6562.8 - 1) * C0 - v; h = y - np.median(y[c]); side = (np.abs(u) > 250) & (np.abs(u) < 500); core = np.abs(u) < 500; print(f'      {lab}: velocity {v:+.0f} km/s, width {s:.0f} km/s, [N II] 6583 = {q[1]/q[0]:.3f} +- {e[1]/q[0]:.3f} of H alpha, share of H alpha light 250 to 500 km/s from its centre {h[side].sum()/h[core].sum():.2f}')
        if lab == 'star': vs = v / C0
    o = []
    for l, a in LN.items():
        x = a * (1 + vs); half = 6.
        if x > w[-1] - 40: continue
        d = np.abs(w - x); ln = d < half; ct = (d > half + 4) & (d < 45); r = f - np.polyval(np.polyfit(w[ct] - x, f[ct], 1), w - x); o.append(f'{l}: {r[ln].sum()/mad(r[ct])/np.sqrt(ln.sum()):.0f}')
    print('      other lines, signal over noise: ' + ', '.join(o))
    if name == 'NGC 5023':
        F = {}
        for a in (4861.3, 5006.8):
            d = np.abs(w - a * (1 + vs)); ln = d < 7; ct = (d > 11) & (d < 47); r = f - np.polyval(np.polyfit(w[ct], f[ct], 1), w); st = np.median(np.diff(w[ln])); F[a] = r[ln].sum() * st, mad(r[ct]) * np.sqrt(ln.sum()) * st
        print(f'      [O III] 5007 = {F[5006.8][0]/F[4861.3][0]:.2f} +- {F[5006.8][1]/F[4861.3][0]:.2f} of H beta')

print('2. Star in NGC 300, spectra of August 2013 (sky not subtracted)')
G = rd('ngc300_2013_spectrum.csv')
for line, a in (('H beta', 4861.33), ('[N II] 5755', 5754.6), ('He I 5876', 5875.62)):
    R = [r for r in G if r['line'] == line]; w, f = num(R, 'wavelength_air'), num(R, 'flux'); v, s, q, e = gauss_fit(w, f, [(a, 1)], 170, 25, [[(a, 1)]]); print(f'   {line}: velocity {v:+.0f} km/s, width {s:.0f} km/s, peak {1+q[0]/q[1]:.2f} times the starlight, signal over noise {q[0]/e[0]:.0f}')

print('3. Star in NGC 1313, Hubble Source Catalog magnitudes')
M = rd('hubble_ngc1313.csv'); a, b = num(M, 'F555W_2003_88'), num(M, 'F547M_2016_12'); T = num(M, 'target') == 1; col = num(M, 'F435W_2003_88') - a; d = b - a; g = ~T & (a < 21.5); k = g.copy()
for _ in range(8): q = np.polyfit(col[k], d[k], 1); r = d - np.polyval(q, col); s = 1.4826 * np.median(np.abs(r[k])); k = g & (np.abs(r) < 4 * s)
print(f'   star {a[T][0]:.2f} (2003.88) to {b[T][0]:.2f} (2016.12): {d[T][0]:+.2f} mag; {g.sum()} field stars: median {np.median(d[g]):+.3f}, scatter {mad(d[g]):.3f}; after a colour correction the star changed by {r[T][0]:+.2f}; field stars that changed as much: {(np.abs(r[g])>=abs(r[T][0])).sum()}')
N = rd('hubble_gaia_ngc1313.csv'); T = num(N, 'target') == 1; G, c = num(N, 'G'), num(N, 'BP_RP'); d = num(N, 'F547M_2016_12') - num(N, 'F555W_2004_96'); k = ~T & (num(N, 'F555W_2004_96') < 19.7) & np.isfinite(d); print(f'   December 2004 to February 2016: star {d[T][0]:+.2f}; {k.sum()} stars brighter than 19.7: ' + ', '.join(f'{x:+.2f}' for x in d[k]))
print('4. Star in NGC 1313, Gaia (mean of 2014 to 2017) against Hubble')
for key in ('F555W_2003_88', 'F547M_2016_12'):
    y = G - num(N, key); g = ~T & np.isfinite(y); A = np.column_stack([np.ones(len(c)), c]); k = g.copy()
    for _ in range(8): q = np.linalg.lstsq(A[k], y[k], rcond=None)[0]; r = y - A @ q; s = 1.4826 * np.median(np.abs(r[k])); k = g & (np.abs(r) < 4 * s)
    print(f'   against {key}: star {r[T][0]:+.2f} mag from the value expected for its colour; {g.sum()} other stars scatter by {s:.2f}, {(np.abs(r[g])>=abs(r[T][0])).sum()} of them as far off')
print('5. Star in NGC 5023, Gaia DR4 brightness, median of each year')
N = rd('gaia_ngc5023.csv'); y, G = np.floor(num(N, 'year')), num(N, 'G'); m = [np.median(G[y == k]) for k in np.unique(y)]; print('   ' + ', '.join(f'{k:.0f}: {x:.3f}' for k, x in zip(np.unique(y), m)) + f'; largest difference {max(m)-min(m):.3f} mag')
