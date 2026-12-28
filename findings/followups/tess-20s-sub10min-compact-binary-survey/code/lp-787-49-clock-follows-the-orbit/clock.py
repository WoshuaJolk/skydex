"""LP 787-49: does the 154.6 s clock follow the 237.77 d orbit in Gaia DR4? Prints every measured number of the follow-up and writes results.json. The made-up clocks are in controls.py.
Usage: python3 clock.py    (a few minutes; needs numpy only)
Model: brightness = a_k cos(2 pi [f (t - A sin(2 pi (t - T0)/P)) - phase]), one phase for all data, one amplitude a_k >= 0 for each telescope.
'gain' is the drop in chi-square against no wave at all; 'orbit gain' the further drop against the best steady clock."""
import csv, json, os
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); TW = 2 * np.pi; F0 = 558.815
P0, eP = 237.7747, 0.1181                              # Gaia DR4 nss_two_body_orbit, circular solution: period and error (days)
T0, eT = 2457936.875 - 33.8073 - 2457000, 3.1841       # node passage (BTJD) and error (days)
A0, eA0, PLX, INC, eINC = 4.6876, 0.0417, 28.9344, 160.965, 1.870   # photocentre orbit (mas), parallax (mas), inclination (deg)
AU_S = 499.004784; R = {}
def read(n): return list(csv.DictReader(open(os.path.join(D, n))))
def say(k, v, text): R[k] = v; print('%-26s %s' % (k, text), flush=True)

# ---------- data as complex sums z = sum(w y exp(-i 2 pi F0 t)) with norm n = sum(w)/2 ----------
def load():
    B = []; H = []
    for r in read('tess_blocks.csv'):
        s, ex, t, n, sg = int(r['sector']), float(r['exposure_s']), float(r['btjd']), int(r['n']), float(r['sigma']); a = np.sinc(ex * F0 / 86400); h = np.sinc(ex * F0 / 2 / 86400); w = 1 / sg**2
        B.append(('TESS', 'S%d' % s, t, w * a * (float(r['cos1']) - 1j * float(r['sin1'])), w * n * a * a / 2)); H.append(('TESS', t, w * h * (float(r['cos_half']) - 1j * float(r['sin_half'])), w * n * h * h / 2))
    g = np.array([[float(v) for v in r.values()] for r in read('gaia_g.csv')]); t, y, e = g.T; k = np.abs(y - 1) < 0.02; t, y, e = t[k], y[k] - 1, e[k]; s = 0.003
    for _ in range(60): w = 1 / (e**2 + s**2); y0 = (w * y).sum() / w.sum(); s *= np.sqrt((w * (y - y0)**2).sum() / (len(y) - 1))
    R['gaia_transits_used'] = int(len(t)); R['gaia_extra_scatter_ppt'] = round(1e3 * s, 2)
    for a, b, c in zip(t, y - y0, w): B.append(('Gaia', 'Gaia', a, c * b * np.exp(-1j * TW * np.mod(F0 * a, 1)), c / 2)); H.append(('Gaia', a, c * b * np.exp(-1j * TW * np.mod(F0 / 2 * a, 1)), c / 2))
    z = read('ztf.csv'); n = 0
    for band in ('zg', 'zr', 'zi'):
        t = np.array([float(r['btjd_tdb']) for r in z if r['band'] == band]); m = np.array([float(r['mag']) for r in z if r['band'] == band]); y = -(m - np.median(m)) / 1.0857; k = np.abs(y) < 4 * 1.4826 * np.median(np.abs(y)); t, y = t[k], y[k] - y[k].mean(); w = 1 / y.var(); n += len(t)
        for a, b in zip(t, y): B.append(('ZTF', 'ZTF', a, w * b * np.exp(-1j * TW * np.mod(F0 * a, 1)), w / 2))
    R['ztf_points_used'] = n
    return B, H
class Data:
    def __init__(s, B): s.tel = np.array([b[0] for b in B]); s.sub = np.array([b[1] for b in B]); s.t = np.array([b[2] for b in B]); s.z = np.array([b[3] for b in B]); s.n = np.array([b[4] for b in B], float)
    def pick(s, m): q = object.__new__(Data); q.tel, q.sub, q.t, q.z, q.n = s.tel[m], s.sub[m], s.t[m], s.z[m], s.n[m]; return q
TH = np.exp(1j * np.linspace(0, TW, 120, endpoint=False))
def combine(Z, N):       # best common phase, amplitudes not negative
    b = 0
    for q in TH: b = np.maximum(b, sum(np.maximum((Z[k] * q).real, 0)**2 / N[k] for k in Z))
    return b
def gain(d, F, delay, fd=0.):      # delay: seconds, array (time, models); returns gain[frequency, model]
    E = np.exp(-1j * TW * (np.outer(F - F0, d.t) + fd * (d.t - 2000)**2 / 2)) * d.z; L = np.exp(1j * TW * F0 * delay / 86400); Z = {k: E[:, d.tel == k] @ L[d.tel == k] for k in np.unique(d.tel)}; return combine(Z, {k: d.n[d.tel == k].sum() for k in Z})
def orbit(t, A, P=P0, T=T0): return np.outer(np.sin(TW * (t - T) / P), np.atleast_1d(A))
F = np.arange(558.80, 558.8301, 2e-5); AA = np.arange(-120., 121., 2.)
def fixed(d, k=1):     # Gaia's period and node, nothing else; k: coarser grid
    F_, A_ = F[::k], AA[::k]; g = gain(d, F_, orbit(d.t, A_)); i, j = np.unravel_index(g.argmax(), g.shape); s = g[:, A_ == 0].max(); return dict(delay_s=float(A_[j]), f=round(float(F_[i]), 5), gain=round(float(g[i, j]), 1), steady=round(float(s), 1), orbit_gain=round(float(g[i, j] - s), 1), best_opposite_sign=round(float(g[:, A_ < -10].max() - s), 1))
def one(d, f, As, Ac, P):          # single model, quick
    x = TW * (d.t - T0) / P; z = d.z * np.exp(-1j * TW * ((f - F0) * d.t - F0 * (As * np.sin(x) + Ac * np.cos(x)) / 86400)); return combine({k: z[d.tel == k].sum() for k in d.names}, d.norm)
def walk(d, prior, steps=30000, seed=1):     # Metropolis walk over f, delay, node shift (days), period; prior: Gaia's errors on node and period (True), on the period only ('period'), none (False)
    d.names = list(np.unique(d.tel)); d.norm = {k: d.n[d.tel == k].sum() for k in d.names}; r = np.random.default_rng(seed)
    def L(p):
        x = TW * p[2] / p[3]; v = one(d, p[0], p[1] * np.cos(x), -p[1] * np.sin(x), p[3]); return v / 2 - (((p[2] / eT)**2 * (prior is True) + ((p[3] - P0) / eP)**2) / 2 if prior else 0)
    p = np.array([558.8190, 52., -4., P0 if prior else 237.2]); l = L(p); c = np.empty((steps, 4)); st = np.array([1.2e-5, 3.5, 2., .12 if prior else .4]) * .75
    for i in range(steps):
        q = p + st * r.normal(size=4); m = L(q) if abs(q[1]) < 200 and 230 < q[3] < 245 else -1e9
        if np.log(r.uniform()) < m - l: p, l = q, m
        c[i] = p
    return c[steps // 5:]
def pct(v, f='%.1f'): a, b, c = np.percentile(v, [15.87, 50, 84.13]); return f % b + ' (' + f % a + ' to ' + f % c + ')'
def thin(d, w=.5):     # merge blocks inside half a day (at 558.819 a day) to speed up the free search
    k = np.floor(d.t / w).astype(int); out = []
    for tel in np.unique(d.tel):
        for u in np.unique(k[d.tel == tel]): i = (d.tel == tel) & (k == u); t = (d.n[i] * d.t[i]).sum() / d.n[i].sum(); out.append((tel, '', t, (d.z[i] * np.exp(-1j * TW * (558.819 - F0) * (d.t[i] - t))).sum(), d.n[i].sum()))
    return Data(out)
def free(d, over=12, step=8., df=8e-5):       # any circular orbit between 60 and 1000 days: gain for each trial period
    global TH
    u = np.arange(-104, 105, step); u = u - u[np.abs(u).argmin()]; g = np.array([(a, b) for a in u for b in u if a * a + b * b <= 104**2]).T; PP = 1 / np.arange(1 / 1000, 1 / 60, 1 / 4200 / over); FF = np.arange(558.808, 558.8301, df)
    E = {k: np.exp(-1j * TW * np.outer(FF - F0, d.t[d.tel == k])) * d.z[d.tel == k] for k in np.unique(d.tel)}; N = {k: d.n[d.tel == k].sum() for k in E}; out = []; keep = TH; TH = keep[::5]
    for P in PP:
        x = TW * (d.t - T0) / P; L = np.exp(1j * TW * F0 * (np.outer(np.sin(x), g[0]) + np.outer(np.cos(x), g[1])) / 86400); out.append(combine({k: E[k] @ L[d.tel == k] for k in E}, N).max())
    TH = keep; return PP, np.array(out)

if __name__ == '__main__':
    B, H = load(); d = Data(B); TG = d.pick(d.tel != 'ZTF')
    # 1. orbit against steady clock
    for lab, m in (('all', d.tel != ''), ('TESS+Gaia', d.tel != 'ZTF'), ('TESS', d.tel == 'TESS'), ('Gaia', d.tel == 'Gaia'), ('TESS+ZTF', d.tel != 'Gaia'), ('Gaia+ZTF', d.tel != 'TESS'), ('all but sector 99', d.sub != 'S99'), ('all but sector 62', d.sub != 'S62'), ('all but sector 89', d.sub != 'S89')):
        r = fixed(d.pick(m)); say('fixed orbit, ' + lab, r, 'delay %+.0f s at f = %.5f; gain %.1f against %.1f for a steady clock: orbit gain %.1f (opposite sign at most %.1f)' % (r['delay_s'], r['f'], r['gain'], r['steady'], r['orbit_gain'], r['best_opposite_sign']))
    # 2. delay with Gaia's errors on period and node, and with both free
    for lab, m in (('all', d.tel != ''), ('TESS+Gaia', d.tel != 'ZTF'), ('TESS+ZTF', d.tel != 'Gaia'), ('Gaia+ZTF', d.tel != 'TESS'), ('all but sector 99', d.sub != 'S99')):
        c = walk(d.pick(m), True, 30000 if lab == 'all' else 8000); v = np.percentile(c, [15.87, 50, 84.13], 0); say('delay, ' + lab, [round(float(x), 1) for x in v[:, 1]], pct(c[:, 1]) + ' s' + ('; f = %.6f +- %.6f a day, turn %.4f s; node %s d from Gaia\'s' % (v[1, 0], (v[2, 0] - v[0, 0]) / 2, 86400 / v[1, 0], pct(c[:, 2])) if lab == 'all' else ''))
        if lab == 'all': R['f_per_day'] = round(float(v[1, 0]), 6); R['f_error'] = round(float(v[2, 0] - v[0, 0]) / 2, 6); R['clock_s'] = round(float(86400 / v[1, 0]), 6); R['node_shift_d'] = [round(float(x), 1) for x in v[:, 2]]; f1 = v[1, 0]; a1 = v[1, 1]; dt = v[1, 2]; best = v[1]
    c = walk(d, False); v = np.percentile(c, [15.87, 50, 84.13], 0); say('free period and node', dict(period_d=[round(float(x), 2) for x in v[:, 3]], delay_s=[round(float(x), 1) for x in v[:, 1]], node_shift_d=[round(float(x), 1) for x in v[:, 2]]), 'period %s d (Gaia %.2f +- %.2f), delay %s s, node %s d from Gaia\'s' % (pct(c[:, 3], '%.2f'), P0, eP, pct(c[:, 1]), pct(c[:, 2])))
    c = walk(d, 'period'); v = np.percentile(c, [15.87, 50, 84.13], 0); say('Gaia period, free node', dict(delay_s=[round(float(x), 1) for x in v[:, 1]], node_shift_d=[round(float(x), 1) for x in v[:, 2]]), 'delay %s s, node %s d from Gaia\'s (error there %.1f d)' % (pct(c[:, 1]), pct(c[:, 2]), eT))
    # 3. search for any orbit from 60 to 1000 days
    s = thin(d); PP, g = free(s); st = fixed(d)['steady']; i = g.argmax(); far = np.abs(np.log(PP / PP[i])) > .05; j = np.where(far, g, 0).argmax(); say('search, best period', [round(float(PP[i]), 1), round(float(g[i] - st), 1)], '%.1f d with orbit gain %.1f; next best elsewhere %.1f d with %.1f' % (PP[i], g[i] - st, PP[j], g[j] - st)); R['search, next best'] = [round(float(PP[j]), 1), round(float(g[j] - st), 1)]
    np.savetxt(os.path.join(D, 'period_search.csv'), np.column_stack([PP, g - st]), fmt='%.3f', delimiter=',', header='trial_period_d,orbit_gain', comments='')
    # 4. steady drift of the clock instead of, or on top of, the orbit
    zero = np.zeros((len(d.t), 1)); q = max((gain(d, F, zero, fd).max(), fd) for fd in np.arange(-1e-5, 1.0001e-5, 1e-7)); say('drift, no orbit', round(float(q[0] - st), 1), 'gain over a steady clock %.1f' % abs(q[0] - st))
    x = TW * dt / P0; od = np.outer(np.sin(TW * (d.t - T0) / best[3]) * np.cos(TW * dt / best[3]) - np.cos(TW * (d.t - T0) / best[3]) * np.sin(TW * dt / best[3]), [a1]); fd = np.r_[np.arange(-1e-5, 1.00001e-5, 1e-8)]; Q = np.array([gain(d, np.arange(558.8105, 558.8275, 4e-5), od, a).max() for a in fd]); i = Q.argmax(); ok = fd[Q > Q[i] - 9]
    Mc = lambda a, b: (a * b)**.6 / (a + b)**.2
    def chirp(M, fs):   # drift of a brightness signal at twice the orbital frequency of two points of chirp mass M (Msun), general relativity, cycles a day per day
        fo = fs / 86400 / 2; return 2 * 96 / 5 * (2 * np.pi)**(8 / 3) * (4.925491e-6 * M)**(5 / 3) * fo**(11 / 3) * 86400**2
    lim = max(abs(ok.min()), abs(ok.max())); Mx = (lim / chirp(1., f1))**.6
    say('drift with the orbit', dict(best=float(fd[i]), three_sigma=[float(ok.min()), float(ok.max())]), '%.0e cycles a day per day, 3-sigma range %.0e to %.0e; |change of the 154.6 s| below %.0e s per s' % (fd[i], ok.min(), ok.max(), lim / f1**2)); say('5.15-minute pair', dict(expected_drift=float(chirp(Mc(.3, .3), f1)), chirp_mass_limit=round(float(Mx), 3)), 'two stars of 0.3 Msun circling in 309.2 s would drift by %.1e; chirp mass above %.2f Msun excluded' % (chirp(Mc(.3, .3), f1), Mx)); R['drift scan, best gain further out'] = round(float(Q[np.abs(fd) > 2e-7].max() - Q[i]), 1); print('   best gain at drifts beyond 2e-7:', R['drift scan, best gain further out'])
    # 5. arrival time of each data set and the wave in each telescope
    x = lambda t: TW * (t - T0 - dt) / best[3]; de = a1 * np.sin(x(d.t)); z = d.z * np.exp(-1j * TW * ((f1 - F0) * d.t)); zz = z * np.exp(1j * TW * F0 * de / 86400); ref = np.angle(sum(zz[d.tel == k].sum() for k in np.unique(d.tel))); O = []
    for k in np.unique(d.tel): Z = zz[d.tel == k].sum(); N = d.n[d.tel == k].sum(); say('wave, ' + k, [round(1e3 * abs(Z) / N, 2), round(1e3 / np.sqrt(N), 2)], '%.2f +- %.2f parts per thousand; phase %.3f +- %.3f of a turn from the common one' % (1e3 * abs(Z) / N, 1e3 / np.sqrt(N), np.angle(Z * np.exp(-1j * ref)) / TW, np.sqrt(N) / abs(Z) / TW))
    ph = np.mod(x(d.t) / TW, 1); groups = [(s, d.sub == s) for s in ('S8', 'S35', 'S62', 'S89', 'S99')] + [('Gaia %d' % (n + 1), (d.tel == 'Gaia') & (ph >= a) & (ph < b)) for n, (a, b) in enumerate(((0, .125), (.125, .25), (.25, .5), (.5, .75), (.75, .875), (.875, 1.)))] + [('ZTF %d' % (n + 1), (d.tel == 'ZTF') & (ph >= a) & (ph < b)) for n, (a, b) in enumerate(((0, .5), (.5, 1.)))]
    for lab, m in groups:
        if not m.any(): continue
        Z = z[m].sum(); N = d.n[m].sum(); mo = -np.angle((d.n[m] * np.exp(-1j * TW * F0 * de[m] / 86400)).sum()) / TW * 86400 / F0; oc = -np.angle(Z * np.exp(-1j * ref)) / TW * 86400 / f1; er = np.sqrt(N) / abs(Z) / TW * 86400 / f1; phm = np.angle((d.n[m] * np.exp(1j * TW * ph[m])).sum()) / TW % 1; O.append([lab, round(float(phm), 4), round(float(oc), 1), round(float(er), 1), round(float(mo), 1)])
    chi = sum(((o[2] - o[4]) / o[3])**2 for o in O); say('arrival times', O, 'chi-square %.1f for %d groups' % (chi, len(O)))
    for o in O: print('   %-7s orbit phase %.3f  %+6.1f +- %4.1f s  model %+6.1f' % tuple(o))
    # 6. half the frequency (two equal spots: true turn 309.2 s)
    for k in ('TESS', 'Gaia'):
        h = [q for q in H if q[0] == k]; t = np.array([q[1] for q in h]); z2 = np.array([q[2] for q in h]); n = sum(q[3] for q in h); a = abs((z2 * np.exp(-1j * TW * ((f1 - F0) / 2 * t - f1 / 2 * a1 * np.sin(x(t)) / 86400))).sum()) / n; say('309.2 s, ' + k, [round(1e3 * a, 2), round(1e3 / np.sqrt(n), 2)], '%.2f +- %.2f parts per thousand' % (1e3 * a, 1e3 / np.sqrt(n)))
    # 7. what each star would give. Masses from Kawka & Vennes 2012 (spectrum): DA 0.96 +- 0.04, DC 0.63 +- 0.08
    r = np.random.default_rng(1); n = 400000; sini = np.sin(np.radians(r.normal(INC, eINC, n))); yr = P0 / 365.25; ph_au = r.normal(A0, eA0, n) / PLX; m1, m2 = r.normal(.96, .04, n), r.normal(.63, .08, n); a = ((m1 + m2) * yr**2)**(1 / 3); da, dc = a * m2 / (m1 + m2) * sini * AU_S, a * m1 / (m1 + m2) * sini * AU_S
    say('expected, centre of light', [round(float(v), 1) for v in np.percentile(ph_au * sini * AU_S, [15.87, 50, 84.13])], pct(ph_au * sini * AU_S) + ' s'); say('expected, DA', [round(float(v), 1) for v in np.percentile(da, [15.87, 50, 84.13])], pct(da) + ' s'); say('expected, DC', [round(float(v), 1) for v in np.percentile(dc, [15.87, 50, 84.13])], pct(dc) + ' s')
    g15 = lambda m1, m2: [((m1 + m2) * yr**2)**(1 / 3) * q / (m1 + m2) * np.sin(np.radians(INC)) * AU_S for q in (m2, m1)]; say('expected, other masses', [[round(v, 1) for v in g15(1.15, .58)], [round(v, 1) for v in g15(.98, .62)]], 'Gianninas+ 2011 (log g 8.91, about 1.15 + 0.58 Msun): DA %.0f, DC %.0f s; Zer0codestuff (0.98 + 0.62, light and orbit): DA %.0f, DC %.0f s' % (*g15(1.15, .58), *g15(.98, .62)))
    for lab, A, e in (('nominal', a1, (R['delay, all'][2] - R['delay, all'][0]) / 2), ('60 +- 6 s', 60, 6)): w = [np.exp(-((v - A) / e)**2 / 2).mean() for v in (da, dc)]; say('odds DA to DC, ' + lab, round(float(w[0] / w[1]), 1), '%.0f to 1 (delay %.0f +- %.1f s, those masses, equal odds before)' % (w[0] / w[1], A, e))
    ax = r.normal(a1, (R['delay, all'][2] - R['delay, all'][0]) / 2, n) / sini / AU_S; k = ax**3 / yr**2
    def other(m):
        q = np.full(n, .6)
        for _ in range(300): q = (k * (m + q)**2)**(1 / 3)
        return q
    say('orbit of the clock (au)', [round(float(v), 3) for v in np.percentile(ax, [15.87, 50, 84.13])], pct(ax, '%.3f')); say('if on the DA: DC mass', [round(float(v), 2) for v in np.percentile(other(m1), [15.87, 50, 84.13])], pct(other(m1), '%.2f') + ' Msun'); say('if on the DC: DA mass', [round(float(v), 2) for v in np.percentile(other(m2), [15.87, 50, 84.13])], pct(other(m2), '%.2f') + ' Msun'); say('speed of the DA', round(float(TW * a1 * 299792.458 / (P0 * 86400)), 1), '%.1f km/s along the line of sight, half-amplitude' % (TW * a1 * 299792.458 / (P0 * 86400)))
    # share of the light that comes from the DC: Gaia's centre-of-light orbit is smaller than the orbit of the DA by share x separation
    sh = (ax - ph_au) / ((m1 + other(m1)) * yr**2)**(1 / 3); say('if on the DA: share of the DC', [round(float(v), 2) for v in np.percentile(sh, [15.87, 50, 84.13])], pct(sh, '%.2f') + ' of the light'); q = .63
    for _ in range(300): q = (.96 + q) * (1 / 3 + A0 / PLX / ((.96 + q) * yr**2)**(1 / 3))
    say('share of a third', [round(float(v), 2) for v in (q, *g15(.96, q))], "DA of 0.96 Msun and Gaia's centre-of-light orbit then need a DC of %.2f Msun: delay %.0f s on the DA, %.0f s on the DC" % (q, *g15(.96, q)))
    # 8. H-alpha: depth of the sharp core below the curve drawn from the line wings
    h = read('halpha.csv'); V = np.array([float(q['velocity_km_s']) for q in h])
    for nm in list(h[0])[1:]:
        y = np.array([float(q[nm]) for q in h]); q = np.arange(200, 900, 10.); I = lambda a: np.interp(a, V, np.convolve(np.pad(y, 2, mode='edge'), np.ones(5) / 5, 'valid')); c0 = min(np.arange(-100, 201, 2.), key=lambda c: ((I(c + q) - I(c - q))**2).sum()); x_ = np.abs(V - c0); w = (x_ > 110) & (x_ < 450); p = np.polyfit(x_[w], y[w], 2); rs = y / np.polyval(p, x_); k = x_ <= 30; say('H-alpha core, ' + nm, [round(float(1 - rs[k].mean()), 3), round(float(rs[w].std() / np.sqrt(k.sum())), 3), float(c0)], '%.3f +- %.3f of the light (line centre %+.0f km/s)' % (1 - rs[k].mean(), rs[w].std() / np.sqrt(k.sum()), c0))
    y0 = np.array([float(q['LP 787-49']) for q in h]); c0 = R['H-alpha core, LP 787-49'][2]; g = np.abs(V) < 1300; g &= np.abs(V) > 150; share = []     # share of a lineless partner: wings of LP 787-49 against each comparison star
    for nm in list(h[0])[2:]: y = np.array([float(q[nm]) for q in h]); T = np.interp(V, V - R['H-alpha core, ' + nm][2], y) - 1; O_ = np.interp(V, V - c0, y0) - 1; share.append(1 - (O_[g] * T[g]).sum() / (T[g]**2).sum())
    say('partner share near H-alpha', [round(float(min(share)), 2), round(float(max(share)), 2)], '%.2f to %.2f of the light, from the line wings' % (min(share), max(share)))
    # 9. when the clock runs latest and earliest
    for nm, q in (('latest', .25), ('earliest', .75)):
        t = 2457000 + T0 + dt + q * best[3]; jd = t + np.ceil((2461402 - t) / best[3]) * best[3]; say('clock runs ' + nm, round(float(jd), 1), 'near JD %.0f = %s' % (jd, np.datetime64('2000-01-01') + np.timedelta64(int(np.floor(jd - 2451544.5)), 'D')))
    n0 = np.round((4403.5 + ref / TW / f1) * f1); tm = n0 / f1 - ref / TW / f1; say('ephemeris', dict(max_bjd_tdb=round(float(2457000 + tm), 6), node_bjd_tdb=round(float(2457000 + T0 + dt), 1), orbit_d=round(float(best[3]), 2)), 'brightest at the centre of mass at BJD(TDB) %.6f + n x %.12f d; add %.1f s x sin(2 pi (t - %.1f) / %.2f d)' % (2457000 + tm, 1 / f1, a1, 2457000 + T0 + dt, best[3]))
    json.dump(R, open(os.path.join(D, 'results.json'), 'w'), indent=1)
