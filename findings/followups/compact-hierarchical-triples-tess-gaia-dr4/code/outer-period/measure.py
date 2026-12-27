"""Recomputes the numbers on the page from the tables in this folder: python measure.py  (numpy only, a few minutes)
Tables: gaia_transits.csv, gaia_neighbours.csv, tess_dip.csv, asassn_visits.csv. 'faint' is positive when the star is fainter than usual."""
import csv, numpy as np
from datetime import datetime, timedelta
from orbit import delay, P_IN, T_PAIR
rsd = lambda x: 1.4826*np.median(np.abs(x-np.median(x)))
col = lambda f: {k: np.array([r[k] for r in csv.DictReader(open(f))]) for k in next(csv.reader(open(f)))}
utc = lambda b: (datetime(2000, 1, 1, 12)+timedelta(days=b-2451545.0-69.184/86400)).strftime('%Y-%m-%d %H:%M')  # still at the Sun's barycentre
T3 = 2460063.0; PUB = 667.354; T3_PUB = 2460062.966      # dip in TESS (ours), period and dip time published by Doos 2026

print('1. TESS, 28 April 2023')
d = col('tess_dip.csv'); t, f = d['bjd_tdb'].astype(float), d['relative_flux'].astype(float); b = np.arange(T3-.6, T3+.6, 1/24)
q = np.abs(t-T3); f = f-np.median(f[(q > .55) & (q < 1.2)])          # local level just outside the dip
h = np.array([f[(t >= a) & (t < a+1/24)].mean() for a in b]); c = b+1/48; depth = -np.sort(h)[:5].mean(); half = c[h < -depth/2]
print('   depth %.4f; below half depth from %.3f to %.3f, %.1f h; middle %.3f' % (depth, half[0]-1/48, half[-1]+1/48, (half[-1]-half[0])*24+1, (half[0]+half[-1])/2))
shape = lambda x: np.exp(-np.abs(x/.262)**2.6)       # smooth stand-in for the dip, 1 in the middle

print('2. Gaia, each transit predicted from the other 100 (wave of the pair, 4 harmonics, with the delay)')
g = col('gaia_transits.csv'); tg = g['bjd_tdb'].astype(float); ph = 2*np.pi*(tg-delay(tg)-T_PAIR)/P_IN
X = np.column_stack([np.ones(len(tg))]+[q(n*ph) for n in range(1, 5) for q in (np.cos, np.sin)]); res = {}
for band in ('g_mag', 'bp_mag', 'rp_mag'):
    y = np.array([float(x or 'nan') for x in g[band]]); fin = np.isfinite(y); y[~fin] = np.median(y[fin]); u = fin.copy()
    for _ in range(6): r = y-X@np.linalg.lstsq(X[u], y[u], rcond=None)[0]; u = fin & (np.abs(r) < 4*rsd(r[u]))
    out = np.zeros(len(y))
    for i in range(len(y)): v = u.copy(); v[i] = False; out[i] = y[i]-X[i]@np.linalg.lstsq(X[v], y[v], rcond=None)[0]
    out[~fin] = 0; res[band] = out; o = np.argsort(out)[::-1]; print('   %-6s scatter %.4f; faintest: BJD %.3f %+.4f; next %+.4f; brightest %+.4f' % (band, rsd(out), tg[o[0]], out[o[0]], out[o[1]], out[o[-1]]))
rg = res['g_mag']; tG = tg[rg.argmax()]; print('   faint transit at', utc(tG), 'UT; period if it is four orbits before the TESS dip: %.3f d' % ((T3-tG)/4))
h = col('gaia_neighbours.csv')
for b in ('g_offset', 'bp_offset', 'rp_offset'): v = np.array([float(x or 'nan') for x in h[b]]); v = v[np.isfinite(v)]; print('   neighbour stars in the same scan, %-9s: %d stars, median %+.4f, largest %.4f' % (b, len(v), np.median(v), np.abs(v).max()))

print('3. ASAS-SN visits')
a = col('asassn_visits.csv'); ta, ra, ea = (a[k].astype(float) for k in ('bjd_tdb', 'fainter_mag', 'err_mag')); n = a['images'].astype(int); fl = a['flagged'].astype(int); band = a['band']; cam = a['camera']
def show(label, T, w):
    print('  ', label)
    for i in np.where((np.abs(ta-T) < w) & (n >= 2))[0]: print('      %.4f (%s UT) camera %s, %d images%s: faint by %+.3f +- %.3f' % (ta[i], utc(ta[i]), cam[i], n[i], ', flagged' if fl[i] else '', ra[i], ea[i]))
show('21 February 2025 and the nights around it', 2460727.83, 1.3); show('date from the published period, Feb 2025', T3_PUB+PUB, .3)
show('18 December 2026', 2461392.58, .3); show('23 December 2026, published date', 2461397.67, .3); show('25 and 26 December 2026, the other published date is BJD 2461400.62', 2461400.2, .8)
ok = (fl == 0) & (n >= 2); k = np.floor((ta-.2)*2).astype(int); half_days = [np.where(ok & (k == q))[0] for q in np.unique(k[ok])]
multi = [i for i in half_days if len(set(cam[i])) > 1]; faint = [i for i in multi if ra[i].min() > .03]; bright = [i for i in multi if ra[i].max() < -.03]
print('   half-days with clean images from two or more cameras: %d; every camera faint by more than 0.03: %d %s; every camera bright by more than 0.03: %d' % (len(multi), len(faint), [utc(ta[i].mean())[:10] for i in faint], len(bright)))
nd = a['images_default'].astype(int); rd = np.array([float(x or 'nan') for x in a['fainter_default']]); okd = nd >= 2; md = [i for i in (np.where(okd & (k == q))[0] for q in np.unique(k[okd])) if len(set(cam[i])) > 1]; fd = [i for i in md if rd[i].min() > .03]
print('   same, only images that pass the default mask of ASAS-SN: %d half-days; every camera faint by more than 0.03: %d %s, by %s' % (len(md), len(fd), [utc(ta[i].mean())[:10] for i in fd], [rd[i].tolist() for i in fd]))
j = np.argmin(np.abs(ta-2461392.593)); far = np.min([np.abs(ta-c) for c in (T3, 2460727.83, 2461392.58)], 0) > .6; v = ok & far & (cam == cam[j]) & (n >= 3)
for lab, w in (('all', v), ('those with an error over 0.016', v & (ea > .016))):
    print('   18 December against other clean visits of camera %s with 3 or more images, %s: %d visits, scatter %.4f; low enough to turn a dip of 0.055 / 0.050 / 0.045 into %.3f: %s; high enough without a dip: %d' % (cam[j], lab, w.sum(), rsd(ra[w]), ra[j], ' / '.join(str((ra[w] <= ra[j]-x).sum()) for x in (.055, .05, .045)), (ra[w] >= ra[j]).sum()))

print('4. Outer period: the dip placed at T3 + k P, T3 between 2460062.97 and 2460063.02, any depth from 0.035 to 0.07 mag')
P = np.arange(655, 680.001, .01); A = np.arange(.035, .0701, .0025); L = lambda r, s: np.log(.98*np.exp(-.5*(r/s)**2)/s+.02*np.exp(-.5*(r/.06)**2)/.06)
def like(t, r, s, ks, T3s=np.linspace(2460062.97, 2460063.02, 6)):
    out = np.zeros((len(T3s), len(P)))
    for i, T in enumerate(T3s):
        for k in ks:
            c = T+(k-3)*P; m = (t > c.min()-.7) & (t < c.max()+.7)
            if not m.any(): continue
            S = shape(t[m][None]-c[:, None]); b0 = L(r[m], s[m]); l = np.array([(L(r[m]-q*S, s[m])-b0).sum(1) for q in A]); out[i] += np.log(np.exp(l-l.max(0)).mean(0))+l.max(0)
    return out
u = n >= 2; s = np.hypot(ea, 0); old = u & (ta < 2461380); new = u & (ta >= 2461380)
G = like(tg, rg, np.full(len(tg), .005), (-2, -1, 0, 1)); S4 = like(ta[old], ra[old], s[old], (0, 1, 2, 4)); S5 = like(ta[new], ra[new], s[new], (5,)); post = {}
for lab, l in (('Gaia', G), ('ASAS-SN to Nov 2026', S4), ('ASAS-SN Dec 2026', S5), ('all but Dec 2026', G+S4), ('all', G+S4+S5)):
    q = np.log(np.exp(l-l.max()).mean(0))+l.max(); p = np.exp(q-q.max()); c = np.cumsum(p)/p.sum(); post[lab] = [P[np.searchsorted(c, x)] for x in (.0013, .16, .5, .84, .9987)]
    print('   %-20s ln-likelihood at 664.79: %+.1f, %.3f: %+.1f, 668.20: %+.1f, 668.83: %+.1f; period %s' % (lab, *(z for x in (664.79, PUB) for z in ((q[np.argmin(np.abs(P-x))],) if x == 664.79 else (x, q[np.argmin(np.abs(P-x))]))), q[np.argmin(np.abs(P-668.2))], q[np.argmin(np.abs(P-668.83))], ' '.join('%.2f' % x for x in post[lab])))

q = G+S4; w = np.exp(q-q.max()); T3s = np.linspace(2460062.97, 2460063.02, 6); x = ta[j]-(T3s[:, None]+2*P); S = shape(x); w /= w.sum()
print('   18 December visit, period from the earlier dips: %.0f%% of the probability has the visit where the dip is over 90%% of its full depth, %.0f%% where it is under half; mean %.2f of full depth' % (100*w[S > .9].sum(), 100*w[S < .5].sum(), (w*S).sum()))
def excluded(ks, T, lo=664., hi=670.5):                # periods for which a 0.05 mag dip at T + (k-3) P is out by 3 sigma (chi-square 9); T: least favourable of the three
    p = np.arange(lo, hi, .01); c = np.full(len(p), np.inf)
    for t3 in T: c = np.minimum(c, sum((((ra[u]-.05*S)**2-ra[u]**2)/ea[u]**2).sum(1) for k in ks for S in [shape(ta[u][None]-(t3+(k-3)*p)[:, None])]))
    b = np.r_[False, c > 9, False].astype(int); e = np.diff(b); return '(chi-square at 667.35: %.0f, 667.10: %.0f, 667.90: %.0f, 668.20: %.0f) ' % tuple(c[np.argmin(np.abs(p-x))] for x in (667.35, 667.1, 667.9, 668.2))+ ', '.join('%.2f to %.2f' % (p[i], p[f-1]) for i, f in zip(np.where(e == 1)[0], np.where(e == -1)[0]))
print('   periods between 664 and 670.5 d ruled out at 3 sigma for a 0.05 mag dip, February 2025 visits only:', excluded((4,), (2460062.966, 2460063.0, 2460063.02)))
print('   the same with the line-ups of 2017, 2019, 2021 and 2025:', excluded((0, 1, 2, 4), (2460062.966, 2460063.0, 2460063.02)))
print('   the same with December 2026 as well:', excluded((0, 1, 2, 4, 5), (2460062.966, 2460063.0, 2460063.02)))

print('5. ASAS-SN alone before December 2026, against 3,000 random orbit phases (residuals cut at 0.08 mag)')
o = np.where(ok & (ta < 2461380))[0]; o = o[np.argsort(ta[o])]; t0, r0, w0 = ta[o], np.clip(ra[o], -.08, .08), 1/ea[o]**2
def gain(T):
    num = np.zeros(len(P)); den = np.zeros(len(P))
    for k in (0, 1, 2, 4):
        c = T+(k-3)*P; i, j = np.searchsorted(t0, [c.min()-.8, c.max()+.8]); S = shape(t0[i:j][None]-c[:, None]); num += (S*(r0*w0)[i:j]).sum(1); den += (S**2*w0[i:j]).sum(1)
    return np.where((den > 400) & (num > 0), num**2/np.maximum(den, 1e-9), 0)
D = gain(T3); rng = np.random.default_rng(3); R = np.array([gain(T3+rng.uniform(15, 650)).max() for _ in range(3000)])
print('   real phase: chi-square gain %.1f at %.2f d; random phases: median %.1f, 99%% %.1f, highest %.1f; as high as the real one: %d' % (D.max(), P[D.argmax()], np.median(R), np.percentile(R, 99), R.max(), (R >= D.max()).sum()))

print('   Gaia alone: how many random orbit phases let the faint visit fit a period of 655 to 680 d as well')
i0 = rg.argmax(); hit = lambda T: (np.concatenate([shape(tG-T-m*P) for m in range(-6, 3) if m]) > .5).any(); print('   %.1f%% of 5,000' % (100*np.mean([hit(T3-x) for x in rng.uniform(0, 664.79, 5000)])))
lo, hi = post['ASAS-SN to Nov 2026'][0], post['ASAS-SN to Nov 2026'][4]; win = [(T3+m*hi-.22, T3+m*lo+.22) for m in range(-5, 0)]
print('   ASAS-SN alone: period %.2f to %.2f d (99.7%%), so the line-up of January 2016 falls between %s and %s' % (lo, hi, utc(T3-4*hi), utc(T3-4*lo)))
print('   Gaia visits on any line-up of such a period (half depth or more): %d of %d, at BJD %s' % (sum(((tg > a) & (tg < b)).sum() for a, b in win), len(tg), [round(float(x), 3) for a, b in win for x in tg[(tg > a) & (tg < b)]]))
print('   a faint visit at an unrelated time would fall on such a line-up in %.2f%% of cases' % (100*sum(b-a for a, b in win if a > tg.min() and b < tg.max())/(tg.max()-tg.min())))

print('6. Next eclipses for the period from "all" (lowest, middle, highest of the 99.7% range)')
for k in (5, 6, 7): print('   ', ' | '.join(utc(T3+(k-3)*post['all'][i]) for i in (0, 2, 4)), 'UT; published period:', utc(T3_PUB+(k-3)*PUB))
