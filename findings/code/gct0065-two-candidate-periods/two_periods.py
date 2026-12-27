"""Period search for GCT0065. Reads measurements.csv and prints every period, chi-squared and amplitude quoted in the text.
reduced_mag is corrected for distance. Each telescope and filter has a free offset. Run with 'simulate' for the test on artificial curves."""
import csv, os, sys, numpy as np
from multiprocessing import Pool
H = os.path.dirname(os.path.abspath(__file__))
R = list(csv.DictReader(open(os.path.join(H, 'measurements.csv'))))
t = np.array([float(r['mjd_light_time_corrected']) for r in R]) - 57500
s = np.hypot([float(r['mag_err_used']) for r in R], 0.05)          # 0.05 mag floor
raw, ph = np.array([float(r['reduced_mag']) for r in R]), np.array([float(r['phase_deg']) for r in R])
b = np.array([r['telescope'] + r['filter'] for r in R])
F = np.arange(0.5, 9.6, 8e-6)                                       # cycles per day: 2.5 to 48 hours

def block(a):
    i, K, Y, arm = a
    f, T, w = F[i:i + 2500], t[K], 1 / s[K]**2
    B = np.array([(b[K] == k) * 1. for k in sorted(set(b[K]))]).T
    C, A = [], []
    for j in range(0, len(f), 500):
        x = 2 * np.pi * f[j:j + 500, None] * T
        M = np.concatenate([np.broadcast_to(B, x.shape[:1] + B.shape)] + [g(k * x)[..., None] for k in range(1, arm + 1) for g in (np.cos, np.sin)], -1)
        v = np.einsum('fti,ts->fis', M, w[:, None] * Y, optimize=True)
        q = np.linalg.solve(np.einsum('fti,ftj,t->fij', M, M, w, optimize=True), v)
        C.append((w[:, None] * Y * Y).sum(0) - (q * v).sum(1)); A.append(2 * np.hypot(q[:, B.shape[1]], q[:, B.shape[1] + 1]))
    C, A = np.concatenate(C), np.concatenate(A); k = C.argmin(0); n = np.arange(Y.shape[1])
    return f[k], C[k, n], A[k, n]

def best(pool, K, Y, arm=1, n=6):
    r = pool.map(block, [(i, K, Y, arm) for i in range(0, len(F), 2500)], chunksize=2)
    f, c, a = (np.array([x[k] for x in r]) for k in range(3)); o = []; m = np.arange(Y.shape[1])
    for _ in range(n):
        k = c.argmin(0); o.append((f[k, m], c[k, m], a[k, m])); c = np.where(abs(f - f[k, m]) < 0.02, 1e9, c)
    return np.array(o)

def show(name, o):
    print(name + ': ' + ' | '.join(f'{24 / x[0][0]:.4f} h ({x[0][0]:.6f} cycles/day) chi2 {x[1][0]:.1f} amp {x[2][0]:.2f}' for x in o), flush=True)

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'main'
    all_, dec = np.ones(len(t), bool), np.char.startswith(b, 'DECam'); y = raw - 0.15 * ph; w = 1 / s**2
    const = lambda v: sum((w[b == k, None] * (v[b == k] - np.average(v[b == k], axis=0, weights=w[b == k]))**2).sum(0) for k in set(b))
    with Pool(max(1, (os.cpu_count() or 2) // 2)) as p:
        if mode == 'simulate':      # sinusoids of known period: 1 to 9.5 cycles/day, 0.3 to 0.6 mag peak to peak, noise 1.12 times the adopted errors
            g = np.random.default_rng(11); n = 600; f0 = g.uniform(1, 9.5, n); amp = g.uniform(.3, .6, n) / 2
            Y = amp * np.cos(2 * np.pi * f0 * t[:, None] + g.uniform(0, 2 * np.pi, n)) + g.normal(size=(len(t), n)) * s[:, None] * 1.12
            o = best(p, all_, Y); hit = abs(o[:, 0] - f0) < .003; d = o[:, 1] - o[0, 1]; like = (d[1] < 4) & (d[2] > 7)
            print(f'{n} curves: true period (within 0.003 cycles/day) among the best two in {hit[:2].any(0).sum()}; '
                  f'like the real case (second within 4, third beyond 7): {like.sum()}, best two {hit[:2, like].any(0).sum()}, best one {hit[0, like].sum()}')
        elif mode == 'null':        # no period: residuals from a constant, sign flipped at random night by night
            r = y.copy()
            for k in set(b): r[b == k] -= np.average(y[b == k], weights=w[b == k])
            g = np.random.default_rng(5); n = 999; night = np.unique(np.floor(t - .5), return_inverse=True)[1]
            Y = r[:, None] * g.choice([-1, 1], (night.max() + 1, n))[night]; o = best(p, all_, Y, n=1); gain = const(Y) - o[0, 1]
            real = const(y[:, None])[0] - best(p, all_, y[:, None], n=1)[0, 1, 0]
            print(f'improvement over a constant: real {real:.1f}; {n} curves without a period: {(gain >= real).sum()} as large, 95% below {np.percentile(gain, 95):.1f}')
        elif mode == 'years':
            year = np.floor(2000 + (t + 57500 - 51544) / 365.25).astype(int)
            for k in sorted(set(year)): show(f'without {k} (n={(year != k).sum()})', best(p, year != k, y[year != k][:, None], n=3))
        else:
            print(f'constant: chi2 {const(y[:, None])[0]:.1f} for {len(t) - len(set(b))} degrees of freedom')
            for name, K, slope, arm in (('all', all_, .15, 1), ('DECam only', dec, .15, 1), ('all, slope 0.05', all_, .05, 1), ('all, slope 0.25', all_, .25, 1), ('all, two harmonics', all_, .15, 2)):
                show(f'{name} (n={K.sum()})', best(p, K, (raw - slope * ph)[K][:, None], arm))
            raw = np.array([float(r['reduced_mag_large_aperture']) for r in R]); s = np.hypot([float(r['mag_err_large_aperture']) for r in R], 0.05)
            with Pool(max(1, (os.cpu_count() or 2) // 2)) as q: show('all, larger aperture', best(q, all_, (raw - .15 * ph)[:, None]))
