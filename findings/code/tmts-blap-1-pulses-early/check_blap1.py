#!/usr/bin/env python3
"""TMTS-BLAP-1: did its pulses follow the clock printed by Lin et al. (2022)? Needs numpy only, works offline, about a minute.

ztf_light.csv: public ZTF images 2018 to 2025, times at the centre of the Solar System. pulse_delays.csv: the 138 delays printed
in the paper, and two TESS points. All delays are in minutes against the paper's steady clock, one pulse = 18.93 minutes.
Prints: the forecast and what came, the drift inside each season, every test of the count of pulses, and what other models can do."""
import csv, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); P, T0, END = 0.0131477151, 7325.0469, 9684.; PM = P * 1440; YR = 365.25
load = lambda f: list(csv.DictReader(open(os.path.join(HERE, f)))); wrap = lambda x: (x + PM / 2) % PM - PM / 2
D = load('pulse_delays.csv'); get = lambda s: np.array([[float(r[k]) for k in ('bjd_minus_2450000', 'delay_min', 'error_min')] for r in D if r['source'].startswith(s)])
OLD, TESS = get('Lin'), get('TESS'); L = load('ztf_light.csv'); band = np.array([r['band'] for r in L]); T, Y, S = (np.array([float(r[k]) for r in L]) for k in ('bjd_minus_2450000', 'mag_minus_middle', 'error')); S = np.hypot(np.maximum(S, .012), .022)
# printed numbers: offset, steady term, growth (in a million a year), orbit size (au), stretch, angle, closest approach, period
PAPER = np.array([-.18, -.00935, 2.23, .283, .526, np.radians(298), 9164.1, 1576.32]); ERR = np.array([.28, .00033, .09, .009, .05, np.radians(9), 26.9, 17.85])


def clock(q, t):
    M = 2 * np.pi * (t - q[6]) / q[7]; x = M + q[4] * np.sin(M)
    for _ in range(60): x = x - (x - q[4] * np.sin(x) - M) / (1 - q[4] * np.cos(x))
    nu = 2 * np.arctan2(np.sqrt(1 + q[4]) * np.sin(x / 2), np.sqrt(1 - q[4]) * np.cos(x / 2))
    return q[0] + q[1] / 60 * (t - T0) / P + .5 * q[2] * 1e-6 / YR * 1440 * (t - T0)**2 + q[3] * 499.004784 / 60 * (1 - q[4]**2) / (1 + q[4] * np.cos(nu)) * np.sin(nu + q[5])


def least(f, q, step, rounds=60, ok=lambda q: True):
    """least squares (Levenberg-Marquardt) for residuals f"""
    lam = 1e-3; r = f(q); c = r @ r
    for _ in range(rounds):
        J = np.array([(f(q + h) - f(q - h)) / 2e-3 for h in np.diag(step * 1e-3)]).T; H = J.T @ J; moved = False
        for _ in range(12):
            n = q - step * np.linalg.solve(H + lam * np.diag(np.diag(H) + 1e-9), J.T @ r)
            if ok(n):
                r2 = f(n)
                if r2 @ r2 < c: moved = True; break
            lam *= 5
        if not moved: break
        gain = c - r2 @ r2; q, r, c = n, r2, r2 @ r2; lam = max(lam / 8, 1e-10)
        if gain < 1e-6: break
    return q, c, np.linalg.pinv(H) * np.outer(step, step)


def shape(ph, q): return sum(q[2 * k] * np.cos(2 * np.pi * (k + 1) * ph) + q[2 * k + 1] * np.sin(2 * np.pi * (k + 1) * ph) for k in range(3))


# the pulse's shape in each colour, from the images the paper had, lined up with its own printed delays
near = np.array([np.median(OLD[abs(OLD[:, 0] - x) < 45, 1]) for x in OLD[:, 0]]); Q = {}
for b in 'gr':
    k = (band == b) & (T < END); ph = ((T[k] - T0) * 1440 - np.interp(T[k], OLD[:, 0], near)) / PM; A = np.array([f(2 * np.pi * j * ph) for j in (1, 2, 3) for f in (np.cos, np.sin)] + [np.ones(k.sum())]).T; g = np.ones(k.sum(), bool)
    for _ in range(4): q = np.linalg.lstsq(A[g] / S[k][g, None], Y[k][g] / S[k][g], rcond=None)[0]; r = Y[k] - A @ q; g = abs(r) < 4 * 1.4826 * np.median(abs(r))
    Q[b] = q[:6]
G = np.arange(0, 1, .004)


def misfit(a, z, slope=0., pick=None):
    """chi square at each phase for the images from a to z, with a drift in minutes per 100 days; one zero point a colour"""
    out = np.zeros(len(G)); N = 0; mid = T[(T >= a) & (T < z)].mean()
    for b in 'gr':
        k = np.nonzero((band == b) & (T >= a) & (T < z))[0]
        if pick is not None and len(k): k = pick.choice(k, len(k))
        if len(k) == 0: continue
        t, y, s = T[k], Y[k], S[k]; r = y - shape((t - T0) / P - slope * (t - mid) / 100 / PM - G[:, None], Q[b]); r -= (r / s**2).sum(1, keepdims=True) / (1 / s**2).sum(); out += np.minimum((r / s)**2, 16).sum(1); N += len(k)
    return mid, out, N


def blocks():
    B = []
    for a in np.arange(8200, 11200, 30.):
        if ((T >= a) & (T < a + 30)).sum() < 8: continue
        mid, c, N = misfit(a, a + 30); i = c.argmin(); lo, hi = c[(i - 3) % 250], c[(i + 3) % 250]; cu = (lo + hi - 2 * c[i]) / .012**2; B.append((mid, (G[i] - (hi - lo) / .024 / cu) * PM, max((2 / cu)**.5 * PM, .05) * max(1, (c[i] / max(N - 2, 1))**.5), N))
    return np.array(B)


if __name__ == '__main__':
    B = blocks(); old = B[:, 0] < END; d = wrap(B[old, 1] - np.interp(B[old, 0], OLD[:, 0], OLD[:, 1])); off = np.median(d); last = np.median(OLD[-4:, 1]); N = []
    print('images: %d before the paper ends, %d after. My delays agree with the printed ones to %.2f min' % ((T < END).sum(), (T >= END).sum(), 1.4826 * np.median(abs(d - off))))
    for t, y, e, n in B[~old]: y = wrap(y - off); y += PM * np.round((last - y) / PM); N.append((t, y, e, n)); last = y
    N = np.array(N); print("the paper's numbers on its own delays: scatter %.2f min" % np.std(OLD[:, 1] - clock(PAPER, OLD[:, 0])))
    fit, c, cov = least(lambda q: (OLD[:, 1] - clock(q, OLD[:, 0])) / np.hypot(OLD[:, 2], .5), PAPER, ERR, ok=lambda q: 0 <= q[4] < .95); cov = cov * max(1, c / (len(OLD) - 8)); rng = np.random.default_rng(1); W = rng.multivariate_normal(fit, cov, 1500); W = W[(W[:, 4] > 0) & (W[:, 4] < .9)]
    print('its model fitted again: growth %.2f +- %.2f in a million a year, orbit %.0f +- %.0f days' % (fit[2], cov[2, 2]**.5, fit[7], cov[7, 7]**.5)); date = lambda t: 2000 + (t - 1544.5) / YR
    say = lambda name, t, y, e: (lambda f: print('%s %.1f: seen %+.1f +- %.1f min, forecast %+.1f +- %.1f' % (name, date(t), y, e, f.mean(), f.std())))(np.array([clock(q, np.array([t]))[0] for q in W]))
    print('\n1. Seen against forecast'); [say('  TESS', *r) for r in TESS]; say('  ZTF ', *N[-1, :3])

    print('\n2. Drift inside each season, minutes per 100 days. No count from season to season is needed'); SL = np.arange(-6, 6.01, .1)
    for name, a, z in (('2023', 10110, 10370), ('2024', 10470, 10760), ('2025', 10830, 10945)):
        best = lambda pick=None, sl=SL: sl[np.argmin([misfit(a, z, s, pick)[1].min() for s in sl])]; m = best(); e = np.std([best(np.random.default_rng(i), SL[::4]) for i in range(16)]); f = np.array([np.diff(clock(q, np.array([(a + z) / 2 - 50, (a + z) / 2 + 50])))[0] for q in W[:300]]); print('   %s: seen %+.1f +- %.1f, forecast %+.1f +- %.1f' % (name, m, max(e, .1), f.mean(), f.std()))

    print('\n3. Is the count of pulses right?'); t, y = np.r_[OLD[-1, 0], N[:, 0]], np.r_[np.median(OLD[-4:, 1]), N[:, 1]]; gap = np.diff(t) > 60; dt, dy = np.diff(t)[gap], np.diff(y)[gap]
    print('   between seasons: %d gaps of %.0f to %.0f days. The count used needs a drift of %+.1f to %+.1f min per 100 days, one pulse more or fewer at least %.0f' % (gap.sum(), dt.min(), dt.max(), (dy / dt).min() * 100, (dy / dt).max() * 100, min(abs(dy + PM).__truediv__(dt).min(), abs(dy - PM).__truediv__(dt).min()) * 100))
    for name, a, z in (('2023', 10110, 10370), ('2024', 10470, 10760), ('2025', 10830, 10945)):
        k = (T >= a) & (T < z); mid = T[k].mean(); F = np.arange(-1.3, 1.3, .0008); base = misfit(a, z, {'2023': -1.2, '2024': -1.1, '2025': -1.2}[name])[1].min(); w = []
        for f in F: w.append(misfit(a, z, f * 100 * PM)[1][::5].min())
        w = np.array(w); far = abs(F) > .012; i = np.argmin(np.where(far, w, 1e9)); print('   inside %s (%d images): the best wrong count, %+.3f pulses a day, fits worse by %.0f in chi square' % (name, k.sum(), F[i], w[i] - base))
    A = np.r_[TESS[:, :3], N[N[:, 0] > 10100][:, :3]]; m = np.array([clock(q, A[:, 0]) for q in W[:400]]); r = wrap(A[:, 1] - m.mean(0)); s = np.hypot(A[:, 2], m.std(0)); print('   with no count at all, each point free to jump whole pulses: chi square %.0f for %d points, middle miss %.1f min' % (((r / s)**2).sum(), len(r), np.median(abs(r))))
    j = N[-1]; print('   September 2025 with one pulse added: %+.1f min, still %.0f errors from the forecast' % (j[1] + PM, (np.mean([clock(q, j[:1])[0] for q in W]) - j[1] - PM) / np.hypot(j[2], np.std([clock(q, j[:1])[0] for q in W]))))

    print('\n4. Can another version of the same model work?'); t = np.r_[OLD[:, 0], N[:, 0], TESS[:, 0]]; y = np.r_[OLD[:, 1], N[:, 1], TESS[:, 1]]; e = np.hypot(np.r_[OLD[:, 2], N[:, 2], TESS[:, 2]], .5); new = t > END
    def every(hold):
        """any orbit of 400 to 60,000 days, growth held or free"""
        k = [i for i in range(8) if not (i == 2 and hold is not None)]; res = []
        for p in (900, 1576, 2200, 3000, 4500, 8000, 20000):
            for w in (0, 1.6, 3.1, 4.7):
                for tp in (.2, .7):
                    q0 = np.array([0, 0, 2.23 if hold is None else hold, .5, .4, w, 8000 + tp * p, p]); st = np.array([1, .003, .5, .2, .1, .5, p / 10, p / 10]); full = lambda v: (lambda q: (q.__setitem__(k, v), q)[1])(q0.copy()); g = lambda v: (y - clock(full(v), t)) / e; good = lambda v: 0 <= full(v)[4] < .95 and 400 < full(v)[7] < 60000 and 0 <= full(v)[3] < 12
                    try: v, c, _ = least(g, q0[k], st[k], 40, good); res.append((c, full(v)))
                    except np.linalg.LinAlgError: pass
        c, q = min(res, key=lambda z: z[0]); r = y - clock(q, t); return c, q, r[~new].std(), r[new].std()
    c, q, a, z = every(2.23); print('   growth kept at 2.23, any orbit: chi square %.0f for %d delays, printed delays scatter %.1f min instead of 0.5' % (c, len(t), a))
    c, q, a, z = every(None); print('   everything free: chi square %.0f, growth %+.1f in a million a year (shrinking if below zero), orbit %.0f days, scatter %.1f and %.1f min' % (c, q[2], q[7], a, z))
