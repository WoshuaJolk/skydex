"""Recomputes the numbers quoted in the entry from the tables beside this file (numpy only, a few minutes)."""
import csv, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: list(csv.DictReader(open(os.path.join(H, f)))); num = lambda R, k: np.array([float(r[k]) if r[k] else np.nan for r in R])

print('1. Gaia stars with parallax over 5 sigma, absolute G fainter than 4, false redshift inside the pile-ups or in the windows beside them')
S = rd('spike_stars.csv')
for g in ('spike', 'control'):
    k = [int(r['cataclysmic']) for r in S if r['group'] == g]; print(f'   {g}: {len(k)} stars, {sum(k)} listed in VSX as cataclysmic or nova-like ({100*sum(k)/len(k):.0f}%)')
B = rd('spike_histogram.csv')
for r in ('DR3', 'DR4'):
    n = num([b for b in B if b['release'] == r], 'stars_with_parallax_5sigma'); z = num([b for b in B if b['release'] == r], 'z_low'); print(f'   {r}: fullest 0.005-wide bin starts at z {z[n.argmax()]:.3f} with {int(n.max())} stars; median bin {np.median(n):.0f}')

wrap = lambda x: (x + .5) % 1 - .5
def blind_gaia(t, y):                     # box search over every period from 2 to 12 hours, Gaia alone; returns the best period in days
    y = np.clip(y, None, 1.3); y = (y - y.mean()) / y.std(); NB = 40; F = np.arange(2, 12, .04 / np.ptp(t)); best = (0,)
    for a in range(0, len(F), 1500):
        f = F[a:a + 1500]; b = ((np.outer(f, t) % 1) * NB).astype(int) % NB + NB * np.arange(len(f))[:, None]
        s = np.bincount(b.ravel(), np.tile(y, len(f)), NB * len(f)).reshape(-1, NB); n = np.bincount(b.ravel(), minlength=NB * len(f)).reshape(-1, NB)
        for w in (2, 3, 4):
            s3 = sum(np.roll(s, -i, 1) for i in range(w)); n3 = sum(np.roll(n, -i, 1) for i in range(w)); r = np.clip(n3 / len(t), 1e-3, .999); q = np.where((n3 >= 3) & (s3 < 0), s3 ** 2 / (r * (1 - r)), 0).max(1)
            if q.max() > best[0]: best = (q.max(), 1 / f[q.argmax()])
    return best[1]
def gaia_fit(t, y, p0):                   # period and eclipse phase: the box, 0.07 cycle wide, that leaves the smallest absolute deviations
    best = (1e9,)
    for p in p0 * (1 + np.linspace(-2e-5, 2e-5, 201)):
        ph = (t / p) % 1
        for c in np.arange(0, 1, .005):
            i = np.abs(wrap(ph - c)) < .035; n = i.sum()
            if 3 <= n < .4 * len(t):
                z = np.abs(y[i] - np.median(y[i])).sum() + np.abs(y[~i] - np.median(y[~i])).sum()
                if z < best[0]: best = (z, p, c)
    return best[1:]
def dip(t, y, p, nb=40):                  # strongest dip at one period, in noise units
    b = ((t / p) % 1 * nb).astype(int) % nb; s = np.bincount(b, y, nb); n = np.bincount(b, minlength=nb).astype(float); return max((-sum(np.roll(s, -i) for i in range(w)) / np.sqrt(np.maximum(sum(np.roll(n, -i) for i in range(w)), 1))).max() for w in (3, 5))
def offset(ph, y, w=.045):                # where the eclipse falls: slide a flat-bottomed dip over the folded light
    O = np.arange(-.5, .5, .002); C = []
    for o in O: X = np.exp(-.5 * (wrap(ph - o) / w) ** 4); X = X - X.mean(); a = X @ y / (X @ X); C.append((a * (X @ y) if a < 0 else 0, a))
    j = int(np.argmax([c[0] for c in C])); return O[j], np.sqrt(C[j][0] / y.var())
harm = lambda x: np.c_[np.cos(2*np.pi*x), np.sin(2*np.pi*x), np.cos(4*np.pi*x), np.sin(4*np.pi*x)]

print('2. Eclipsing stars')
E = rd('gaia_epochs.csv'); ST = {r['star']: r for r in rd('stars.csv')}
for name in ST:
    R = [e for e in E if e['star'] == name]; t = num(R, 'btjd_tdb'); G = num(R, 'G'); t0 = np.median(t); y = 10 ** (-.4 * (G - np.array([np.quantile(G[np.abs(t - a) < 120], .35) for a in t]))); pb = blind_gaia(t - t0, y); p, c = gaia_fit(t - t0, y, pb); P, T0 = p, t0 + c * p
    print(f'   {name}: Gaia alone, blind search 2 to 12 h: {pb*24:.4f} h; fitted {p*24:.6f} h')
    if name != 'J0712-3044':
        Q = rd(f'tess_{name}.csv'); tt = num(Q, 'btjd_tdb'); f = num(Q, 'flux'); sec = num(Q, 'sector'); N = []; D = []; W = []; bl = []
        for s in sorted(set(sec)):
            k = sec == s; x = (tt[k] - T0) / p; o, sn = offset(wrap(x), f[k]); N.append(np.round(np.median(x))); D.append(o); W.append(1 / max(.004, .045 / sn) ** 2); u = f[k] - f[k].mean(); F = np.arange(2.4, 16, 1 / 27 / 6); bl.append(24 / F[np.argmax([dip(tt[k] - tt[k][0], u, 1 / q) for q in F])])
        N, D, W = map(np.array, (N, D, W)); print('      TESS sectors ' + ' '.join(str(int(s)) for s in sorted(set(sec))) + ': blind search of each sector alone, 1.5 to 10 h, gives ' + ' '.join(f'{b:.2f}' for b in bl) + ' h'); print('      eclipse against the time Gaia alone predicts, cycles: ' + ' '.join(f'{d:+.3f}' for d in D) + f' after {N[0]:,.0f} to {N[-1]:,.0f} cycles')
        F = 1 / np.median(bl) * 24 * (1 + np.arange(-2e-3, 2e-3, .02 / np.ptp(tt) * np.median(bl) / 24)); u = np.concatenate([(f[sec == s] - f[sec == s].mean()) / f[sec == s].std() for s in sorted(set(sec))]); z = np.array([dip(tt - tt[0], u, 1 / q) for q in F]); pt = 1 / F[z.argmax()]; zo = z[np.abs(F * pt - 1) * np.ptp(tt) / pt > .5].max()   # every TESS sector together, no Gaia
        n2, d2 = [], []; c0 = offset(wrap((tt - tt[-1]) / pt), u)[0]
        for s in sorted(set(sec)): k = sec == s; x = (tt[k] - tt[-1]) / pt - c0; n2.append(np.round(np.median(x))); d2.append(offset(wrap(x), f[k])[0])
        q2 = np.polyfit(n2, d2, 1, w=np.sqrt(W)); PT = pt * (1 + q2[0]); TT = tt[-1] + (c0 + q2[1]) * pt; xg = wrap((t - TT) / PT); m = np.array([G[i] - np.median(G[(np.abs(xg) > .08) & (np.abs(t - t[i]) < 120)]) if ((np.abs(xg) > .08) & (np.abs(t - t[i]) < 120)).sum() > 2 else 0 for i in range(len(t))]); dg = m > .6 * m.max()
        print(f'      TESS alone, all sectors: {PT*24:.6f} h (dip strength {z.max():.0f}, next best period {zo:.0f}); run back to Gaia, {dg.sum()} points deeper than 60% of the deepest lie {np.abs(xg[dg]).min():.3f} to {np.abs(xg[dg]).max():.3f} cycles from the eclipse time TESS gives')
        A = np.c_[np.ones(len(N) + 1), np.r_[0, N]]; d = np.r_[0, D]; w = np.r_[1 / .02 ** 2, W]; cov = np.linalg.inv(A.T @ (A * w[:, None])); q = cov @ (A.T @ (w * d)); P = p * (1 + q[1]); M = N[-1]; T0 = T0 + (M + q[0] + q[1] * M) * p
        print(f'      one period for both: {P*24:.6f} +- {24*p*cov[1,1]**.5:.6f} h, mid-eclipse BJD {2457000+T0:.4f} +- {p*np.sqrt(np.array([1, M]) @ cov @ np.array([1, M])):.4f} (TDB); eclipse times of the TESS sectors and Gaia miss it by at most {np.abs(d - A @ q).max():.3f} cycles')
        x = wrap((tt - T0) / P); cy = np.floor((tt - T0) / P + .5) % 2; dep = [np.array([(f[(sec == s) & (np.abs(x) > .1) & (np.abs(x) < .3)].mean() - f[(sec == s) & (np.abs(x) < .03) & (cy == z)].mean(), f[(sec == s) & (np.abs(x) < .03) & (cy == z)].std() / np.sqrt(((sec == s) & (np.abs(x) < .03) & (cy == z)).sum())) for s in sorted(set(sec))]) for z in (0, 1)]; v = [((a[:, 0] / a[:, 1] ** 2).sum() / (1 / a[:, 1] ** 2).sum(), (1 / a[:, 1] ** 2).sum() ** -.5) for a in dep]
        base = f[(np.abs(x) > .12) & (np.abs(x) < .4)].mean(); print(f'      alternate TESS eclipses {v[0][0]:.1f} +- {v[0][1]:.1f} and {v[1][0]:.1f} +- {v[1][1]:.1f} electrons/s deep; light opposite the eclipse {100*(f[np.abs(x) > .42].mean() - base)/(base - f[np.abs(x) < .03].mean()):+.0f}% of the eclipse depth above the rest')
    x = wrap((t - T0) / P); out = np.abs(x) > .08; near = lambda i: out & (np.abs(t - t[i]) < 120); loc = [G[i] - np.median(G[near(i)]) for i in np.flatnonzero(np.abs(x) < .06) if near(i).sum() > 2]; yr = np.floor((t[out] + 342) / 365.25); lev = [np.median(G[out][yr == q]) for q in sorted(set(yr)) if (yr == q).sum() > 3]
    dev = np.array([G[i] - np.median(G[near(i)]) if near(i).sum() > 2 else 0 for i in range(len(t))]); deep = dev > .6 * max(loc)
    k = np.flatnonzero((np.diff(t) < .092) & (np.abs(x[:-1]) > .1) & (np.abs(x[1:]) > .1)); g = G[k + 1] - G[k]; m = harm(x[k + 1]) - harm(x[k]); r = g - m @ np.linalg.lstsq(m, g, rcond=None)[0]; dof = len(k) - 4; fl = np.sqrt((r ** 2).sum() / dof / 2)
    print(f'      Gaia: deepest point {max(loc):.1f} mag below the visits within 120 days; {deep.sum()} points deeper than 60% of that, {(deep & (np.abs(x) < .06)).sum()} of them within 0.06 cycle of mid-eclipse'); print(f'      flicker {fl:.2f} +- {fl/np.sqrt(2*dof):.2f} mag from {len(k)} pairs of visits under 2.2 hours apart ({np.sqrt((g ** 2).mean() / 2):.2f} before smooth changes over the orbit are removed); yearly medians span {max(lev) - min(lev):.2f} mag')
