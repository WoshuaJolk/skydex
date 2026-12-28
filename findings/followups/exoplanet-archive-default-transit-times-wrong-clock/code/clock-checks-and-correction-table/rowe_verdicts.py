"""Which clock is each printed transit time of Rowe et al. 2014 on? Verdict per planet, and the share of each clock.

Offset = right-clock (TDB) time minus printed time: 66.184 s if UTC was printed, 0 s if the time is right.
Two right-clock estimates that share the photons of the printed fit are used for each planet: our repeat of that fit on
the TDB light curves (refit_like_rowe.py, quarters 1-12) and the table of the same team made with the same program from
repaired files (Rowe et al. 2015 = the archive's Q1-Q12 KOI table). Both are compared with the printed ephemeris near the
middle of the data, where epoch and period errors do not add up. The printed periods carry a noise of their own (a few
1e-6 d), so the lever arm is shortened by the factor `lam`. Everything about the noise (weights of the two estimates, size
of the period noise, scale and tail of a Student-t distribution, common offset) is learnt by maximum likelihood from
objects that are NOT judged: for Rowe 2014 the objects of the same paper that are not default rows of the archive.
Controls run through the same steps: Morton et al. 2016 (its times are those of the Q1-Q12 table; expected 0 s), judged
against the refit of all quarters and the DR25 table, and the Q1-Q8 KOI table (expected 66.184 s).

Verdict (plan part B), R = Gaussian odds L(66.184 s)/L(0 s): confirmed UTC if R > 100 and within 3 sigma of 66.184 s;
cleared if R < 1/100 and within 3 sigma of 0; other if more than 3 sigma from both; undecided otherwise.

Usage: python3 rowe_verdicts.py ARCHIVE_TABLE NAMES DR25_KOI Q1Q8_KOI Q1Q12_KOI ROWE14_TABLE3 HOLCZER_TABLE2 SINGLE_TIMES OUT_DIR FIT.csv...
"""
import os, sys
import numpy as np, pandas as pd
from scipy.optimize import minimize
from scipy.special import gammaln


def tsv(path):
    head = None; rows = []
    for line in open(path):
        if line[0] == '#' or not line.strip(): continue
        c = line.rstrip('\n').split('\t')
        if head is None: head = c
        else: rows.append(c)
    d = pd.DataFrame(rows[2:], columns=head)
    for c in d:
        x = pd.to_numeric(d[c], errors='coerce')
        if x.notna().any(): d[c] = x
    return d

D, DAY = 66.184, 86400.0


def koi_table(path):
    k = pd.read_csv(path, comment='#', low_memory=False).drop_duplicates('kepoi_name').set_index('kepoi_name')
    return pd.DataFrame(dict(T=k.koi_time0bk, P=k.koi_period, e=k.koi_time0bk_err1, eP=k.koi_period_err1, snr=k.koi_model_snr))


def nearest(k, ts):
    return k['T'] + np.round((ts - k['T']) / k.P) * k.P


def prepare(printed, refit, others):
    """One row per object: printed ephemeris, errors of the matching refit, and offsets of all estimates at mid-data."""
    a = printed[(printed.e > 0) & (printed.eP > 0)].join(refit.add_suffix('_c'), how='inner')
    a['nc'] = np.round((a.Tc_c - a['T']) / a.P); a['lever'] = a.nc * (a.P_c - a.P) * DAY; ts = a['T'] + a.nc * a.P_c
    for name, (k, clock) in others.items(): a['x_' + name] = (nearest(k.reindex(a.index), ts) - ts) * DAY + clock
    return a


class Noise:
    """Weights and Student-t noise, learnt from objects that are not judged."""
    def __init__(self, cols): self.cols = cols; self.k = len(cols) - 1

    def offsets(self, a, q):
        w = np.r_[1 - q[:self.k].sum(), q[:self.k]]; l0, a_snr, a_P = q[self.k:self.k + 3]; eP = a.eP_c.values
        vr = (np.exp(l0) * 1e-6 * np.clip(a.snr.values / 40, .2, 5)**a_snr * (a.P.values / 5)**a_P)**2; vp = (.8 * eP)**2
        lam = np.where(np.abs(a.P_c.values - a.P.values) < 6 * np.sqrt(vp + vr), vp / (vp + vr), 0)
        x = a[['x_' + c for c in self.cols]].values @ w + lam * a.lever.values
        s = np.sqrt(a.eTc_c.values**2 + a.nc.values**2 * (1 - lam) * vp) * DAY
        return x, np.hypot(np.exp(q[self.k + 4]) * s, np.exp(q[self.k + 6]))

    def usable(self, a):
        z = a[['x_' + c for c in self.cols]]
        return (z.notna().all(axis=1) & (z.abs().max(axis=1) < 1500) & (a.lever.abs() < 3000) & (a.snr > 7)).values

    def learn(self, a):
        a = a[self.usable(a)]
        def nll(q):
            x, s = self.offsets(a, q); return -np.sum(logt((x - q[self.k + 3]) / s, 1.5 + np.exp(q[self.k + 5])) - np.log(s))
        q = np.r_[np.full(self.k, .5), 2., -.5, 0, 30, -.3, 1., 1.]
        for _ in range(3): q = minimize(nll, q, method='Nelder-Mead', options=dict(maxiter=4000, maxfev=4000, adaptive=True)).x
        self.q, self.nu, self.mu, self.n = q, 1.5 + np.exp(q[self.k + 5]), q[self.k + 3], len(a); return self

    def rescale(self, a, centre):
        """Factor on the scale for a class of objects (planets with timing variations), same shape, offset known."""
        a = a[self.usable(a)]; x, s = self.offsets(a, self.q); f = np.exp(np.linspace(-1, 3, 200))
        return f[np.argmax([np.sum(logt((x - centre) / (s * v), self.nu) - np.log(v)) for v in f])], len(a)

    def report(self):
        q, k = self.q, self.k
        return dict(n_learn=int(self.n), weights=dict(zip(self.cols, np.r_[1 - q[:k].sum(), q[:k]].round(2).tolist())), period_noise_1e6d=round(float(np.exp(q[k])), 2), snr_power=round(float(q[k + 1]), 2),
                    period_power=round(float(q[k + 2]), 2), offset_of_learning_set_s=round(float(self.mu), 1), kappa=round(float(np.exp(q[k + 4])), 2), floor_s=round(float(np.exp(q[k + 6])), 1), nu=round(float(self.nu), 1))


def logt(z, nu):
    return gammaln((nu + 1) / 2) - gammaln(nu / 2) - .5 * np.log(nu * np.pi) - (nu + 1) / 2 * np.log1p(z * z / nu)


def judge(x, s, nu):
    """s: Student scale. The error quoted is the half-width holding 68.3 %."""
    from scipy.stats import t
    e = s * t.ppf(.8415, nu); lnR = (x**2 - (x - D)**2) / (2 * e**2); lnRt = logt((x - D) / s, nu) - logt(x / s, nu)
    n0, n1 = np.abs(x) / e, np.abs(x - D) / e
    v = np.select([(lnR > np.log(100)) & (n1 <= 3), (lnR < -np.log(100)) & (n0 <= 3), (n0 > 3) & (n1 > 3)], ['confirmed UTC', 'cleared', 'other'], 'undecided')
    return e, lnR / np.log(10), lnRt / np.log(10), v


def share(x, s, nu, first=D, second=0.):
    """Share of objects at `second` when all others sit at `first`: best value, 95 % upper limit (likelihood, flat prior)."""
    f = np.linspace(0, 1, 2001); a = np.exp(logt((x - first) / s, nu)); b = np.exp(logt((x - second) / s, nu))
    L = np.sum(np.log(np.clip(np.outer(1 - f, a) + np.outer(f, b), 1e-300, None)), axis=1); i = L.argmax(); up = f[(L > L[i] - 1.353) & (f >= f[i])].max()
    p = np.exp(L - L[i]); c = np.cumsum(p) / p.sum()
    return dict(n=len(x), best=round(float(f[i]), 3), upper95=round(float(up), 3), upper95_flat_prior=round(float(f[np.searchsorted(c, .95)]), 3))


def mean_offset(x, s, nu):
    m = np.linspace(-200, 300, 5001); L = np.array([np.sum(logt((x - v) / s, nu)) for v in m]); g = L > L.max() - .5
    return round(float(m[L.argmax()]), 1), round(float((m[g].max() - m[g].min()) / 2), 1)


def main():
    archive, names, dr25, q8, q12, r14t, hol, single, out = sys.argv[1:10]; fits = pd.concat([pd.read_csv(f) for f in sys.argv[10:]])
    A = pd.read_csv(archive); n = pd.read_csv(names).drop_duplicates('pl_name').set_index('pl_name').koi_name; A['koi'] = n.reindex(A.planet).values
    A = A[A.koi.notna()].drop_duplicates('koi').set_index('koi'); src = lambda s: set(A.index[A.source == s])
    K = koi_table(dr25); t8 = koi_table(q8); t12 = koi_table(q12); h = tsv(hol); moving = {'K%08.2f' % k for k, v in zip(h.KOI, h.V) if str(v).strip() == 'V'}
    r = tsv(r14t); r.index = ['K%08.2f' % k for k in r.KOI]
    r14 = pd.DataFrame(dict(T=r['T0'] + 67, P=r.Per, e=r.e_T0, eP=r.e_Per, ttvfit=r.f_Per.astype(str).str.strip() == 't')); r14 = r14[~r14.index.duplicated()]
    c = {s: g.drop_duplicates('koi').set_index('koi')[['T0', 'P', 'Tc', 'eTc', 'eP', 'n']].rename(columns={'T0': 'T'}) for s, g in fits.groupby(fits.span.astype(str))}
    snr = K.snr; log = open(os.path.join(out, 'results.txt'), 'w'); P = lambda *v: print(*v, file=log)

    def add(a): a['snr'] = snr.reindex(a.index); a['moving'] = a.index.isin(moving); return a[a.snr.notna()]
    ctl = [];
    # Rowe et al. 2014: learn from objects of the paper that are not archive defaults, judge the defaults
    a = add(prepare(r14, c['12'], {'refit': (c['12'], 0), 'r15': (t12, 0)})); default = src('Rowe et al. 2014'); free = ~a.ttvfit & ~a.moving
    N = Noise(['refit', 'r15']).learn(a[free & ~a.index.isin(default)]); P('Rowe 2014 noise', N.report())
    a = a[N.usable(a)].copy(); a['offset'], a['scale'] = N.offsets(a, N.q); fm, nm = N.rescale(a[~a.ttvfit & a.moving & ~a.index.isin(default)], D); fm = max(fm, 1); P('scale factor for planets with timing variations', round(fm, 2), 'from', nm)
    a.loc[a.moving, 'scale'] *= fm; a = a[~a.ttvfit]
    a['err'], a['log10_odds'], a['log10_odds_heavy_tail'], a['verdict'] = judge(a.offset.values, a.scale.values, N.nu)
    held = a[~a.index.isin(default)]; ctl.append(('Rowe 2014, not in the archive list (used to learn the noise)', 66.184, held)); a = a[a.index.isin(default)].copy()
    # controls
    m = add(prepare(t12.drop(columns='snr'), c['17'], {'refit': (c['17'], 0), 'dr25': (K, 0)})); mor = src('Morton et al. 2016')
    M = Noise(['refit', 'dr25']).learn(m[~m.index.isin(mor) & ~m.moving]); P('Q1-Q12 table noise', M.report()); m = m[M.usable(m) & m.index.isin(mor)].copy(); m['offset'], m['scale'] = M.offsets(m, M.q)
    m['err'], m['log10_odds'], m['log10_odds_heavy_tail'], m['verdict'] = judge(m.offset.values, m.scale.values, M.nu); ctl.append(('Morton 2016', 0, m[~m.moving])); ctl.append(('Morton 2016, timing variations', 0, m[m.moving]))
    q = add(prepare(t8.drop(columns='snr'), c['8'], {'refit': (c['8'], 0), 'r15': (t12, 0)})); half = pd.util.hash_pandas_object(pd.Series(q.index), index=False).values % 2 == 0; parts = []
    for u in (half, ~half):
        Q = Noise(['refit', 'r15']).learn(q[~u & ~q.moving.values]); P('Q1-Q8 table noise', Q.report()); g = q[u]; g = g[Q.usable(g)].copy(); g['offset'], g['scale'] = Q.offsets(g, Q.q)
        g['err'], g['log10_odds'], g['log10_odds_heavy_tail'], g['verdict'] = judge(g.offset.values, g.scale.values, Q.nu); g['nu'] = Q.nu; parts.append(g)
    q = pd.concat(parts); ctl.append(('Q1-Q8 table', 66.184, q[~q.moving])); ctl.append(('Q1-Q8 table, timing variations', 66.184, q[q.moving]))
    rows = []
    for name, true, g in ctl:
        nu = {'M': M.nu, 'Q': Q.nu, 'R': N.nu}[name[0]]; x, s = g.offset.values, g.scale.values; d = dict(control=name, true_offset_s=true, n=len(g)); d.update({v: int((g.verdict == v).sum()) for v in ('confirmed UTC', 'cleared', 'other', 'undecided')})
        d['wrong_side'] = d['cleared' if true else 'confirmed UTC']; d['mean_offset_s'], d['mean_err_s'] = mean_offset(x, s, nu); z = (x - true) / g.err.values
        d['robust_sd_of_pull'] = round(1.4826 * np.median(np.abs(z)), 2); d['share_beyond_3_sigma'] = round(np.mean(np.abs(z) > 3), 4); w = share(x, s, nu, true, 0. if true else D); d['wrong_clock_share_best'], d['wrong_clock_share_upper95'] = w['best'], w['upper95']; rows.append(d)
        g.assign(control=name)[['control', 'T', 'e', 'P', 'snr', 'offset', 'err', 'scale', 'log10_odds', 'log10_odds_heavy_tail', 'verdict']].round(4).rename_axis('koi').to_csv(os.path.join(out, 'control_%d.csv' % len(rows)))
    pd.DataFrame(rows).to_csv(os.path.join(out, 'controls_summary.csv'), index=False)
    # planets fitted with their timing variations: single times of the same transits in the two papers
    a['method'] = 'ephemeris'; a['nu'] = N.nu; s = pd.read_csv(single).set_index('koi'); s = s[s.index.isin(default) & s.r15_offset.notna()]
    t = pd.DataFrame(dict(offset=s.r15_offset, scale=np.hypot(s.r15_err, 3.), method='single times')); t['err'], t['log10_odds'], t['log10_odds_heavy_tail'], t['verdict'] = judge(t.offset.values, t.scale.values, 30.)
    a = pd.concat([a, t]); a['ttvfit'] = a.ttvfit.astype(object).fillna(True).astype(bool); a['moving'] = a.index.isin(moving); a['snr'] = snr.reindex(a.index)
    o = A.loc[sorted(default)][['planet', 'T0', 'T0_err_d', 'period_d']].join(a[['method', 'offset', 'scale', 'err', 'log10_odds', 'log10_odds_heavy_tail', 'verdict', 'nu', 'x_refit', 'x_r15', 'moving', 'ttvfit', 'snr', 'n_c']]); o['verdict'] = o.verdict.fillna('undecided')
    for k in ('q1_q6', 'q1_q8', 'q1_q12'): pass
    o.to_csv(os.path.join(out, 'verdicts_raw.csv')); g = o[o.offset.notna()]; e = g[g.method == 'ephemeris']; nu = N.nu
    P('verdicts', o.verdict.value_counts().to_dict(), 'no measurement', int(o.offset.isna().sum()))
    sub = {'all with ephemeris': e.offset > -1e9, 'no timing variations': ~e.moving.astype(bool), 'timing variations': e.moving.astype(bool), 'period < 10 d': e.period_d < 10, '10-30 d': (e.period_d >= 10) & (e.period_d < 30),
           'period >= 30 d': e.period_d >= 30, 'error < 30 s': e.err < 30, 'error 30-60 s': (e.err >= 30) & (e.err < 60), 'error 60-120 s': (e.err >= 60) & (e.err < 120), 'error >= 120 s': e.err >= 120, 'S/N < 20': e.snr < 20, 'S/N >= 50': e.snr >= 50}
    rows = []
    for name, m_ in sub.items():
        y = e[m_]; d = dict(subset=name, **share(y.offset.values, y.scale.values, nu)); d['mean_offset_s'], d['mean_err_s'] = mean_offset(y.offset.values, y.scale.values, nu)
        for f in (1.2,): d['upper95_noise_x%.1f' % f] = share(y.offset.values, y.scale.values * f, nu)['upper95']
        rows.append(d)
    pd.DataFrame(rows).to_csv(os.path.join(out, 'unaffected_share.csv'), index=False)
    log.close(); print(open(os.path.join(out, 'results.txt')).read()); print(pd.read_csv(os.path.join(out, 'controls_summary.csv')).T.to_string()); print(pd.DataFrame(rows).to_string())


if __name__ == '__main__':
    if len(sys.argv) < 11: sys.exit(__doc__)
    main()
