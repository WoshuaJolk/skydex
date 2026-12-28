"""Eclipse clock of ATO J306.2869+42.7907 (NADA-V75), 2003-2025: prints every number on the page and writes points.csv.
All times are BJD(TDB) - 2400000.5. A delay (O-C) is in seconds against the period P and mid-eclipse T0 below, taken from Brian Jordan's survey."""
import json, numpy as np, pandas as pd

P, T0, DAY = 0.2925064716, 59965.147546, 86400.0
year = lambda t: 2000 + (np.asarray(t) - 51544.0) / 365.25
wrap = lambda x: (x + .5) % 1 - .5
SHAPE = dict(zg='g', zr='r', zi='i', g='g', r='r', i='i', z='z', y='z', Halpha='r', G='G', BP='BP')   # which light-curve shape a filter uses
BANDS = ['g', 'r', 'i', 'z', 'G', 'BP', 'T']; NC = 5


def dip(x, s):
    return np.clip(1 - (np.abs(x) / s[0]) ** s[1], 0, None) ** s[2]


def columns(phase, smear, s):
    """three cosines (the heated face of the companion) and the two eclipses, averaged over the exposure"""
    f = phase[:, None] + np.linspace(-.5, .5, 5) * smear[:, None]
    return np.stack([np.cos(2 * np.pi * h * f).mean(1) for h in (1, 2, 3)] + [-dip(wrap(f), s).mean(1), -dip(wrap(f - .5), s).mean(1)], 1)


def calibrate(d):
    """Isaac Newton Telescope frames: brightness of the star against field stars, per filter (star magnitudes, frame zero points, small colour and position terms)"""
    out = []
    for b, q in d.groupby('band'):
        q = q.reset_index(drop=True); runs = sorted(q.run.unique()); f = q[q.star > 0]; f = f[f.groupby('star').run.transform('nunique') >= min(3, len(runs))]
        st = sorted(f.star.unique()); n, m = len(runs), len(st); X = np.zeros((len(f), m + 4 * n)); a = np.arange(len(f)); j = f.run.map({r: i for i, r in enumerate(runs)}).values
        X[a, f.star.map({s: i for i, s in enumerate(st)}).values] = 1; X[a, m + j] = 1; X[a, m + n + j] = f.g - f.i - 1.4; X[a, m + 2 * n + j] = f.x / 1000 - 1; X[a, m + 3 * n + j] = f.y / 1000 - 1
        prior = np.diag(np.r_[np.full(m + n, 1e-4), np.full(n, 100.), np.full(2 * n, 50.)]); w = np.ones(len(f)); e = np.hypot(f.err, .01).values
        for _ in range(8):
            A = np.vstack([X * (np.sqrt(w) / e)[:, None], prior]); c = np.linalg.lstsq(A, np.r_[f.mag * np.sqrt(w) / e, np.zeros(len(prior))], rcond=None)[0]; r = f.mag.values - X @ c; sc = 1.4826 * np.median(np.abs(r)); w = np.where(np.abs(r) < 4 * sc, 1., 1e-6)
        for _, t in q[q.star == 0].iterrows():
            i = runs.index(t.run); z = c[m + i] + c[m + n + i] * (t.g - t.i - 1.4) + c[m + 2 * n + i] * (t.x / 1000 - 1) + c[m + 3 * n + i] * (t.y / 1000 - 1); out.append((b, t.run, t.t, t.mag - z, np.hypot(t.err, .02), t.exp, sc))
    return pd.DataFrame(out, columns=['band', 'run', 't', 'mag', 'err', 'exp', 'scatter'])


def load():
    s = pd.read_csv('surveys.csv'); s['band'] = s.band.str.split('_').str[0] + np.where(s.survey == 'ZTF', '_' + s.band.str.split('_').str[-1], '')
    I = calibrate(pd.read_csv('int_stars.csv')); I['survey'] = 'INT'; T = pd.read_csv('tess_folded.csv')
    y = year(s.t); g = np.empty(len(s), object); z = (s.survey == 'ZTF').values; g[z] = ['ZTF %d' % (v - .15) for v in y[z]]
    for name, cut in (('Gaia', [2014.5, 2015.65, 2016.75, 2018.15, 2020.5]), ('Pan-STARRS', [2010, 2011, 2012, 2013, 2015])):
        k = (s.survey == name).values; g[k] = ['%s %d' % (name, i) for i in np.searchsorted(cut, y[k])]
    s['group'] = g; I['group'] = ['INT %d' % v for v in year(I.t)]; I.loc[year(I.t) > 2009, 'group'] = 'Pan-STARRS 1'    # the 2009-2010 frames only fix the brightness level
    tess = pd.DataFrame(dict(survey='TESS', band='T', t=T0 + (np.round((T.t_mean - T0) / P) + wrap(T.phase)) * P, mag=np.nan, flux=T.flux, err=T.err, exp=120., group='TESS ' + T.sector.astype(str)))
    I['use'] = I.band != 'U'; d = pd.concat([s, I[I.use].drop(columns=['use', 'scatter', 'run']), tess], ignore_index=True)
    d['flux'] = np.where(d.survey == 'TESS', d.flux, 10 ** (-.4 * (d.mag - d.groupby(['survey', 'band']).mag.transform('median')))); d['e'] = np.where(d.survey == 'TESS', np.hypot(d.err, 2e-4), np.hypot(d.err, .005) * d.flux / 1.0857)
    return d, I


class Clock:
    def __init__(s, d):
        s.d = d = d.reset_index(drop=True); s.t, s.f, s.e, s.sm = d.t.values, d.flux.values, d.e.values.copy(), d.exp.values / DAY / P; s.good = np.ones(len(d), bool); s.weight = np.ones(len(d))
        s.shape = np.array([BANDS.index(SHAPE.get(b.split('_')[0], 'T')) for b in d.band]); lev = d.survey + d.band + np.where(d.survey.isin(['ZTF', 'TESS']), d.group, ''); s.lev, _ = pd.factorize(lev); s.set, _ = pd.factorize(d.survey + d.band); s.group, s.names = pd.factorize(d.group); s.year = year(s.t); s.s = np.array([.03, 2., 1.5])
        k = d.survey.values != 'TESS'; s.night = np.where(k, np.floor(s.t).astype(int).astype(str) + d.survey.str[0], d.group.astype(str))

    def solve(s, delay, sh=None):
        """levels and light-curve shapes for a given delay of every point (linear), returns weighted residuals"""
        sh = s.s if sh is None else sh; B = columns(((s.t - T0 - delay / DAY) / P) % 1, s.sm, sh); nl = s.lev.max() + 1; X = np.zeros((len(s.t), nl + NC * len(BANDS))); X[np.arange(len(s.t)), s.lev] = 1
        for b in range(len(BANDS)): k = s.shape == b; X[np.ix_(k, range(nl + b * NC, nl + b * NC + NC))] = B[k]
        w = s.good * np.sqrt(s.weight) / s.e; A = X * w[:, None]; G = A.T @ A; G[np.diag_indices(len(G))] += 1e-6; c = np.linalg.solve(G, A.T @ (s.f * w)); r = s.f - X @ c; s.c = c; s.model = X @ c
        return r * w

    def normalise(s, delay):
        """bring every brightness level to 1, so that one light-curve shape (in units of the level) serves all sets of a colour"""
        for _ in range(4): s.solve(delay); L = np.where(s.c[s.lev] > .3, s.c[s.lev], 1.); s.f = s.f / L; s.e = s.e / L

    def rescale(s, delay):
        for _ in range(3):
            s.normalise(delay)
            s.solve(delay); r = (s.f - s.model) / s.e; inside = np.abs(wrap((s.t - T0 - delay / DAY) / P)) < .036; s.good = (np.abs(r) < np.where(inside, 12, 6)) | (s.d.survey == 'INT').values
            for k in np.unique(s.set[s.d.survey != 'INT']): j = (s.set == k) & s.good; s.e[s.set == k] *= max(np.sqrt((r[j] ** 2).mean()), 1.4826 * np.median(np.abs(r[j])))

    def smooth(s, th, y=None):
        x = ((s.year if y is None else y) - 2019) / 10; return sum(a * x ** i for i, a in enumerate(th))

    def groups(s, base, nboot=300):
        """one extra shift for every season, all solved together with levels and shapes; errors: the larger of the formal one and a bootstrap over nights"""
        n = len(s.names); step = np.where([g.startswith('INT 200') and g != 'INT 2007' for g in s.names], 150., 10.); at = lambda x: s.smooth(base) + x[s.group]; d = np.zeros(n)
        for _ in range(12):
            r = s.solve(at(d)).copy(); J = np.zeros((len(r), n))
            for i in range(n): u = np.eye(n)[i] * step; J[:, i] = (s.solve(at(d + u)) - s.solve(at(d - u))) / 2
            q = np.linalg.lstsq(J, -r, rcond=None)[0]; d = d + np.clip(q, -20, 20) * step
            if np.abs(q).max() < .02: break
            s.normalise(at(d))
        err = np.sqrt(np.diag(np.linalg.inv(J.T @ J))) * step; rng = np.random.default_rng(1); nights, k = np.unique(s.night.astype(str), return_inverse=True); survey = s.d.survey.values; B = []
        for _ in range(nboot):
            m = np.zeros(len(nights))
            for g in range(n): u = np.unique(k[s.group == g]); m[u] = np.bincount(rng.integers(0, len(u), len(u)), minlength=len(u)) if len(u) > 4 and not s.names[g].startswith('INT') else 1
            w = np.sqrt(m[k]); B.append(np.linalg.lstsq(J * w[:, None], -r * w, rcond=None)[0] * step)
        out = []; r = s.solve(at(d))
        for i, g in enumerate(s.names):
            j = (s.group == i) & s.good; tm = np.average(s.t[j], weights=1 / s.e[j] ** 2); out.append((g, j.sum(), len(set(s.night[j])), year(tm), s.smooth(base, year(tm)) + d[i], err[i], np.std(B, 0)[i], (r[j] ** 2).sum()))
        return pd.DataFrame(out, columns='season points nights year delay err_fit err_boot chi2'.split()).sort_values('year').reset_index(drop=True)

    def fit(s, fn, p, step):
        """Gauss-Newton with fixed steps; returns parameters, chi2, 1-sigma errors"""
        p = np.array(p, float); r = s.solve(fn(p)).copy(); H = np.diag(step)
        for _ in range(25):
            J = np.stack([(s.solve(fn(p + h)) - s.solve(fn(p - h))) / 2 for h in H], 1); dp = np.linalg.lstsq(J, -r, rcond=None)[0]; f = 1.
            while f > .01:
                new = s.solve(fn(p + f * dp * step)).copy()
                if new @ new <= r @ r + 1e-9: break
                f /= 2
            p = p + f * dp * step; done = r @ r - new @ new < .01; r = new
            if done: break
        return p, r @ r, np.sqrt(np.diag(np.linalg.inv(J.T @ J))) * step


POLY = np.array([10., 30., 60., 100., 100.])
if __name__ == '__main__':
    d, I = load(); c = Clock(d); print('points', len(d) - (d.survey == 'TESS').sum(), d.survey.value_counts().to_dict())
    pd.set_option('display.width', 200); print(I[['run', 'band', 't', 'mag', 'err', 'scatter']].round(3).to_string())
    old = (d.survey == 'INT').values
    # start: a parabola, then a quartic, without the old frames (weight zero)
    c.weight[old] = 0; th = np.array([-220., 1850., -2850.]); c.rescale(c.smooth(th)); th, x2, _ = c.fit(lambda q: c.smooth(q), np.r_[th, 1., 1.], POLY); c.rescale(c.smooth(th))
    e0 = c.smooth(th)
    def with_shape(v): c.s = v; return e0
    c.s, _, _ = c.fit(with_shape, c.s, np.array([5e-4, .1, .1])); print('eclipse shape', c.s.round(4)); c.rescale(e0)
    print('clipped', (~c.good).sum())
    print('ALL POINTS AT ONCE, 2010-2025 (no Isaac Newton frames)')
    for n in (3, 4, 5):
        th, x2, e = c.fit(lambda q: c.smooth(q), np.r_[th, 0, 0][:n], POLY[:n]); print(n, 'terms chi2 %.1f of %d' % (x2, (c.good & ~old).sum()), 'predicts 2007.71: %.0f s' % c.smooth(th, 2007.71), th.round(1), e.round(1), flush=True)
        if n == 5: quartic = th
    c.weight[:] = 1; q = c.groups(quartic); print(q.round(2).to_string())
    q.to_csv('points.csv', index=False)

    print('\nTHE TWO NIGHTS OF SEPTEMBER 2007 ALONE: how much fainter on the 17th than on the 18th (magnitudes)')
    raw = pd.read_csv('int_stars.csv'); tm = I.set_index('run').t; grid = np.arange(-12000, -1000, 10.); total = 0
    for b, r1, r2, sh in (('r', 583027, 583415, 'r'), ('g', 583029, 583417, 'g')):
        m = raw[raw.run == r1].merge(raw[raw.run == r2], on='star'); m['d'] = m.mag_x - m.mag_y; f = m[(m.star > 0) & m.r_x.between(14, 16.2)]; med = f.d.median(); mad = 1.4826 * (f.d - med).abs().median(); obs = m.d[m.star == 0].iloc[0] - med
        cal = I.set_index('run').mag; obs2 = cal[r1] - cal[r2]; cf = c.c[c.lev.max() + 1:].reshape(-1, NC)[BANDS.index(sh)]; mod = lambda t, x: 1 + columns(np.atleast_1d(((t - T0 - x / DAY) / P) % 1), np.full(np.size(x), 30 / DAY / P), c.s) @ cf
        diff = lambda x: -2.5 * np.log10(mod(tm[r1], x) / mod(tm[r2], x)); total = total + ((obs2 - diff(grid)) / .04) ** 2
        nodip = cf.copy(); nodip[3:] = 0; wave = 1 + columns(np.linspace(0, 1, 400), np.zeros(400), c.s) @ nodip; ph = lambda t: (t - T0 - grid / DAY) / P % 1; w = lambda t: 1 + columns(ph(t), np.zeros(len(grid)), c.s) @ nodip
        print(b, 'plain difference from %d field stars %.3f (their scatter %.3f); full calibration %.3f; expected if the delay is -5300 s: %.2f, -5700: %.2f, -5920: %.2f; without any eclipse at most %.2f' % (len(f), obs, mad, obs2, *[diff(np.array([v]))[0] for v in (-5300., -5700., -5920.)], (-2.5 * np.log10(w(tm[r1]) / w(tm[r2]))).max()))
    ok = grid[total < total.min() + 9]; print('delay from these four frames alone (0.04 mag errors): best %.0f s, allowed (chi2 + 9) %.0f to %.0f; chi2 rises by %.0f at -5700 and %.0f at -5920' % (grid[total.argmin()], ok.min(), ok.max(), *[np.interp(v, grid, total) - total.min() for v in (-5700, -5920)]))

    print('\nIS THE TELESCOPE CLOCK RIGHT? airmass written in the image header against the one computed from the recorded start time (17 September 2007)')
    for h in pd.read_csv('int_headers.csv').itertuples():
        def airmass(shift):    # low-precision sidereal time and precession are enough here
            jd = h.jd_utc_start + shift / DAY; yrs = (jd - 2451545) / 365.25; a, dd = np.radians(h.field_ra), np.radians(h.field_dec); a2 = a + np.radians(yrs * (46.12 + 20.04 * np.sin(a) * np.tan(dd)) / 3600); d2 = dd + np.radians(yrs * 20.04 * np.cos(a) / 3600)
            hour = np.radians((280.46061837 + 360.98564736629 * (jd - 2451545) - 17.8776) % 360) - a2; X = 1 / (np.sin(np.radians(28.7619)) * np.sin(d2) + np.cos(np.radians(28.7619)) * np.cos(d2) * np.cos(hour)); return X - .0018167 * (X - 1) - .002875 * (X - 1) ** 2
        t = np.arange(-1500, 1501, 1.); print('  run %d: header %.5f, computed %.5f; they agree for a clock error of %+.0f s' % (h.run, h.airmass, airmass(0), t[np.argmin(np.abs(airmass(t) - h.airmass))]))

    print('\nCURVES THROUGH THE SEASONS (chi2)')
    floor = q.season.str.split().str[0].map({'INT': 0, 'Gaia': 10, 'Pan-STARRS': 20, 'ZTF': 5, 'TESS': 5}).values; e1 = np.maximum(q.err_fit, q.err_boot).values; x = q.year.values - 2019; y = q.delay.values; src = q.season.str.split().str[0].values
    def line(A, k, e): w = 1 / e[k]; p = np.linalg.lstsq(A[k] * w[:, None], y[k] * w, rcond=None)[0]; return p, (((y - A @ p) / e)[k] ** 2).sum()
    pol = lambda n: np.vander(x, n + 1); alln = np.ones(len(x), bool)
    def orbit(per, e, tp):    # two independent parts of a light-travel orbit with a given period, stretch and closest-approach date, plus a straight line
        M = 2 * np.pi * (x - tp) / per; E = M.copy()
        for _ in range(60): E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
        return np.column_stack([x ** 0, x, np.cos(E), np.sin(E)])
    for tag, mult in (('survey clocks tied to 5-20 s', 1), ('three times looser', 3)):
        e = np.hypot(e1, floor * mult); print(tag)
        for name, k in (('all', alln), ('2010-2025 only', src != 'INT'), ('without the 2007 night', q.season.values != 'INT 2007'), ('without Pan-STARRS', src != 'Pan-STARRS'), ('without Gaia', src != 'Gaia')): print('  %-22s n %d: ' % (name, k.sum()) + ', '.join('%s %.1f' % (n, line(pol(i), k, e)[1]) for i, n in ((2, 'parabola'), (3, 'cubic'), (4, 'quartic'))) + ' | parabola predicts for 2007.71: %.0f s' % np.polyval(line(pol(2), k, e)[0], 2007.71 - 2019))
        per = np.arange(12, 151, 1.); C = np.array([line(orbit(v, 0, 0), alln, e)[1] for v in per]); i = C.argmin(); print('  circular orbit: best %.0f yr chi2 %.1f, chi2 + 4: %.0f-%.0f yr, + 9: %.0f-%.0f yr; at 15, 20, 30 yr: %s' % (per[i], C[i], per[C < C[i] + 4].min(), per[C < C[i] + 4].max(), per[C < C[i] + 9].min(), per[C < C[i] + 9].max(), np.round(np.interp([15, 20, 30], per, C), 1)))
        print('  stretched orbit (to 0.8), best chi2 by period:', {v: round(float(min(line(orbit(v, s, v * u), alln, e)[1] for s in np.arange(0, .81, .1) for u in np.arange(0, 1, .025))), 1) for v in (15, 20, 25, 30, 35, 40, 50, 80, 150, 400)})
    e = np.hypot(e1, floor); cyc = lambda v, s, u: np.column_stack([orbit(v, s, v * u), x ** 2])
    print('a cycle on top of a steady change, best chi2 by period: round', {v: round(float(line(cyc(v, 0, 0), alln, e)[1]), 1) for v in (10, 12, 14, 15, 16, 18, 20, 30)}, '| stretched (to 0.8)', {v: round(float(min(line(cyc(v, s, u), alln, e)[1] for s in np.arange(0, .81, .1) for u in np.arange(0, 1, .025))), 1) for v in (10, 12, 14, 15, 16, 18, 20, 30)})
    # Brian Jordan's eight published TESS points (days, BJD - 2457000; O-C and error in seconds), from vetoed_triggers_and_benchmarks.json of the parent survey
    J8 = np.array([(1695.584194, -21.7909, 37.719), (1729.221361, -114.8534, 26.5893), (2426.266477, 74.7051, 4.223), (2803.599919, 82.8382, 3.682), (2832.265495, 77.7727, 4.2101), (3346.783308, -14.7397, 4.9927), (3388.026627, -22.7934, 3.5818), (3539.836811, -81.0962, 11.5575)])
    w = np.vander(year(J8[:, 0] + 56999.5) - 2019, 3) / J8[:, 2:]; p = np.linalg.lstsq(w, J8[:, 1] / J8[:, 2], rcond=None)[0]; a = np.vander([2007.71 - 2019], 3)[0]; print("Jordan's eight points: parabola predicts %.1f +- %.1f minutes for 2007.71, period change %.2e" % (a @ p / 60, np.sqrt(a @ np.linalg.inv(w.T @ w) @ a) / 60, 2 * p[0] * P / DAY / 365.25 ** 2))
    k = src == 'TESS'; p, x2 = line(pol(2), k, e); w = pol(2)[k] / e[k][:, None]; a = np.vander([2007.71 - 2019], 3)[0]; print('TESS alone: parabola predicts %.0f +- %.0f s for 2007.71, period change %.2e' % (a @ p, np.sqrt(a @ np.linalg.inv(w.T @ w) @ a), 2 * p[0] * P / DAY / 365.25 ** 2))
    print('\nDRIFT (seconds per year)'); s = q.set_index('season'); er = pd.Series(e, index=q.season)
    for a, b in (('INT 2003', 'INT 2007'), ('INT 2007', 'Pan-STARRS 1'), ('Pan-STARRS 1', 'Gaia 1'), ('Gaia 1', 'Gaia 3'), ('Gaia 3', 'ZTF 2020'), ('ZTF 2020', 'ZTF 2023'), ('ZTF 2023', 'ZTF 2025')): dy = s.year[b] - s.year[a]; v, w = (s.delay[b] - s.delay[a]) / dy, np.hypot(er[a], er[b]) / dy; print('  %.1f to %.1f: %.0f +- %.0f, so the period was %+.3f +- %.3f s from %.3f s' % (s.year[a], s.year[b], v, w, v * P / 365.25, w * P / 365.25, P * DAY))

    print('\nTEN ECLIPSE TIMES PUBLISHED BY SIMSIR ET AL. 2026 (TJAA 7, 21, Table 1; BJD(TDB) - 2460000; 1 = the shallow eclipse), not used in any fit above')
    S = np.array([(155.484567, .000055, 0), (242.358896, .000024, 0), (537.496738, .000046, 0), (907.515611, .000096, 0), (918.338358, .000062, 0), (929.453473, .000080, 0), (931.503035, .000302, 0), (932.234709, .000436, 1), (932.380497, .000192, 0), (932.526202, .000286, 1)])
    ts = S[:, 0] + 59999.5; half = S[:, 2] / 2; dly = wrap((ts - T0) / P - half) * P * DAY; xs = year(ts) - 2019; es = np.hypot(S[:, 1] * DAY, 5); c4 = line(pol(4), alln, e)[0]
    for i in range(10): print('  %.2f: delay %.0f +- %.0f s, our curve %.0f, difference %+.0f s' % (year(ts)[i], dly[i], S[i, 1] * DAY, np.polyval(c4, xs[i]), dly[i] - np.polyval(c4, xs[i])))
    for n in (6, 10): X, Y, E = np.r_[x, xs[:n]], np.r_[y, dly[:n]], np.r_[e, es[:n]]; print('  all seasons and the first %d of them: ' % n + ', '.join('%s %.1f' % (m, (((Y - np.vander(X, d + 1) @ np.linalg.lstsq(np.vander(X, d + 1) / E[:, None], Y / E, rcond=None)[0]) / E) ** 2).sum()) for d, m in ((2, 'parabola'), (4, 'quartic'))))

    # what the figure needs
    e = np.hypot(e1, floor); k = src != 'INT'; ph = np.linspace(-.5, .5, 1001); cr = c.c[c.lev.max() + 1:].reshape(-1, NC)[BANDS.index('r')]; m = lambda p: -2.5 * np.log10(1 + columns(np.atleast_1d(p) % 1, np.full(np.size(p), 30 / DAY / P), c.s) @ cr); z = c.d[(c.d.survey == 'ZTF') & (c.d.band == 'zr_7292')].index; dl = c.smooth(quartic)
    json.dump(dict(parabola=line(pol(2), k, e)[0].tolist(), quartic=line(pol(4), alln, e)[0].tolist(), phase=ph.round(4).tolist(), model=m(ph).round(4).tolist(), t17=tm[583027], t18=tm[583415], fainter_17=float(I.set_index('run').mag[583027] - I.set_index('run').mag[583415]),
        ztf_phase=wrap((c.t[z] - T0 - dl[z] / DAY) / P).round(4).tolist(), ztf_mag=(-2.5 * np.log10(c.f[z] - c.c[c.lev[z]] + 1)).round(4).tolist()), open('figure_data.json', 'w'))
