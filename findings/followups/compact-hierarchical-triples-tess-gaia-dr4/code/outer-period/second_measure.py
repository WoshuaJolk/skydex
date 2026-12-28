"""Second, separately written check of the dips and the period, from second_visits.csv, gaia_transits.csv and tess_dip.csv: python second_measure.py  (numpy only, about a minute)"""
import csv, numpy as np
from datetime import datetime, timedelta
from orbit import delay, P_IN, T_PAIR
utc = lambda b: (datetime(2000, 1, 1, 12)+timedelta(days=b-2451545-69.184/86400)).strftime('%Y-%m-%d %H:%M')
col = lambda f: {k: np.array([r[k] for r in csv.DictReader(open(f))]) for k in next(csv.reader(open(f)))}; mad = lambda x: 1.4826*np.median(np.abs(x-np.median(x)))
v = col('second_visits.csv'); n = v['images'].astype(int); k2 = n >= 2; t, r = v['bjd_tdb'].astype(float)[k2], v['fainter_mag'].astype(float)[k2]; sc = np.array([float(x or .03) for x in v['comp_scatter']])[k2]; e = np.sqrt(sc**2+.006**2+.004**2)
flag = (v['flags'].astype(int)[k2] & 4100) != 0; cam = v['camera'][k2]; n = n[k2]
# TESS: measured profile of the dip, hourly
d = col('tess_dip.csv'); a, f = d['bjd_tdb'].astype(float)-2460063, d['relative_flux'].astype(float); o = (np.abs(a) > .5) & (np.abs(a) < 1.5); f = f-np.polyval(np.polyfit(a[o], f[o], 2), a)
edge = np.arange(-.6, .601, 1/24); h = np.array([f[(a >= x) & (a < x+1/24)].mean() for x in edge[:-1]]); mid = edge[:-1]+1/48; depth = -np.sort(h)[:5].mean(); prof = np.clip(-h/depth, 0, None); prof[np.abs(mid) > .42] = 0; S = lambda x: np.interp(x, mid, prof, left=0, right=0)
print('TESS depth %.4f of the light = %.3f mag' % (depth, -2.5*np.log10(1-depth)))
g = col('gaia_transits.csv'); tg = g['bjd_tdb'].astype(float); j = np.argmin(np.abs(tg-2457403.825)); keep = {}
print('Gaia, visit of %s UT, left out of each fit' % utc(tg[j]))
for nh in (2, 3, 4, 6):
    for trend in (0, 1):
        ph = 2*np.pi*(tg-delay(tg)-T_PAIR)/P_IN; X = np.column_stack([np.ones(len(tg))]+[q(i*ph) for i in range(1, nh+1) for q in (np.cos, np.sin)]+[(tg-2457900)/1000]*trend); line = []
        for b in ('g_mag', 'bp_mag', 'rp_mag'):
            y = np.array([float(x or 'nan') for x in g[b]]); ok = np.isfinite(y); y[~ok] = 0; u = ok.copy(); u[j] = False
            for _ in range(10): q = y-X@np.linalg.lstsq(X[u], y[u], rcond=None)[0]; s = mad(q[u]); u = ok & (np.abs(q) < 4*s); u[j] = False
            q[~ok] = 0; line.append('%s %+.4f (next %+.4f)' % (b[:-4], q[j], np.delete(q, j).max()))
            if b == 'g_mag': keep[nh, trend] = q
        print('   %d harmonics%s: ' % (nh, ', linear trend' if trend else ''), ', '.join(line))
rg = keep[4, 1]
print('ASAS-SN')
for lab, c, w in (('21 February 2025', 2460727.83, 1.3), ('published date, February 2025', 2460730.32, .4), ('18 December 2026', 2461392.58, .3), ('23 December, published date', 2461397.67, .3), ('25 to 27 December', 2461400.7, 1.2)):
    for i in np.where(np.abs(t-c) < w)[0]: print('   %-30s %s UT camera %s, %d images%s: %+.3f +- %.3f' % (lab, utc(t[i]), cam[i], n[i], ', flagged' if flag[i] else '', r[i], e[i]))
P = np.arange(655, 680.001, .01); A = np.arange(.035, .0701, .0025); T3 = 2460000+np.array([62.966, 62.98, 63., 63.01, 63.02]); L = lambda x, s: np.log(.97*np.exp(-.5*(x/s)**2)/s+.03*np.exp(-.5*(x/.07)**2)/.07)
def like(t, r, s, ks):
    out = np.zeros((len(T3), len(P)))
    for i, c0 in enumerate(T3):
        for k in ks:
            c = c0+k*P; m = (t > c.min()-.6) & (t < c.max()+.6)
            if not m.any(): continue
            Z = S(t[m][None]-c[:, None]); z = L(r[m], s[m]); l = np.array([(L(r[m]-x*Z, s[m])-z).sum(1) for x in A]); out[i] += np.log(np.exp(l-l.max(0)).mean(0))+l.max(0)
    return out
old = t < 2461380; LG = like(tg, rg, np.full(len(tg), .005), (-5, -4, -3, -2)); LA = like(t[old], r[old], e[old], (-3, -2, -1, 1)); LD = like(t[~old], r[~old], e[~old], (2,)); post = {}
for lab, l in (('ASAS-SN and TESS', LA), ('with Gaia', LG+LA), ('with December 2026', LG+LA+LD)):
    q = np.log(np.exp(l-l.max()).mean(0)); c = np.cumsum(np.exp(q-q.max())); c /= c[-1]; post[lab] = [P[np.searchsorted(c, x)] for x in (.0013, .5, .9987)]; print('outer period, %-20s %.2f, 99.7%% range %.2f to %.2f' % (lab, post[lab][1], post[lab][0], post[lab][2]))
def out3(ks, u):
    p = np.arange(664, 670.5, .01); c = np.full(len(p), np.inf)
    for c0 in (2460062.966, 2460063., 2460063.02): c = np.minimum(c, sum((((r[u]-.05*Z)**2-r[u]**2)/e[u]**2).sum(1) for k in ks for Z in [S(t[u][None]-(c0+k*p)[:, None])]))
    b = np.diff(np.r_[False, c > 9, False].astype(int)); return ', '.join('%.2f to %.2f' % (p[i], p[m-1]) for i, m in zip(np.where(b == 1)[0], np.where(b == -1)[0]))
print('periods ruled out at 3 sigma for a 0.05 mag dip, February 2025 only:', out3((1,), old & (t > 2460700))); print('   every line-up, December 2026 included:', out3((-3, -2, -1, 1, 2), np.ones(len(t), bool)))
ok = ~flag; k = np.floor((t-.2)*2).astype(int); half = [np.where(ok & (k == q))[0] for q in np.unique(k[ok])]; half = [i for i in half if len(set(cam[i])) > 1]; print('half-days with two or more cameras: %d; every camera over 0.03 mag faint: %s; bright: %s' % (len(half), [utc(t[i].mean())[:10] for i in half if r[i].min() > .03], [utc(t[i].mean())[:10] for i in half if r[i].max() < -.03]))
i = np.argmin(np.abs(t-2461392.593)); w = ok & (cam == cam[i]) & (n >= 3) & (np.min([np.abs(t-c) for c in (2460063, 2460727.83, 2461392.58)], 0) > .6); print('18 December: %+.3f. Of %d other clean visits of camera %s (scatter %.3f), low enough to hide a dip of 0.055 / 0.050 / 0.045: %s' % (r[i], w.sum(), cam[i], mad(r[w]), ' / '.join(str((r[w] <= r[i]-x).sum()) for x in (.055, .05, .045))))
o = np.where(ok & old)[0]; t0, r0, w0 = t[o], np.clip(r[o], -.08, .08), 1/e[o]**2
def gain(c0):
    num, den = np.zeros(len(P)), np.zeros(len(P))
    for k in (-3, -2, -1, 1): c = c0+k*P; i, j = np.searchsorted(t0, [c.min()-.6, c.max()+.6]); Z = S(t0[i:j][None]-c[:, None]); num += (Z*(r0*w0)[i:j]).sum(1); den += (Z*Z*w0[i:j]).sum(1)
    return np.where((den > 400) & (num > 0), num**2/np.maximum(den, 1e-9), 0).max()
R = np.array([gain(2460063+x) for x in np.random.default_rng(11).uniform(15, 650, 3000)]); print('ASAS-SN alone: chi-square gain %.1f; highest of 3,000 random orbit phases %.1f' % (gain(2460063.), R.max()))
