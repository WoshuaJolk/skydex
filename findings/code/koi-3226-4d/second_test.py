"""Second, separately written test (python3 second_test.py; numpy only; reads settings.json and light_curve_*.csv).
Nothing is removed from the star. Per quarter the best linear filter for a dip of this length is calculated from the star's own autocovariance (matched filter in coloured noise); it says for every moment how much light is missing, given the light before and after.
Then the light missing at all crossings is added up and compared with the same sum at all other moments of the orbit and for 1,500 random orbits."""
import csv, glob, json, numpy as np
DT = 29.4244 / 1440; SIDE = 4.0

def grid(L, Q):
    """for every quarter: start time, missing light at every moment, its measured scatter"""
    P, T0, D = Q['period_d'], Q['mid_bkjd'], Q['hours'] / 24; W = max(3, int(round(D / DT))); out = []; t, y, q = L[:, 0], L[:, 1] * 1e-6, L[:, 2].astype(int); ok = np.ones(len(t), bool)
    for p, e, d in Q['other_signals']: ok &= ~(np.abs((t - e + p / 2) % p - p / 2) < .55 * d / 24 + .5 * DT)
    t, y, q = t[ok], y[ok], q[ok]
    for k in np.unique(q):
        u = q == k
        if u.sum() < 600: continue
        a = t[u].min(); i = np.round((t[u] - a) / DT).astype(int); g = np.full(i.max() + 1, np.nan); g[i] = y[u]; x = np.arange(len(g)); f = np.isfinite(g); g -= np.polyval(np.polyfit(x[f] / len(g) - .5, g[f], 5), x / len(g) - .5); s = 1.4826 * np.nanmedian(np.abs(np.diff(g[f]))) / 2 ** .5
        for _ in range(2): f = np.isfinite(g); v = np.interp(x, x[f], g[f]); m = np.median(np.stack([np.roll(v, r) for r in (-2, -1, 1, 2)]), 0); g[f & (np.abs(g - m) > 7 * s)] = np.nan
        M = int(SIDE / DT); N = W + 2 * M; f = np.isfinite(g); v = np.where(f, g, 0.); n = len(g)
        if n < N + 50: continue
        F, G = np.fft.rfft(v, 2 * n), np.fft.rfft(f.astype(float), 2 * n); c = np.fft.irfft(F * F.conj())[:N] / np.maximum(np.fft.irfft(G * G.conj())[:N], 1) * (1 - np.arange(N) / n); white = np.nanmedian(np.diff(g) ** 2) / .455 / 2; C = c[np.abs(np.subtract.outer(np.arange(N), np.arange(N)))] + np.eye(N) * .05 * white; e = np.linalg.eigvalsh(C)[0]
        if e < .02 * white: C += np.eye(N) * (.02 * white - e)
        b = np.zeros(N); b[M:M + W] = 1; B = np.stack([np.ones(N), np.linspace(-1, 1, N)]); I = np.linalg.inv(C); R = I - I @ B.T @ np.linalg.solve(B @ I @ B.T, B @ I); h = b @ R; h = -h / (h @ b); d = np.convolve(np.interp(x, x[f], g[f]), h[::-1], 'valid'); s = np.r_[0, np.cumsum(f)]; j = np.arange(len(d)); inn = (s[j + M + W] - s[j + M]) / W; near = (s[j + M + W + 24] - s[j + M - 24] - inn * W) / 48
        d = np.where((inn >= .8) & (near >= .8) & ((s[j + N] - s[j]) / N >= .75), d, np.nan)
        if np.isfinite(d).sum() > 200: out.append((a + (M + (W - 1) / 2) * DT, d, 1.4826 * np.nanmedian(np.abs(d - np.nanmedian(d))), int(k)))
    return out

def single(Z, P, T0, span=None):
    o = []
    for a, d, s, k in Z:
        n = np.arange(np.ceil((a - T0) / P), np.floor((a + (len(d) - 1) * DT - T0) / P) + 1); c = T0 + n * P; v = d[np.clip(np.round((c - a) / DT).astype(int), 0, len(d) - 1)]; u = np.isfinite(v) & ((c >= span[0]) & (c < span[1]) if span else True); o += [(x, y, s) for x, y in zip(n[u], v[u])]
    return np.array(o).reshape(-1, 3)

def strength(Z, P, T0, span=None):
    o = single(Z, P, T0, span)
    if len(o) < 3: return 0., 0., 0.
    w = o[:, 2] ** -2.; return (w * o[:, 1]).sum() / w.sum() ** .5, 1e6 * (w * o[:, 1]).sum() / w.sum(), 1e6 * w.sum() ** -.5

if __name__ == '__main__':
    Q = json.load(open('settings.json')); P, T0, D = Q['period_d'], Q['mid_bkjd'], Q['hours'] / 24; L = np.array([[float(x) for x in r] for f in sorted(glob.glob('light_curve_*.csv')) for r in list(csv.reader(open(f)))[1:]]); Z = grid(L, Q); s = strength(Z, P, T0); o = single(Z, P, T0)
    C = np.array([strength(Z, P, T0 + x)[0] for x in np.arange(1.2 * D, P - 1.2 * D, D / 2)]); k = max(1, C.std()); print(f'{len(o)} crossings, {s[1]:.0f} +- {s[2] * k:.0f} ppm (average over the dip), {s[0] / k:.1f} sigma; dips at {100 * np.mean(o[:, 1] > 0):.0f}% of the crossings'); print(f'{len(C)} other moments of the orbit: scatter {C.std():.2f}, highest {C.max() / k:.1f}, lowest {C.min() / k:.1f} sigma')
    G0 = min(a for a, *_ in Z); n = int((max(a + len(d) * DT for a, d, *_ in Z) - G0) / DT) + 2; A, I = np.zeros(n), np.zeros(n)
    for a, d, e, _ in Z: j = np.round((a - G0) / DT + np.arange(len(d))).astype(int); f = np.isfinite(d); A[j[f]] = d[f] / e ** 2; I[j[f]] = 1 / e ** 2
    rng = np.random.default_rng(5); H = []
    for _ in range(1500):
        p = P * np.exp(rng.uniform(-.3, .3))
        if abs(p / P - 1) < .01: continue
        J = np.round((np.arange(0, p, max(DT, D / 3))[:, None] + np.arange(int(n * DT / p) + 1)[None] * p) / DT).astype(int); m = J < n; J = np.minimum(J, n - 1); H.append(np.max((A[J] * m).sum(1) / np.sqrt(np.maximum((I[J] * m).sum(1), 1e-9))))
    print(f'strongest dip anywhere on {len(H)} random orbits: highest {max(H) / k:.1f}, typical {np.median(H) / k:.1f} sigma')
