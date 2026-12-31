"""Measures the dips of one Kepler star after PREDICTING the star's own variation (python3 analyze.py; needs numpy only).
Reads settings.json (period, moment, length, star, other planets of the star) and light_curve_*.csv (time in BKJD = BJD_TDB - 2454833, brightness change in ppm, quarter).
1. Per quarter the star's autocovariance is measured (how its brightness at one moment depends on the brightness hours and days before and after), without the dips.
2. For every crossing the light within 1.6 dip lengths of the middle is predicted from the light outside that window, up to 4 days on both sides. The light inside plays no part in the prediction.
3. The differences of all crossings are fitted together with a transit, using their full noise matrices.
Writes results.json, dips.csv and folded_light_curve.csv."""
import csv, glob, json, numpy as np
Q = json.load(open('settings.json')); P, T0, D = Q['period_d'], Q['mid_bkjd'], Q['hours']; U = Q['limb_darkening']; OT = Q['other_signals']; DT = 29.4244 / 1440; out = {}
L = np.array([[float(x) for x in r] for f in sorted(glob.glob('light_curve_*.csv')) for r in list(csv.reader(open(f)))[1:]]); t, y, qn = L[:, 0], L[:, 1] * 1e-6, L[:, 2].astype(int)
ok = np.ones(len(t), bool)
for p, e, d in OT: ok &= ~(np.abs((t - e + p / 2) % p - p / 2) < .55 * d / 24 + .5 * DT)
t, y, qn = t[ok], y[ok], qn[ok]; H = 1.6 * D / 24; J = []

def noise(g, n_lag):
    f = np.isfinite(g); v = np.where(f, g, 0.); n = len(g); F, N = np.fft.rfft(v, 2 * n), np.fft.rfft(f.astype(float), 2 * n)
    c = np.fft.irfft(F * F.conj())[:n_lag] / np.maximum(np.fft.irfft(N * N.conj())[:n_lag], 1) * (1 - np.arange(n_lag) / n); white = np.nanmedian(np.diff(g) ** 2) / .455 / 2
    taper = np.ones(n_lag); e = max(8, n_lag // 5); taper[-e:] = .5 * (1 + np.cos(np.pi * np.arange(1, e + 1) / (e + 1))); c = c * taper; full = np.r_[c, c[-2:0:-1]]     # no negative power at any frequency
    return np.fft.irfft(np.maximum(np.fft.rfft(full).real, .05 * white), len(full))[:n_lag], white

for q in np.unique(qn):
    u = qn == q
    if u.sum() < 600: continue
    a = t[u].min(); i = np.round((t[u] - a) / DT).astype(int); g = np.full(i.max() + 1, np.nan); g[i] = y[u]; n = len(g); x = np.arange(n) / n - .5; f = np.isfinite(g); g -= np.polyval(np.polyfit(x[f], g[f], 5), x)
    s = 1.4826 * np.nanmedian(np.abs(np.diff(g[f]))) / 2 ** .5; k = np.arange(n)
    for _ in range(2): f = np.isfinite(g); v = np.interp(k, k[f], g[f]); m = np.median(np.stack([np.roll(v, r) for r in (-2, -1, 1, 2)]), 0); g[f & (np.abs(g - m) > 7 * s)] = np.nan      # single wild points
    T = a + k * DT; h = g.copy(); h[np.abs((T - T0 + P / 2) % P - P / 2) < .7 * D / 24] = np.nan; lag = 2 * int(4 / DT) + int(2 * H / DT) + 4; c, white = noise(h, min(lag, n)); c = np.r_[c, np.zeros(max(0, lag - len(c)))]
    for m in range(int(np.ceil((T[0] - H - T0) / P)), int(np.floor((T[-1] + H - T0) / P)) + 1):
        tc = T0 + m * P; i = np.flatnonzero((np.abs(T - tc) < H) & np.isfinite(g)); o = np.flatnonzero((np.abs(T - tc) >= H) & (np.abs(T - tc) < H + 4) & np.isfinite(h))
        if len(i) < 1.4 * H / DT or (np.abs(T[i] - tc) < .5 * D / 24).sum() < .7 * D / 24 / DT or len(o) < 120 or (T[o] < tc).sum() < 30 or (T[o] > tc).sum() < 30: continue
        z = np.r_[i, o]; C = c[np.abs(z[:, None] - z[None])] + np.eye(len(z)) * .02 * white; ni = len(i); K = np.linalg.solve(C[ni:, ni:], np.c_[C[ni:, :ni], g[o], np.ones(len(o))]); w = K[:, -1]; mu = w @ g[o] / w.sum(); e = 1 - C[:ni, ni:] @ w
        J.append((m, q, (T[i] - tc) * 24, g[i] - mu - C[:ni, ni:] @ (K[:, -2] - mu * w), np.linalg.inv(C[:ni, :ni] - C[:ni, ni:] @ K[:, :ni] + np.outer(e, e) / w.sum() + np.eye(ni) * 1e-14)))
m = np.array([j[0] for j in J]); q = np.array([j[1] for j in J]); out['crossings'] = len(J)

def shape(x, T14, b, k=.01):
    """light lost, 1 = planet in front of the centre of the star; x hours from the middle, T14 length in hours, b impact; averaged over the 29.4 min of one Kepler measurement"""
    v = 2 * np.sqrt((1 + k) ** 2 - b * b) / T14; X = (x[:, None] + np.linspace(-.5, .5, 9)[None] * DT * 24) * v; z = np.sqrt(X * X + b * b); mu = np.sqrt(np.clip(1 - np.minimum(z, 1 - 1e-6) ** 2, 0, 1)); return ((1 - U[0] * (1 - mu) - U[1] * (1 - mu) ** 2) * np.clip((1 + k - z) / (2 * k), 0, 1)).mean(1)

def parts(T14, b, sh=0.):
    r = [(-shape(j[2] - sh, T14, b), j) for j in J]; return np.array([s @ j[4] @ j[3] for s, j in r]), np.array([s @ j[4] @ s for s, j in r])

def tot(a, b, u=slice(None)): return a[u].sum() / b[u].sum(), b[u].sum() ** -.5
# period and moment: every crossing gets a shift a + b * (number - mean number)
TT = D * np.array([.6, .7, .8, .9, 1, 1.1, 1.25, 1.4]); BB = np.array([0, .2, .4, .55, .7, .8, .87, .93]); G = {(x, b): parts(x, b) for x in TT for b in BB}; chi = lambda k: G[k][0].sum() ** 2 / G[k][1].sum(); best = max(G, key=chi); d0 = tot(*G[best])[0]
SH = np.arange(-1.5, 1.51, .1); S = [parts(*best, s) for s in SH]; LL = np.array([d0 * a - .5 * d0 ** 2 * b for a, b in S]).T; n0 = np.average(m); aa = np.arange(-.6, .601, .02); bb = np.linspace(-1.2, 1.2, 81) / np.ptp(m)
lnL = np.array([[sum(np.interp(a + b * (n - n0), SH, l) for n, l in zip(m, LL)) for b in bb] for a in aa]); p = np.exp(lnL - lnL.max()); p /= p.sum(); pa, pb = p.sum(1), p.sum(0); a, b = pa @ aa, pb @ bb; ea, eb = (pa @ (aa - a) ** 2) ** .5, (pb @ (bb - b) ** 2) ** .5; nm = int(round(n0))
out['period_d'] = [P + b / 24, eb / 24]; out['mid_bjd_tdb'] = [2454833 + T0 + nm * P + (a + b * (nm - n0)) / 24, ea / 24]
# planet in front of a star of known density on a round orbit: length follows from the impact
rho, erho, R, eR = Q['star_density_sun'], Q['star_density_error'], Q['star_radius_sun'], Q['star_radius_error']; W = []; rng = np.random.default_rng(1); g = np.linspace(0, .97, 98); lnl = np.array([[.5 * chi((x, b)) for b in BB] for x in TT]); dep = np.array([[tot(*G[(x, b)])[0] for b in BB] for x in TT]); err = np.array([[tot(*G[(x, b)])[1] for b in BB] for x in TT])
def bil(M, x, b): j = np.clip(np.searchsorted(BB, b) - 1, 0, len(BB) - 2); f = (b - BB[j]) / (BB[j + 1] - BB[j]); return (1 - f) * np.interp(x, TT, M[:, j]) + f * np.interp(x, TT, M[:, j + 1])
for _ in range(400):
    r = rng.normal(rho, erho)
    if r < .05: continue
    aR = 4.2083 * P ** (2 / 3) * r ** (1 / 3)
    for b in g[::3]:
        x = 24 * P / np.pi * np.arcsin(min(1, np.sqrt(1.01 ** 2 - b * b) / aR / np.sqrt(1 - (b / aR) ** 2)))
        if TT[0] <= x <= TT[-1]: d = max(bil(dep, x, b) + rng.normal() * bil(err, x, b), 1e-7); W.append((bil(lnl, x, b), x, b, np.sqrt(d * (1 - U[0] / 3 - U[1] / 6)) , d, rng.normal(R, eR)))
W = np.array(W); w = np.exp(W[:, 0] - W[:, 0].max()); w /= w.sum()
def pc(v): o = np.argsort(v); c = np.cumsum(w[o]); return [float(np.interp(z, c, v[o])) for z in (.5, .16, .84)]
out['length_h'], out['impact'], out['radius_ratio'], out['light_lost_ppm'], out['radius_earth'] = pc(W[:, 1]), pc(W[:, 2]), pc(W[:, 3]), pc(1e6 * W[:, 4]), pc(W[:, 3] * W[:, 5] * 109.076)
best = (TT[np.abs(TT - out['length_h'][0]).argmin()], BB[np.abs(BB - out['impact'][0]).argmin()]); d0 = tot(*G[best])[0]     # the shape that fits the star is used for all parts below
A, B = G[best]; out['shape_used'] = dict(length_h=best[0], impact=best[1], light_lost_ppm=1e6 * d0, error_ppm=1e6 * tot(A, B)[1], strength_sigma=chi(best) ** .5); one = A / B; e1 = B ** -.5; out['share_of_crossings_with_a_dip'] = float(np.mean(one > 0)); out['scatter_of_crossings_in_errors'] = float(np.std((one - d0) / e1))
sets = {'even': m % 2 == 0, 'odd': m % 2 == 1, **{f'quarters {i}-{i+3 if i < 13 else 17}': (q >= i) & (q <= (i + 3 if i < 13 else 17)) for i in (1, 5, 9, 13)}, **{f'detector position {i + 1}': q % 4 == i for i in range(4)}}; out['parts_ppm'] = {k: [1e6 * v for v in tot(A, B, u)] for k, u in sets.items() if u.any()}
o = np.argsort(-one / e1); cut = o[max(1, len(o) // 20):]; out['strength_without_the_strongest_5_percent'] = tot(A, B, cut)[0] / tot(A, B, cut)[1]
csv.writer(open('dips.csv', 'w', newline='')).writerows([['crossing', 'mid_bjd_tdb', 'quarter', 'light_lost_ppm', 'error_ppm']] + [[int(n), f'{2454833 + T0 + n * P:.4f}', int(k), f'{1e6 * v:.0f}', f'{1e6 * e:.0f}'] for n, k, v, e in zip(m, q, one, e1)])
x, r, v = np.concatenate([j[2] for j in J]), np.concatenate([j[3] for j in J]), np.concatenate([np.diag(np.linalg.inv(j[4])) for j in J]); ed = np.arange(-H * 24, H * 24 + .25, .49); F = []
for a, b in zip(ed[:-1], ed[1:]):
    u = (x >= a) & (x < b)
    if u.sum() > 2: F.append([f'{(a + b) / 2:.2f}', f'{1e6 * (r[u] / v[u]).sum() / (1 / v[u]).sum():.1f}', f'{1e6 * (1 / v[u]).sum() ** -.5:.1f}'])
csv.writer(open('folded_light_curve.csv', 'w', newline='')).writerows([['hours_from_mid', 'brightness_change_ppm', 'error_ppm']] + F); rd = lambda v: v if isinstance(v, (int, str)) else {k: rd(z) for k, z in v.items()} if isinstance(v, dict) else [rd(z) for z in v] if isinstance(v, list) else round(float(v), 7)
json.dump(rd(out), open('results.json', 'w'), indent=1); print(json.dumps(rd(out), indent=1))
