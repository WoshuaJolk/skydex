"""Does the colour of an asteroid repeat with its spin?  Needs only numpy and the csv files beside it.
  python measure.py            the main numbers of the page, about 10 minutes   -> results.json, asteroid_results.csv
  python measure.py quick      fewer wrong spins, about 1 minute           -> prints only
Colour wave: colour = constant + north-south term + phase-angle slope + cos(lat) (Dx cos(lon) + Dy sin(lon)), one fit per asteroid.
lon, lat: body-fixed place of the point halfway between the directions to the Sun and to the observer, in the frame of the DAMIT model.
Wrong spins: the same visits and pole, rotation rate off by up to 0.4 turns a day (Gaia) or 1.5 (ZTF), never closer than 3 / (time span) to the true rate, its half, its double or its reverse."""
import csv, json, sys, os, itertools, numpy as np
D = os.path.dirname(os.path.abspath(__file__)) + '/'; QUICK = 'quick' in sys.argv
def table(f): R = list(csv.DictReader(open(D + f))); return {k: [r[k] for r in R] for k in R[0]}
fl = lambda v: np.array([float(x) if x != '' else np.nan for x in v])
A = table('asteroids.csv'); NUM = [int(x) for x in A['number']]; NAME = dict(zip(NUM, A['name'])); P = dict(zip(NUM, fl(A['period_h']))); G = dict(zip(NUM, fl(A['G'])))
V = [table(f'gaia_visits_{i}.csv') for i in range(1, 7)]; V = {k: fl(sum((v[k] for v in V), [])) for k in V[0]}
ROW = {}; n_ = V['number'].astype(int)
for n in NUM: ROW[n] = np.where(n_ == n)[0]

def wrong(f0, span, rng, M, wide):
    lo = 3 / span; d = rng.uniform(lo, wide, 4 * M) * rng.choice([-1, 1], 4 * M); f = f0 + d
    return d[(abs(f) > lo) & (abs(f - 2 * f0) > lo) & (abs(f - f0 / 2) > lo) & (abs(f + f0) > lo)][:M]
def fstat(y, e, lon, lat, extra, t, df, turns=1):
    """F of the wave (2 numbers) for rotation rates off by df turns a day; also Dx, Dy and their mean error"""
    w = 1 / e; la = np.radians(lat); B = np.stack([np.ones(len(y)), np.sin(la)] + extra, 1) * w[:, None]; Q = np.linalg.qr(B)[0]; r = y * w; r = r - Q @ (Q.T @ r); r0 = r @ r; nd = len(y) - B.shape[1] - 2
    a = turns * (np.radians(lon) - 2 * np.pi * np.outer(df, t)); c = np.cos(la) * w; X = np.cos(a) * c; Y = np.sin(a) * c; X = X - (X @ Q) @ Q.T; Y = Y - (Y @ Q) @ Q.T
    xx = (X * X).sum(1); yy = (Y * Y).sum(1); xy = (X * Y).sum(1); p = X @ r; q = Y @ r; det = xx * yy - xy ** 2; det = np.where(det > 1e-9 * xx * yy, det, np.inf); dx = (yy * p - xy * q) / det; dy = (xx * q - xy * p) / det; dr = dx * p + dy * q
    return dr / np.maximum(r0 - dr, 1e-9) * nd / 2, dx, dy, np.sqrt((r0 - dr) / nd * (xx + yy) / 2 / det)
def choose(n, ver):
    k = ROW[n]; y, e = V['colour_' + ver], V['err_' + ver]; k = k[np.isfinite(y[k])]
    for _ in range(3):
        if len(k) < 10: return None
        m = np.median(y[k]); s = 1.4826 * np.median(abs(y[k] - m)); k = k[abs(y[k] - m) < np.maximum(4 * s, 4 * e[k])]
    return k if len(k) >= 10 and np.ptp(V['t'][k]) > 60 else None
def gaia(n, ver, M, rng, rate=None, turns=1, bright=False, k=None):
    k = choose(n, ver) if k is None else k; t = V['t'][k] - V['t'][k][0]; f0 = 24 / P[n]; lon = V['lon'][k]; span = np.ptp(t)
    if rate is not None:                                       # the rotation rate of another asteroid, own pole
        rate = rate if abs(rate - f0) > 3 / span else f0 + 4 / span; lon = lon - 360 * (rate - f0) * t; f0 = rate
    ex = [(V['phase'][k] - V['phase'][k].mean()) / 5] + ([V['dG'][k] / 100] if bright else []); y, e = V['colour_' + ver][k], V['err_' + ver][k]
    F, dx, dy, er = fstat(y, e, lon, V['lat'][k], ex, t, np.r_[0., wrong(f0, span, rng, M, .4)], turns)
    return dict(n=len(k), p=float((1 + (F[1:] >= F[0]).sum()) / len(F)), dx=float(dx[0]), dy=float(dy[0]), err=float(er[0]))
lonof = lambda d: float(np.degrees(np.arctan2(d['dy'], d['dx'])) % 360); size = lambda d: float(np.hypot(d['dx'], d['dy']))

# ---------- ZTF
Z = {}
for s in ('chosen', 'quiet'):
    z = table(f'ztf_{s}.csv'); Z[s] = {k: (np.array(z[k]) if k == 'band' else fl(z[k])) for k in z}
def model(d, kind):
    lo, la = np.radians(d['lon']), np.radians(d['lat']); x, y, z = np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la); g = (d['band'] == 'g') * 1.; s = g - .5; al = d['phase']
    o = np.argsort(d['t']); ap = np.zeros(len(lo), int); ap[o] = np.r_[0, np.cumsum(np.diff(d['t'][o]) > 90)]; U = np.unique(ap)      # apparitions
    if kind[0] == 'D':                                         # polynomial in the body-fixed direction; D6: degree 6 and a level per apparition; D4n: degree 4, no levels
        n = int(kind[1]); mon = [m for m in itertools.product(range(n + 1), repeat=3) if 1 <= sum(m) <= n and m[2] <= 2]
        A = [g, 1 - g, g * al, (1 - g) * al, np.exp(-al / 2.5), g * np.exp(-al / 2.5)] + [x ** a * y ** b * z ** c for a, b, c in mon] + [s * z]; r = [1e-9] * 6 + [1.] * len(mon) + [1e-9]
        if not kind.endswith('n'): A += [(ap == k) * 1. for k in U[1:]]; r += [100.] * (len(U) - 1)
    else:                                                      # F5: Fourier series with 5 harmonics, new in every apparition
        A = [s * (al - 15)]; r = [1e4]
        for k in U:
            m = (ap == k) * 1.; A += [m, m * (al - np.median(al[ap == k])), m * s]; r += [1e-9, 400., 11.]
            for h in range(1, int(kind[1]) + 1): A += [m * np.cos(h * lo), m * np.sin(h * lo)]; r += [11., 11.]
    return np.array(A).T, np.array(r), s, x, y
def ztf(n, s_, kind, M, seed=5):
    d = {k: v[Z[s_]['number'] == n] for k, v in Z[s_].items()}; B, rd, s, x, y = model(d, kind); w = 1 / np.hypot(d['err'], .015); f = d['mag']; keep = np.ones(len(f), bool); A = np.c_[B, s * x, s * y]; rr = np.r_[rd, 1e-9, 1e-9]
    for _ in range(7):
        a = A[keep] * w[keep, None]; q = np.linalg.solve(a.T @ a + np.diag(rr), a.T @ (f[keep] * w[keep])); r = f - A @ q; keep = abs(r) < max(3.5 * 1.4826 * np.median(abs(r[keep])), .05)
    W = w[keep]; Q = np.linalg.qr(np.r_[B[keep] * W[:, None], np.diag(np.sqrt(rd))])[0][:keep.sum()]; pr = lambda m: m - Q @ (Q.T @ m); fw = f[keep] * W; full = fw @ pr(fw); nd = keep.sum() - A.shape[1]; t = d['t'][keep] - np.median(d['t']); xx, yy, ss = x[keep], y[keep], s[keep]
    def wave(df):
        c, sn = np.cos(2 * np.pi * df * t), np.sin(2 * np.pi * df * t); a = np.stack([ss * (c * xx + sn * yy), ss * (-sn * xx + c * yy)], 1) * W[:, None]; p = pr(a); N = a.T @ p; v = p.T @ fw; de = np.linalg.solve(N, v); return de, np.linalg.inv(N) * (full - de @ v) / nd
    q[-3:] = 0; lc = f - A @ q; de, C = wave(0.)               # lc: magnitude minus common light curve, for the figure
    return dict(n=int(keep.sum()), dx=1e3 * de[0], dy=1e3 * de[1], C=1e6 * C, err=1e3 * float(np.sqrt(np.trace(C) / 2)), wrong=[(1e3 * a, 1e6 * c) for a, c in map(wave, wrong(24 / P[n], np.ptp(t), np.random.default_rng(seed), M, 1.5))], lon=d['lon'][keep], colour=1e3 * lc[keep], band=d['band'][keep], w=W)
def along(de, C, u): return de @ u, np.sqrt(u @ C @ u)

if __name__ == '__main__':
    M = 300 if QUICK else 2000; out = {}; R = {}; bright_ones = [n for n in NUM if G[n] < 16.5]
    # 1. how many asteroids beat the wrong spins, two corrections, four tests
    for ver in ('main', 'simple'):
        use = [n for n in bright_ones if choose(n, ver) is not None]; o = np.argsort([P[n] for n in use]); other = {use[i]: 24 / P[use[o[(j + 13) % len(o)]]] for j, i in enumerate(o)}   # 13 places away in the list ordered by period
        for test, kw in (('true spin', {}), ("another asteroid's spin", 'other'), ('half the period', dict(turns=2)), ('true spin, brightness term added', dict(bright=True))):
            rng = np.random.default_rng(2026); r = {n: gaia(n, ver, M, rng, **(dict(rate=other[n]) if kw == 'other' else kw)) for n in use}; R[ver, test] = r; p = np.array([q['p'] for q in r.values()])
            c = dict(asteroids=len(use), above_99=int((p <= .01).sum()), expected_99=round(.01 * len(use), 1), above_999=int((p <= .001).sum()), expected_999=round(.001 * len(use), 1)); out[f'Gaia, {ver} correction, {test}'] = c; print(ver, '|', test, c, flush=True)
        # typical size: spread per axis of the true waves, noise factor set by the control with another asteroid's spin
        a, b = [np.array([(q['dx'], q['dy'], q['err']) for q in R[ver, t].values()]) for t in ('true spin', "another asteroid's spin")]; L = lambda q, t, k: (-np.log((q[:, 2] * k) ** 2 + t * t) - 4 * np.log1p((q[:, 0] ** 2 + q[:, 1] ** 2) / ((q[:, 2] * k) ** 2 + t * t) / 6)).sum()
        kg = np.arange(.7, 1.8, .01); tg = np.arange(0, 12.05, .1); k = kg[np.argmax([L(b, 0, x) for x in kg])]; l = np.array([L(a, t, k) for t in tg]); lb = np.array([L(b, t, k) for t in tg]); ok = tg[l > l.max() - 2]
        out[f'typical size per axis, mmag, {ver}'] = dict(best=round(float(tg[l.argmax()]), 1), two_sigma=[round(float(ok.min()), 1), round(float(ok.max()), 1)], control=round(float(tg[lb.argmax()]), 1)); print(out[f'typical size per axis, mmag, {ver}'], flush=True)
    # 2. ZTF: the 25 asteroids chosen from Gaia alone, and 25 quiet ones, along the side that Gaia calls red
    K = 60 if QUICK else 300; rng = np.random.default_rng(7)
    for s in ('chosen', 'quiet'):
        ids = [int(x) for x in dict.fromkeys(Z[s]['number'])]; g = {n: gaia(n, 'main', 50, rng) for n in ids}
        for kind in ('D6', 'D4n', 'F5'):
            r = {n: ztf(n, s, kind, K) for n in ids}
            def stack(sel):
                u = {n: np.array([g[n]['dx'], g[n]['dy']]) / size(g[n]) for n in sel}; a, e = np.array([along(np.array([r[n]['dx'], r[n]['dy']]), r[n]['C'], u[n]) for n in sel]).T; W = 1 / e ** 2; z = (W * a).sum() / np.sqrt(W.sum())
                q = np.array([[along(d, C, u[n]) for d, C in r[n]['wrong']] for n in sel]); w2 = 1 / q[:, :, 1] ** 2; zz = (w2 * q[:, :, 0]).sum(0) / np.sqrt(w2.sum(0)); return dict(asteroids=len(sel), mean_mmag=round((W * a).sum() / W.sum(), 1), error=round(1 / np.sqrt(W.sum()), 1), sigma=round(z, 1), wrong_spins=K, wrong_spin_sigma_spread=round(zz.std(), 2), wrong_spin_max=round(zz.max(), 1), on_gaia_side=int((a > 0).sum()))
            out[f'ZTF, {s}, {kind}'] = stack(ids); print(s, kind, out[f'ZTF, {s}, {kind}'], flush=True)
            if s == 'chosen': out[f'ZTF, chosen without Sara and Susanna, {kind}'] = stack([n for n in ids if n not in (533, 542)]); print('   without Sara and Susanna', out[f'ZTF, chosen without Sara and Susanna, {kind}'], flush=True)
    # 3. single asteroids
    K = 500 if QUICK else 20000
    for n in (533, 542, 519, 673, 311, 1175):
        o = {}
        for ver in ('main', 'simple'):
            q = gaia(n, ver, K, np.random.default_rng(n)); k = choose(n, ver); o['Gaia ' + ver] = dict(visits=q['n'], red_side=round(lonof(q)), side_error=round(float(np.degrees(q['err'] / size(q)))), size=round(size(q), 1), error=round(q['err'], 1), wrong_spins_as_good=q['p'])
            for lab, m in (('telescope 1', V['telescope'][k] == 1), ('telescope 2', V['telescope'][k] == 2), ('first half', V['t'][k] < np.median(V['t'][k])), ('second half', V['t'][k] >= np.median(V['t'][k]))):
                if m.sum() >= 9: h = gaia(n, ver, 9, np.random.default_rng(1), k=k[m]); o['Gaia ' + ver][lab] = [round(lonof(h)), round(size(h), 1), round(h['err'], 1)]
        g = gaia(n, 'main', 9, np.random.default_rng(1)); u = np.array([g['dx'], g['dy']]) / size(g)
        for kind in ('D6', 'D4n', 'F5'):
            q = ztf(n, 'chosen', kind, K // 4); d = np.array([q['dx'], q['dy']]); x = lambda a, C: float(a @ np.linalg.solve(C, a)); a, e = along(d, q['C'], u); zz = np.array([(along(b, C, u), x(b, C)) for b, C in q['wrong']], dtype=object); zw = np.array([b[0][0] / b[0][1] for b in zz]); xw = np.array([b[1] for b in zz], float)
            o['ZTF ' + kind] = dict(points=q['n'], red_side=round(lonof(q)), side_error=round(float(np.degrees(q['err'] / size(q)))), size=round(size(q), 1), error=round(q['err'], 1), sigma_along_gaia_side=round(float(a / e), 1), wrong_spins_as_good_along_gaia_side=float((1 + (zw >= a / e).sum()) / (1 + len(zw))), wrong_spins_as_good_any_side=float((1 + (xw >= x(d, q['C'])).sum()) / (1 + len(xw))))
        out[f'({n}) {NAME[n]}'] = o; print(n, NAME[n]); [print('   ', a, b, flush=True) for a, b in o.items()]
    if not QUICK:
        json.dump(out, open(D + 'results.json', 'w'), indent=1)
        with open(D + 'asteroid_results.csv', 'w', newline='') as f:
            w = csv.writer(f, lineterminator='\n'); w.writerow(['number', 'name', 'G'] + [a + '_' + v for v in ('main', 'simple') for a in ('visits', 'share_wrong_spins_as_good', 'size_mmag', 'error_mmag', 'red_side_deg')])
            for n in bright_ones: w.writerow([n, NAME[n], G[n]] + sum(([q['n'], f"{q['p']:.4f}", f'{size(q):.1f}', f"{q['err']:.1f}", f'{lonof(q):.0f}'] if q else [''] * 5 for q in (R[v, 'true spin'].get(n) for v in ('main', 'simple'))), []))
