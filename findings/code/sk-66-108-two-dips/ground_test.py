"""Sk -66 108: the test of its second dip (and of the main dip, as control) in the ASAS-SN light curve.
Usage: python3 ground_test.py LIGHTCURVE.csv OUTPUT_FOLDER      (Python 3 and numpy)
LIGHTCURVE.csv: ASAS-SN Sky Patrol V3, star "Gaia DR3 4660212934107323776", format=csv, exclude_quality=0x617.
Loss = light 2.5 to 8 days either side of the middle, minus light within 0.75 day of it. Score = loss / its error.
The middle may move 1.25 days either way; every made-up date gets the same freedom."""
import sys, json, os, numpy as np
from math import comb

def load(fn):
    head = {}; rows = []
    for l in open(fn):
        if l.startswith('#'):
            if l.startswith('# object:'):
                head = json.loads(l.split(':', 1)[1])
            continue
        rows.append(l.rstrip('\n').split(','))
    if len(rows) < 2:
        return head, None
    h = rows[0]; R = rows[1:]; ix = {k: i for i, k in enumerate(h)}
    def col(k, f=float):
        return np.array([f(r[ix[k]]) for r in R])
    t = col('bjd') - 2457000; fl = col('flux'); fe = col('flux_err'); q = col('quality', int); det = col('detected', int)
    key = np.array([r[ix['band']] + r[ix['camera']] + r[ix['field']] for r in R])
    m = (q == 0) & (det == 1) & np.isfinite(fl) & np.isfinite(fe) & (fe > 0)
    t, fl, fe, key = t[m], fl[m], fe[m], key[m]
    y = np.full(len(t), np.nan); s = np.full(len(t), np.nan)
    for k in set(key):
        mk = key == k
        if mk.sum() < 30:
            continue
        md = np.median(fl[mk]); y[mk] = fl[mk] / md - 1
        mad = 1.4826 * np.median(np.abs(y[mk] - np.median(y[mk])))
        s[mk] = np.sqrt((fe[mk] / md) ** 2 + (0.5 * mad) ** 2)   # quoted error plus half the camera's own scatter
    g = np.isfinite(y) & np.isfinite(s) & (s < 5 * np.nanmedian(s))
    o = np.argsort(t[g])
    return head, (t[g][o], y[g][o], 1 / s[g][o] ** 2)
P, T0 = 136.700, 2350.121; T2 = T0 + 0.34 * P
fn, out = sys.argv[1:3]
head, (t, y, w) = load(fn)
# group names in the same order as load() returns its points
rows = [l.rstrip('\n').split(',') for l in open(fn) if not l.startswith('#')]
ix = {k: i for i, k in enumerate(rows[0])}
lut = {round(float(r[ix['bjd']]) - 2457000, 6): (r[ix['band']], r[ix['band']] + '/' + r[ix['camera']] + '/' + r[ix['field']]) for r in rows[1:]}
band = np.array([lut[round(x, 6)][0] for x in t]); grp = np.array([lut[round(x, 6)][1] for x in t])
SH = np.arange(-1.25, 1.26, 0.25)   # centre freedom within +-1.4 d in 0.25 d steps

def meas(ph, y, w):
    a = np.abs(ph); i = a < 0.75; o = (a > 2.5) & (a < 8)
    if i.sum() < 5 or o.sum() < 10: return np.nan, np.nan, 0
    wi, wo = w[i].sum(), w[o].sum()
    L = (w[o] * y[o]).sum() / wo - (w[i] * y[i]).sum() / wi
    return L, L / np.sqrt(1 / wi + 1 / wo), int(i.sum())

def best(c, y, w, per=P, t=t):
    r = []
    for s in SH:
        ph = (t - c - s + per / 2) % per - per / 2
        r.append(meas(ph, y, w) + (s,))
    return max(r, key=lambda q: -9 if np.isnan(q[1]) else q[1])

def folddist(a, b): return abs((a - b + P / 2) % P - P / 2)
cent = [T0 + d for d in np.arange(0, P, 0.7)]
fk = [c for c in cent if folddist(c, T0) > 9.5 and folddist(c, T2) > 9.5]
F = np.array([best(c, y, w)[1] for c in fk]); Floss = np.array([best(c, y, w)[0] for c in fk])
pers = [p for p in np.linspace(110, 165, 1000) if abs(p - P) > 1.5]
res = dict(n_points=len(t), bands={b: int((band == b).sum()) for b in set(band)}, span=[float(t[0]), float(t[-1])], n_fake=len(fk), fake_max=float(F.max()), fake_max_loss=float(Floss[F.argmax()]))
for name, c in (('main', T0), ('second', T2)):
    L, S, n, s = best(c, y, w); cc = c + s; r = dict(loss=L, score=S, n_in=n, shift=s, phase=((cc - T0) / P) % 1)
    W = np.array([best(c, y, w, p)[1] for p in pers]); r['wrong_periods_as_high'] = float(np.mean(W >= S)); r['wrong_period_max'] = float(np.nanmax(W))
    ph = (t - cc + P / 2) % P - P / 2; r['n_wrong'] = len(pers)
    r['band'] = {b: meas(ph[band == b], y[band == b], w[band == b])[:3] for b in sorted(set(band))}
    r['group'] = {g: meas(ph[grp == g], y[grp == g], w[grp == g])[:3] for g in sorted(set(grp))}
    r['group'] = {g: v for g, v in r['group'].items() if v[2] >= 5}
    cyc = np.round((t - cc) / P).astype(int); C = []
    for k in np.unique(cyc):
        m = cyc == k; i = np.abs(ph[m]) < .75; o = (np.abs(ph[m]) > 2.5) & (np.abs(ph[m]) < 8)
        if i.sum() >= 2 and o.sum() >= 4:
            ym, wm = y[m], w[m]; l = np.average(ym[o], weights=wm[o]) - np.average(ym[i], weights=wm[i])
            C.append((int(k), float(l), float(l / np.sqrt(1 / wm[i].sum() + 1 / wm[o].sum())), int(i.sum())))
    r['cycles'] = C; n = len(C); p = sum(c_[1] > 0 for c_ in C); r['cyc_pos'] = [p, n, sum(comb(n, j) for j in range(p, n + 1)) / 2 ** n]
    gp = sum(v[0] > 0 for v in r['group'].values()); r['groups_pos'] = [gp, len(r['group'])]
    lo, hi = (0.04, 0.12) if name == 'main' else (0.02, 0.07)
    T = dict(above_fakes=S > F.max(), wrong_ok=r['wrong_periods_as_high'] <= .01, loss_ok=lo <= L <= hi, bands=all(v[0] > 0 and v[1] >= 3 for v in r['band'].values()),
             groups=gp >= .8 * len(r['group']), cycles=r['cyc_pos'][2] < .01)
    r['tests'] = {k: bool(v) for k, v in T.items()}; r['PASS'] = all(T.values()); res[name] = r
for dep in (0.04, 0.05):
    S = []
    for c in fk:
        ph = (t - c + P / 2) % P - P / 2; S.append(best(c, (1 + y) * (1 - dep * np.clip(1 - np.abs(ph) / 1.5, 0, 1)) - 1, w)[1])
    res[f'plants_{dep}'] = dict(caught=float(np.mean(np.array(S) > F.max())), n=len(S), median_score=float(np.median(S)))
res['fakes'] = [((c - T0) / P, float(a)) for c, a in zip(fk, F)]
os.makedirs(out, exist_ok=True); json.dump(res, open(out + '/ground.json', 'w'), indent=1, default=float)
np.savez(out + '/ground.npz', t=t, y=y, w=w, band=band)
r = {k: v for k, v in res.items() if k != 'fakes'}; print(json.dumps(r, default=lambda x: float(x)).replace('"main"', '\n"main"').replace('"second"', '\n"second"').replace('"plants', '\n"plants').replace('"cycles"','\n "cycles"').replace('"group"','\n "group"'))
