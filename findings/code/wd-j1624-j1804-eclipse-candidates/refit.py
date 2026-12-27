"""Refit the seven systems from the unrounded, windowed measurements.
Run python refit.py > refits.csv. The candidate periods are initial conditions.
This does not rediscover a period. Run blind.py for the blind period test.
"""
from pathlib import Path
import csv,sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import pandas as pd
from scipy.optimize import minimize

ROOT=Path(__file__).resolve().parent
NB=40
GRIDS=np.arange(-4,4.001,.02)
WD={
    'E':(.615,8.002,.03,0),
    'N6':(.435,7.62,.075,0),
    'N7':(.392,7.52,.08,0),
    'N8':(.6,8.,.08,0),
    'J1804':(.472,7.75,.03,1.),
    'J1624':(.340,7.444,.07,0),
    'J1353':(.55,7.9,.095,0)
}
RJ=7.149e7
GN=6.674e-11
MS=1.989e30

def load(row):
    a=pd.read_csv(ROOT/(row.star+'.csv'),float_precision='round_trip')
    b=pd.read_csv(ROOT/'exposures.csv',float_precision='round_trip')
    b=b[b.star==row.star].set_index('sector')
    data={}
    for key,survey in [('G','Gaia'),('A','ATLAS'),('T','TESS')]:
        v=a[a.band==key]
        if v.empty:continue
        t=v.mjd_tdb.to_numpy()
        group=v.group.to_numpy()
        if key=='T':
            d=dict(s=group,e=b.loc[group,'error'].to_numpy(),x=b.loc[group,'exposure_min'].to_numpy(),
                   b=group*1000+np.floor((t-60000)/6.5).astype(int))
        else:
            d=dict(e=v.error.to_numpy(),x=np.full(len(v),4.42/60 if key=='G' else .5),b=group)
        data[survey]=dict(t=t,y=v.deficit.to_numpy(),**d)
    return row.model,row.seed_period_d,row.seed_mjd_tdb,row.seed_width_min,data

def wd(k, P, dm=0, dg=0):
    M, lg, m2 = WD[k][:3]
    M, lg = (M + dm, lg + dg)
    r = np.sqrt(GN * M * MS / 10 ** (lg - 2)) / RJ
    a = (GN * (M + m2) * MS * (P * 86400) ** 2 / 4 / np.pi ** 2) ** (1 / 3) / RJ
    return (r, 2 * np.pi * a / (P * 1440))

def lost(D, r, R):
    D = np.abs(D)
    f = np.zeros_like(D)
    q = D <= R - r
    f[q] = 1
    m = (D < R + r) & ~q & (D > abs(R - r))
    x = D[m]
    A = r * r * np.arccos(np.clip((x * x + r * r - R * R) / (2 * x * r), -1, 1)) + R * R * np.arccos(np.clip((x * x + R * R - r * r) / (2 * x * R), -1, 1)) - 0.5 * np.sqrt(np.clip((-x + r + R) * (x + r - R) * (x - r + R) * (x + r + R), 0, None))
    f[m] = A / (np.pi * r * r)
    f[(D <= abs(R - r)) & (R < r)] = (R / r) ** 2
    return f
GR = np.arange(0, 24, 0.006)

def curve(c, be, r, v):
    s = c * v / np.sqrt(1 - be * be)
    L = lost(np.hypot(be * s, v * GR), r, s - r)
    I = np.concatenate([[0], np.cumsum((L[1:] + L[:-1]) / 2) * 0.006])
    return (L, I, s - r, be * s)

def smear(m, x, I):
    g = lambda t: np.sign(t) * np.interp(np.abs(t), GR, I)
    return (g(m + x / 2) - g(m - x / 2)) / x

def width(L):
    return 2 * np.interp(-L.max() / 2, -L[::1], GR) if L.max() > 0 else 0

def solve(D, P, T0, span, starts, rv, wt=None, k='', S0=None, Rfix=None):
    N = span / P
    r, v = rv
    full_g = WD[k][3]

    def chi(p, full=False):
        o, dr, c = p[:3]
        pen = 0
        c = abs(c)
        if Rfix is None:
            be = p[3]
            if be < 0 or be > 0.9995 or c < 0.3:
                return 1000000000.0 if not full else None
        else:
            q = c * v / (Rfix + r)
            be = np.sqrt(max(1 - q * q, 0))
        if Rfix is not None and c * v > Rfix + r:
            return 1000000000.0
        L, I, R_, b_ = curve(c, be, r, v)
        if R_ < 0.15 or R_ > 5 or L.max() < 0.02:
            return 1000000000.0 if not full else None
        Pn = P + dr / 1440 / N
        Tn = T0 + o / 1440
        tot = 0
        O = {}
        for n, d in D.items():
            m = ((d['t'] - Tn + Pn / 2) % Pn - Pn / 2) * 1440
            h = smear(m, d['x'], I)
            w = d['w'] if wt is None else d['w'] * wt[n]
            y = d['y']
            if n == 'Gaia':
                hh = (w * h * h).sum()
                a = full_g or (min(max((w * h * y).sum() / hh, 0), 1.02) if hh > 0 else 0)
                c0 = 0
            else:
                s, sh, sy, shh, shy = (w.sum(), (w * h).sum(), (w * y).sum(), (w * h * h).sum(), (w * h * y).sum())
                de = s * shh - sh * sh
                a = max((s * shy - sh * sy) / de, 0) if de > 0 else 0
                hh = shh - sh * sh / s
                if n == 'TESS' and S0 is not None:
                    a = (a * hh + S0[0] / S0[1] ** 2) / (hh + 1 / S0[1] ** 2)
                    pen += ((a - S0[0]) / S0[1]) ** 2
                c0 = (sy - a * sh) / s
            z = y - c0 - a * h
            tot += (w * z * z).sum()
            if full:
                O[n] = dict(a=a / (1 - np.median(c0)) if n == 'ATLAS' else a, ea=hh ** (-0.5) if hh > 0 else np.nan, z=z / d['e'], h=h, m=m, c=c0)
        return (tot + pen, O, L, R_, b_, c) if full else tot + pen
    if not starts:
        return chi
    B = None
    for s in starts:
        z = np.array(s, float)[:4 if Rfix is None else 3]
        sim = np.vstack([z, z + np.eye(len(z)) * np.array([0.25, 0.25, 0.15, -0.08])[:len(z)]])
        q = minimize(chi, z, method='Nelder-Mead', options=dict(maxiter=500, xatol=0.001, fatol=0.01, initial_simplex=sim))
        q = minimize(chi, q.x, method='Nelder-Mead', options=dict(maxiter=300, xatol=0.001, fatol=0.01, initial_simplex=np.vstack([q.x, q.x + np.eye(len(z)) * np.array([0.08, -0.08, 0.05, -0.03])[:len(z)]])))
        if B is None or q.fun < B.fun:
            B = q
    return (B.x, B.fun, chi)

def timing(row, x, period, epoch, scale, gaia):
    k, _, _, _, D = load(row)
    P, T = (period, epoch - 2400000.5)
    G = GRIDS
    L, I, _, _ = curve(x[2], x[3], *wd(k, P))
    sc = scale
    ph = lambda t, o=0: ((t - T - o / 1440 + P / 2) % P - P / 2) * 1440
    B = []

    def block(n, g, lab, amp=None):
        d = {u: v[g] for u, v in D[n].items()}
        w = d['e'] ** (-2) / sc[n]
        C = []
        for o in G:
            m = ph(d['t'], o)
            h = smear(m, d['x'], I)
            if n == 'Gaia' or amp is not None:
                a = amp
                c = 0 if n == 'Gaia' else np.average(d['y'] - a * h, weights=w)
            else:
                s, sh, sy, shh, shy = (w.sum(), (w * h).sum(), (w * d['y']).sum(), (w * h * h).sum(), (w * h * d['y']).sum())
                de = s * shh - sh * sh
                a = max((s * shy - sh * sy) / de, 0) if de > 0 else 0
                c = (sy - a * sh) / s
            C.append(np.clip((d['y'] - c - a * h) ** 2 * w, 0, 16).sum())
        C = np.array(C)
        q = C.argmin()
        ok = G[C < C[q] + 1]
        hh = smear(ph(d['t'], G[q]), d['x'], I)
        z = np.sqrt(max(C.max() - C[q], 0))
        if len(ok) and ok.max() - ok.min() < 1.6 and (abs(G[q]) < 3.9) and (z > 3):
            B.append((n, lab, 2000 + (np.average(d['t'], weights=np.clip(hh, 0.02, 1)) - 51544.5) / 365.25, G[q], max((ok.max() - ok.min()) / 2, 0.02), len(d['t']), z, int(round((np.average(d['t'], weights=np.clip(hh, 0.02, 1)) - T) / P))))
    d = D['Gaia']
    for v in np.unique(d['b']):
        g = d['b'] == v
        h = smear(ph(d['t'][g]), d['x'][g], I) / L.max()
        if g.sum() > 4 and h.max() > 0.06 and (h.min() < 0.94):
            block('Gaia', g, 'visit', gaia)
    if 'ATLAS' in D:
        d = D['ATLAS']
        yr = 2000 + (d['t'] - 51544.5) / 365.25
        for a, b in ((2014, 2018), (2018, 2020), (2020, 2022), (2022, 2024), (2024, 2027)):
            g = (yr >= a) & (yr < b)
            g.sum() > 12 and block('ATLAS', g, '%d-%d' % (a, b))
    for s in np.unique(D['TESS']['s']):
        block('TESS', D['TESS']['s'] == s, 'month %d' % s)
    B = pd.DataFrame(B, columns='who when year off err n z cycle'.split())
    t = B.year - 2020
    w = 1 / np.hypot(B.err, 0.05)
    X = np.c_[np.ones(len(B)), t]
    C = np.linalg.inv((X * w.to_numpy()[:, None] ** 2).T @ X)
    c = C @ (X.T @ (B.off * w ** 2))
    q = ((B.off - X @ c) ** 2 * w ** 2).sum()
    f = max(1, (q / (len(B) - 2)) ** 0.5)
    u = (epoch - 2451545) / 365.25 - 20
    return (f * C[1, 1] ** 0.5 / 365.25 / 1440 * P, f * np.sqrt(C[0, 0] + 2 * u * C[0, 1] + u * u * C[1, 1]) / 1440, len(B))

def one(row):
    k, P, T0, W, D = load(row)
    rv = wd(k, P)
    allt = np.concatenate([d['t'] for d in D.values()])
    lo, hi = (allt.min(), allt.max())
    span = hi - lo
    mid = np.average([d['t'].mean() for d in D.values()])
    T1 = T0 + round((mid - T0) / P) * P
    N = span / P
    for n, d in D.items():
        d['w'] = d['e'] ** (-2)
    cc = W / 2 + rv[0] / rv[1]
    part = WD[k][3] > 0
    CS = (1.0, 1.4, 1.8, 2.3) if part else (cc * 0.92, cc * 1.05)
    BS = (0.75, 0.9, 0.97) if part else (0.3, 0.9)
    SZ = (2.2, 0.35) if k == 'J1804' else None
    st = [(o, 0, c, b) for o in (-0.25, 0.25) for c in CS for b in BS]
    x, f, chi = solve(D, P, T1, span, st, rv, k=k, S0=SZ)
    O = chi(x, True)[1]
    _, I0, _, _ = curve(abs(x[2]), x[3], *rv)
    d = D['Gaia']
    m = O['Gaia']['m']
    sl = O['Gaia']['a'] * (smear(m + 0.02, d['x'], I0) - smear(m - 0.02, d['x'], I0)) / 0.04
    e1 = np.hypot(d['e'], sl * 0.07)
    O['Gaia']['z'] = O['Gaia']['z'] * d['e'] / e1
    d['e'] = e1
    for n, d in D.items():
        z = O[n]['z']
        sc = max(1, (1.4826 * np.median(np.abs(z - np.median(z)))) ** 2) if n != 'Gaia' else max(1, np.mean(np.clip(z, -4, 4) ** 2))
        g = np.abs(z) < 5 * sc ** 0.5
        D[n] = {q: v[g] for q, v in d.items()}
        D[n]['w'] = D[n]['e'] ** (-2) / sc
        D[n]['sc'] = np.full(g.sum(), sc)
    x, f, chi = solve(D, P, T1, span, [x, (x[0], x[1], x[2] * 1.08, max(x[3] - 0.15, 0.05)), (x[0], x[1], x[2] * 0.95, min(x[3] + 0.05, 0.99))], rv, k=k, S0=SZ)
    _, O, L, R_, b_, c_ = chi(x, True)
    rng = np.random.default_rng(7)
    B = []
    for b in range(NB):
        wt = {n: rng.exponential(1, len(u))[iv] for n, d in D.items() for u, iv in [np.unique(d['b'], return_inverse=True)]}
        y = solve(D, P, T1, span, [x], rv, wt, k=k, S0=SZ)[0]
        q = chi(y, True)
        B.append((y[0], y[1], width(q[2]), 2 * q[5], q[3], q[4], q[2].max()))
    B = np.array(B)
    sd = lambda v: 1.4826 * np.median(np.abs(v - np.median(v)))
    Pn = P + x[1] / 1440 / N
    Tn = T1 + x[0] / 1440
    o, dr = (B[:, 0] / 1440, B[:, 1] / 1440 / N)
    Cv = np.cov(o, dr)
    sP = sd(dr) or np.sqrt(Cv[1, 1])
    n0 = int(round(-Cv[0, 1] / Cv[1, 1]))
    Tb = Tn + n0 * Pn
    off = lambda t: (o + dr * round((t - Tn) / Pn)) * 1440
    gaia = O['Gaia']['a']
    epoch = Tb + 2400000.5
    scale = {k: round(d['sc'][0], 3) for k, d in D.items()}
    dp, dt, n = timing(row, x, Pn, epoch, scale, gaia)
    st = sd(off(Tb)) / 1440
    sw = sd(B[:, 2])
    return [row.star, Pn, max(sP, float('%.3e' % dp)), epoch, max(st, float('%.3e' % dt)), width(L), max(sw, 0.1), min(1.0, gaia * L.max()), sP, st, sw, dp, dt, n, sum((len(d['t']) for d in D.values()))]
if __name__ == '__main__':
    seeds = pd.read_csv(ROOT / 'seeds.csv', float_precision='round_trip')
    w = csv.writer(sys.stdout, lineterminator='\n')
    w.writerow('star period_d period_err_d mid_eclipse_bjd_tdb mid_eclipse_err_d length_min length_err_min model_gaia_depth_fraction boot_period_d boot_epoch_d boot_width_min timing_period_err_d timing_epoch_err_d blocks kept'.split())
    with ProcessPoolExecutor(4) as pool:
        for result in pool.map(one, [x for _, x in seeds.iterrows()]):
            w.writerow(result)
            sys.stdout.flush()
