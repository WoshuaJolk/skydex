#!/usr/bin/env python3
"""Recomputes the measured numbers of the follow-up from the attached tables (numpy, scipy; one to two minutes).
Part 1 leftover scatter and correlation, part 2 by brightness of the pulse, part 3 size and memory,
part 4 planted second periods, part 5 twice the period and other periods,
part 6 colour of the pulse, part 7 the parent entry's own table."""
import csv, os
for k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ.setdefault(k, '2')         # many threads make these small matrices slower
import numpy as np
from scipy.linalg import solve_triangular
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
P, T0 = 15.17356, 2461354.4045          # period (minutes) and maximum light of the parent entry
rows = lambda f: list(csv.DictReader(open(f)))
num = lambda x: float(x) if x not in ('', 'nan') else np.nan
table = lambda f: np.genfromtxt(os.path.join(HERE, f), delimiter=',', skip_header=1)


def waves(t, n=4):
    return np.column_stack([np.ones(len(t))] + [g(2 * np.pi * k * t / P) for k in range(1, n + 1) for g in (np.cos, np.sin)])


def leftover(t, y, n=4, clip=5.):
    """Fit the pulse (n sine terms), drop outliers beyond `clip` robust sigma; scatter in % of the mean, correlation of exposures k apart."""
    X, ok = waves(t, n), np.isfinite(y)
    if ok.sum() < .8 * len(t):
        return None
    u = ok.copy()
    for _ in range(5):
        c = np.linalg.lstsq(X[u], y[u], rcond=None)[0]
        r = y - X @ c
        u = ok & (np.abs(r) < clip * 1.4826 * np.median(np.abs(r[u] - np.median(r[u]))))
    r = np.where(u, r, np.nan)

    def lag(k):
        a, b = r[:-k], r[k:]
        g = np.isfinite(a) & np.isfinite(b) & (t[k:] - t[:-k] < 2.3 * k + .3)
        return (a[g] * b[g]).mean() / np.nanmean(r ** 2)
    return dict(mean=c[0], scatter=100 * np.sqrt(np.nansum(r ** 2) / (u.sum() - X.shape[1])) / c[0], lag=[lag(k) for k in range(1, 7)],
                pulse=100 * np.hypot(c[1], c[2]) / c[0], r=100 * r / c[0], model=X @ c / c[0], used=u)


def against(name, S, scat, lag):
    scat, lag = np.array(scat), np.array(lag)
    print(f"    {name:34s} n {len(scat):3d}  scatter median {np.median(scat):4.1f}%  largest {scat.max():4.1f}%  lag-1 median {np.median(lag):+.2f} largest {lag.max():+.2f}"
          f"  | scatter as large as the star's: {(scat >= S['scatter']).sum()}, lag-1 as large: {(lag >= S['lag'][0]).sum()}, both: {((scat >= S['scatter']) & (lag >= S['lag'][0])).sum()}"
          f"  | star above the median, in squares: {np.sqrt(S['scatter'] ** 2 - np.median(scat) ** 2):.1f}%")


star = rows(os.path.join(HERE, 'star_f146.csv'))
summ = rows(os.path.join(HERE, 'comparison_summary.csv'))
col = lambda v, c: np.array([num(r[c]) for r in star if r['visit'] == v])
night = {'nov17': '17 November', 'nov29': '29-30 November'}
comp = {'nov17': table('comparison_nov17.csv'), 'nov29': np.hstack([table('comparison_nov29_a.csv'), table('comparison_nov29_b.csv')])}
LC, RES, CMP = {}, {}, {}
print('PART 1. F146 light left after the 15.17-minute pulse and three overtones are removed')
for v in night:
    t = (col(v, 'bjd_tdb') - T0) * 1440
    for ph, c in ((1, 'flux1_DN_s'), (2, 'flux2_nJy'), (3, 'flux3_nJy')):
        y = col(v, c)
        if not np.isfinite(y).any():
            continue
        S = leftover(t, y)
        LC[ph, v], RES[ph, v] = (t, y), S
        print(f"  photometry {ph}, {night[v]}: {len(t)} exposures, pulse {S['pulse']:.1f}%, left over {S['scatter']:.1f}%, correlation 1 to 6 exposures apart", ' '.join('%+.2f' % x for x in S['lag']))
        if ph == 1:
            for name, M in (('comparison stars', comp[v]), ('constant fakes beside neighbour', table(f'fakes_{v}.csv'))):
                Q = [q for q in (leftover(t, m) for m in M.T) if q]
                against(name, S, [q['scatter'] for q in Q], [q['lag'][0] for q in Q])
                if name == 'comparison stars':
                    CMP[v] = Q
        else:
            for kinds in (['comparison'], ['close pair'], ['single']):
                q = [r for r in summ if r['photometry'] == str(ph) and r['visit'] == v and r['kind'] in kinds]
                if q:
                    against(kinds[0], S, [num(r['scatter_percent']) for r in q], [num(r['lag1']) for r in q])
        if ph == 2:
            N = leftover(t, col(v, 'neighbour2_nJy'))
            g = np.isfinite(S['r']) & np.isfinite(N['r'])
            print(f"    neighbour: left over {N['scatter']:.1f}%, lag-1 {N['lag'][0]:+.2f}; correlation of star and neighbour {np.corrcoef(S['r'][g], N['r'][g])[0, 1]:+.2f}")
print('  same test with 3, 6, 8 and 12 sine terms (photometry 1, 29-30 November):', ', '.join('%.1f%% %+.2f' % (q['scatter'], q['lag'][0]) for q in (leftover(*LC[1, 'nov29'], n) for n in (3, 6, 8, 12))))
nov9 = {}
for r in csv.reader(open(os.path.join(HERE, 'nov09.csv'))):
    nov9.setdefault((r[0], r[1]), []).append((r[2], np.array([num(x) for x in r[3:]]) if r[0] != 'filter' else None))
print('  9-10 November, 54 exposures a filter, one sine term removed:')
for f in ('F062', 'F087', 'F106', 'F146'):
    for ph in '12':
        q = nov9[f, ph]
        S, *C = [leftover(q[0][1], y, 1, 6.) for _, y in q[1:]]
        C = [c for c in C if c]
        print(f"    {f} photometry {ph}: star {S['scatter']:.1f}% lag-1 {S['lag'][0]:+.2f}; {len(C)} comparison stars, median {np.median([c['scatter'] for c in C]):.1f}%, as large as the star's: {sum(c['scatter'] >= S['scatter'] for c in C)}; their lag-1 spread {np.std([c['lag'][0] for c in C]):.2f}")

print('\nPART 2. Extra variation (comparison-star scatter removed) as a share of the light at that phase, photometry 1; correlation in the faint half')
for v in night:
    S, t = RES[1, v], LC[1, v][0]
    fine = np.arange(0, P, .01)
    d = np.abs((t - fine[np.argmax(waves(fine) @ np.linalg.lstsq(waves(t)[S['used']], LC[1, v][1][S['used']], rcond=None)[0])]) / P % 1)
    d, out, dof = np.minimum(d, 1 - d), [], len(t) / (len(t) - 9)
    for a, b in ((0, .125), (.125, .25), (.25, .375), (.375, .51)):
        g = (d >= a) & (d < b)
        lev = S['model'][g].mean()
        noise = np.median([np.nanmean(q['r'][g] ** 2) for q in CMP[v]]) * max(lev, 1)
        out.append('%.1f%%' % (np.sqrt(dof * (np.nanmean(S['r'][g] ** 2) - noise)) / lev))
    low = d >= .25
    g = low[1:] & low[:-1] & (np.diff(t) < 2.6)
    half = lambda r: np.nanmean((r[1:] * r[:-1])[g]) / np.nanmean(r[low] ** 2)
    print(f"  {night[v]}: from bright to faint quarter {' '.join(out)}; faint half lag-1 {half(S['r']):+.2f} ({g.sum()} pairs), comparison stars at most {max(half(q['r']) for q in CMP[v]):+.2f}, as large: {sum(half(q['r']) >= half(S['r']) for q in CMP[v])}")


def red(t, y, n=4):
    """White noise + a part whose correlation falls as exp(-dt/tau). Returns white, red (% of mean), tau (min), gain in ln L, 95% ranges."""
    S = leftover(t, y, n)
    u = S['used']
    tt, yy, B = t[u], 100 * y[u] / S['mean'], waves(t[u], n)
    d, m = np.abs(tt[:, None] - tt[None]), len(tt)

    def nll(w, r, tau):
        L = np.linalg.cholesky(np.eye(m) * w * w + r * r * np.exp(-d / tau))
        X, q = solve_triangular(L, B, lower=True), solve_triangular(L, yy, lower=True)
        e = q - X @ np.linalg.lstsq(X, q, rcond=None)[0]
        return .5 * e @ e + np.log(np.diag(L)).sum()
    opt = dict(xatol=.02, fatol=.02, maxiter=200)
    b = minimize(lambda p: nll(*np.exp(p)), np.log([5, 8, 5]), method='Nelder-Mead', options=opt)
    w, r, tau = np.exp(b.x)

    def span(grid, f, start):
        pr = [minimize(lambda p: f(p, x), start, method='Nelder-Mead', options=opt).fun - b.fun for x in grid]
        z = np.linspace(grid[0], grid[-1], 2000)
        ok = z[np.interp(z, grid, pr) < 1.92]
        return ok[0], ok[-1]
    st = span(np.arange(1.5, 16, 1.), lambda p, x: nll(np.exp(p[0]), np.exp(p[1]), x), b.x[:2])
    sr = span(np.arange(4., 13, .75), lambda p, x: nll(np.exp(p[0]), x, np.exp(p[1])), b.x[[0, 2]])
    e = S['r'][u]
    return w, r, tau, m / 2 * np.log(np.mean(e ** 2)) + m / 2 - b.fun, sr, st


print('\nPART 3. Size and memory of the irregular part, 29-30 November')
FIT = {}
for ph in (1, 2, 3):
    FIT[ph] = w, r, tau, gain, sr, st = red(*LC[ph, 'nov29'])
    print(f"  photometry {ph}: {r:.1f}% of the mean light (95% {sr[0]:.1f}-{sr[1]:.1f}), memory {tau:.1f} min (95% {st[0]:.1f}-{st[1]:.1f}), white noise {w:.1f}%, gain in ln likelihood {gain:.0f}")

print('\nPART 4. Second period: share of planted sine waves found (300 each, photometry 1, 29-30 November; threshold passed by 1% of simulated red noise)')
rg = np.random.default_rng(1)
t, y = LC[1, 'nov29']
S = RES[1, 'nov29']
t, y, (w, r, tau) = t[S['used']], 100 * y[S['used']] / S['mean'], FIT[1][:3]
L = np.linalg.cholesky(np.eye(len(t)) * w * w + r * r * np.exp(-np.abs(t[:, None] - t[None]) / tau))
Q = np.linalg.qr(solve_triangular(L, waves(t), lower=True))[0]
clean = lambda q: q - Q @ (Q.T @ q)
white = lambda v: clean(solve_triangular(L, v, lower=True))
span = np.ptp(t)
fr = np.arange(1 / 300, 1 / 4, .3 / span)
fr = fr[np.abs(fr[:, None] - np.arange(1, 4) / P).min(1) > .8 / span]
TR = np.array([np.linalg.qr(white(np.c_[np.cos(2 * np.pi * f * t), np.sin(2 * np.pi * f * t)]))[0].T for f in fr])
power = lambda q: .5 * ((TR @ q) ** 2).sum(1)
null = np.array([power(clean(rg.standard_normal(len(t)))).max() for _ in range(1000)])
thr, q0 = np.percentile(null, 99), white(y)
print(f"  strongest other period {1 / fr[power(q0).argmax()]:.0f} min; noise alone does as well in {100 * np.mean(null >= power(q0).max()):.0f}% of simulations")
for name, draw in (('within 1.2-25 cycles/day of the pulse', lambda: 1 / P + rg.choice([-1, 1]) * rg.uniform(1.2, 25) / 1440), ('4 to 12 min', lambda: 1 / rg.uniform(4, 12)),
                   ('20 to 60 min', lambda: 1 / rg.uniform(20, 60)), ('1 to 5 hours', lambda: 1 / rg.uniform(60, 300))):
    o = []
    for a in (.10, .13, .16, .20, .25):
        hit = 0
        for _ in range(300):
            f = draw()
            p = power(q0 + white(a * S['pulse'] * np.cos(2 * np.pi * f * t + rg.uniform(0, 2 * np.pi))))
            hit += p.max() > thr and abs(fr[p.argmax()] - f) < 1.2 / span
        o.append(f"{100 * a:.0f}% of pulse: {100 * hit / 300:.0f}%")
    print(f"  {name:38s}", ', '.join(o))

print('\nPART 5. Does every second pulse differ? And which period fits both visits? (photometry 1, red noise of part 3 in the errors)')
blocks = []
for v in night:
    t, y = LC[1, v]
    u, m = RES[1, v]['used'], RES[1, v]['mean']
    t, y = t[u], 100 * y[u] / m
    blocks.append((t, y, np.linalg.cholesky(np.eye(len(t)) * FIT[1][0] ** 2 + FIT[1][1] ** 2 * np.exp(-np.abs(t[:, None] - t[None]) / FIT[1][2]))))


def joint(per, extra=()):
    """Generalised least squares over both visits: own mean per visit, common pulse with four sine terms, optional extra frequencies."""
    A, q = [], []
    for i, (t, y, L) in enumerate(blocks):
        X = np.column_stack([np.full(len(t), i == j, float) for j in range(2)] + [g(2 * np.pi * k * t / per) for k in range(1, 5) for g in (np.cos, np.sin)] + [g(2 * np.pi * f * t) for f in extra for g in (np.cos, np.sin)])
        A.append(solve_triangular(L, X, lower=True))
        q.append(solve_triangular(L, y, lower=True))
    A, q = np.vstack(A), np.concatenate(q)
    c = np.linalg.lstsq(A, q, rcond=None)[0]
    e = q - A @ c
    return e @ e, c, np.sqrt(np.diag(np.linalg.inv(A.T @ A)))


grid = np.arange(15.05, 15.30, .0001)
x2 = np.array([joint(p)[0] for p in grid])
best = grid[x2.argmin()]
fine = np.arange(best - .0008, best + .0008, .00001)
xf = np.array([joint(p)[0] for p in fine])
near = fine[xf < xf.min() + 1]
others = [(x2[i] - x2.min(), grid[i]) for i in range(1, len(grid) - 1) if x2[i] < x2[i - 1] and x2[i] < x2[i + 1] and abs(grid[i] - best) > .003]
print(f"  best period {fine[xf.argmin()]:.5f} min (chi2 + 1: {near[0]:.5f}-{near[-1]:.5f}); next best {min(others)[1]:.4f} min, chi2 worse by {min(others)[0]:.0f}; at 15.2131 min worse by {np.interp(15.2131, grid, x2) - x2.min():.0f}")
_, c, e = joint(best, (.5 / best, 1.5 / best))
print(f"  pulse {np.hypot(c[2], c[3]):.1f}% of the mean; at twice the period {np.hypot(c[10], c[11]):.1f} +- {e[10:12].mean():.1f}%, at two thirds of it {np.hypot(c[12], c[13]):.1f} +- {e[12:14].mean():.1f}%")

print('\nPART 6. Temperature of one black body for the pulsed light, 3-sigma range (chi2 + 9, 10% flux-scale error added)')
A = rows(os.path.join(HERE, 'pulse_colour.csv'))
band = rows(os.path.join(HERE, 'bands.csv'))
W = [np.array([[num(b[k]) for k in ('micron', 'throughput', 'A_over_AV')] for b in band if b['filter'] == a['filter']]).T for a in A]
Tg = np.geomspace(1500, 40000, 900)
hottest = {}
for name, k, e in (('photometry 1, sine', 'amp1_nJy', 'err1'), ('photometry 2, sine', 'amp2_nJy', 'err2'), ('photometry 2, bright minus faint', 'brightminusfaint2_nJy', 'err2b'), ("parent entry's amplitudes", 'entry_nJy', 'entry_err')):
    a, s = np.array([num(r[k]) for r in A]), np.array([num(r[e]) for r in A])
    s, o = np.hypot(s, .1 * a), []
    for av in (0, 1, 2, 3):
        m = np.array([[np.average(l ** -3 / np.expm1(14387.77 / (l * T)) * 10 ** (-.4 * av * ex), weights=th / l) for l, th, ex in W] for T in Tg])
        x = (((a - ((m * a / s ** 2).sum(1) / (m * m / s ** 2).sum(1))[:, None] * m) / s) ** 2).sum(1)
        ok = Tg[x < x.min() + 9]
        o.append(f"A_V {av}: {Tg[x.argmin()]:.0f} K ({ok[0]:.0f}-{ok[-1]:.0f}), chi2 {x.min():.1f}")
        hottest[av] = max(hottest.get(av, 0), ok[-1])
    print(f"  {name:34s}", '; '.join(o))
print('  hottest value allowed by any of the four:', ', '.join(f'A_V {k}: {v:.0f} K' for k, v in hottest.items()))

print("\nPART 7. The parent entry's own table (pulse-series.csv, column pair0)")
f = os.path.join(HERE, '../../../../code/roman-lmc-15min-ir-variable/pulse-series.csv')
if os.path.exists(f):
    R = rows(f)
    for v, n in (('0', '17 November'), ('1', '29-30 November')):
        q = [r for r in R if r['visit'] == v]
        t = np.array([(num(r['mid_BJD_TDB']) - T0) * 1440 for r in q])
        ref = np.array([[num(r[f'ref{i}']) for r in q] for i in range(1, 9)])
        ens = np.nanmedian(ref / np.nanmedian(ref, 1)[:, None], 0)
        S, C = leftover(t, np.array([num(r['pair0']) for r in q])), [leftover(t, x / ens) for x in ref]
        print(f"  {n}: star {S['scatter']:.1f}%, lag-1 {S['lag'][0]:+.2f}; its 8 reference stars at most {max(c['scatter'] for c in C):.1f}% and {max(c['lag'][0] for c in C):+.2f}")
else:
    print('  table not found next to this folder; skipped')
