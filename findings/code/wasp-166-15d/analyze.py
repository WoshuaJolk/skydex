#!/usr/bin/env python3
"""WASP-166 (TIC 408310006): a transit candidate every 15.16 days. Rebuilds the numbers in the report from public data.

Downloads the TESS 2-minute light curves (SPOC; sectors 8, 35, 62, 89, 99) from the public MAST bucket and reads
cheops_visit.csv (CHEOPS visit CH_PR149001_TG000507, official DRP light curve, public) from this folder.
Needs numpy and astropy.   usage: python3 analyze.py [--search] [--data FOLDER]
--search adds the blind period search, on the real light curve and on the same light curve upside down (1-2 minutes)."""
import argparse, csv, json, os, re, urllib.request
import numpy as np
from astropy.io import fits

HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser(); ap.add_argument('--search', action='store_true'); ap.add_argument('--data', default=os.path.join(HERE, 'data')); arg = ap.parse_args()
MAST, TIC, SECTORS = 'https://stpubdata.s3.us-east-1.amazonaws.com/', '0000000408310006', (8, 35, 62, 89, 99)
PB, TB = 5.4435397, 1518.970              # known planet WASP-166 b: period (d), a mid-time (BJD_TDB - 2457000)
PO, TO = 27.0169, 1540.025                # K. Olsen's candidate (doi:10.5281/zenodo.23453160)
RED = 49 / 30                             # TESS noise on the time scale of the dip, relative to white noise (random-clock test below)
RSTAR, ASTAR, U_TESS, U_CHEOPS = (1.22, 0.06), (22.4, 1.2), (0.24, 0.30), (0.36, 0.28)      # star: Hellier et al. 2019; a/R* at 15.16 d from its density
def say(*x): print(*x, flush=True)
near = lambda t, P, T: (t - T + P / 2) % P - P / 2
mad = lambda x: 1.4826 * np.median(np.abs(x - np.median(x)))

def tess(sector):
    """One sector: 10-minute means of good PDCSAP data, without planet b, Olsen's candidate and the first 18 h after every pause."""
    os.makedirs(arg.data, exist_ok=True); p = 'tess/public/tid/s%04d/%s/%s/%s/%s/' % (sector, TIC[:4], TIC[4:8], TIC[8:12], TIC[12:])
    old = [f for f in os.listdir(arg.data) if '-s%04d-' % sector in f and f.endswith('-s_lc.fits')]
    if not old:
        page = urllib.request.urlopen(MAST + '?list-type=2&prefix=' + p, timeout=60).read().decode()
        key = [k for k in re.findall(r'<Key>(.*?)</Key>', page) if k.endswith('-s_lc.fits')][0]; old = [os.path.basename(key)]
        blob = urllib.request.urlopen(MAST + key, timeout=120).read(); open(os.path.join(arg.data, old[0]), 'wb').write(blob)
    d = fits.open(os.path.join(arg.data, old[0]))[1].data; ok = (d['QUALITY'] == 0) & np.isfinite(d['PDCSAP_FLUX'])
    t, f = d['TIME'][ok].astype(float), d['PDCSAP_FLUX'][ok].astype(float)
    _, i = np.unique(np.floor(t * 144), return_inverse=True); n = np.bincount(i); t, f = np.bincount(i, t) / n, np.bincount(i, f) / n / np.median(f)
    starts = np.r_[t[0], t[1:][np.diff(t) > 0.5]]; ok = (np.abs(near(t, PB, TB)) > 0.095) & (np.abs(near(t, PO, TO)) > 0.14)
    for s in starts: ok &= (t < s) | (t > s + 0.75)
    return t[ok], f[ok]

def flatten(t, f, clock=None):
    """Divide by a running median over 1.2 d; with a clock given, the dips themselves are left out of the median."""
    for _ in range(4):
        out = np.ones(len(t), bool) if clock is None else np.abs(near(t, *clock)) > 0.05
        g = np.array([np.median(f[(np.abs(t - x) < 0.6) & out]) for x in t]); r = f / g - 1; s = mad(r); ok = r < 3.5 * s
        if ok.all(): break
        t, f = t[ok], f[ok]
    return t, r, np.full(len(t), s)

DX, DY = [np.outer(np.sqrt((np.arange(10) + .5) / 10), h(2 * np.pi * (np.arange(20) + .5) / 20)).ravel() for h in (np.cos, np.sin)]      # points spread evenly over a disc
def dip(z, k, u, lo=0.):
    """Share of the starlight hidden by a disc of radius k (star = 1) at distance z >= lo from the centre; quadratic limb darkening."""
    x, y = k * DX, k * DY; grid = np.linspace(lo, 1 + k, 80); m2 = 1 - (grid[:, None] + x)**2 - y**2; m = np.sqrt(np.clip(m2, 0, None)); light = np.where(m2 > 0, 1 - u[0] * (1 - m) - u[1] * (1 - m)**2, 0).mean(1)
    return np.interp(z, grid, k * k * light / (1 - u[0] / 3 - u[1] / 6), right=0.)

def model(t, k, b, a, P, T, u, width):
    q = 2 * np.pi * near(t[:, None] + (np.arange(5) - 2) / 5 * width, P, T) / P              # five moments within each exposure
    return dip(np.sqrt((a * np.sin(q))**2 + (b * np.cos(q))**2), k, u, min(b, 1.) * .98).mean(1)

box = lambda q, a=0.975 / 24, b=0.58 / 24: np.clip((a - np.abs(q)) / (a - b), 0, 1)        # simple dip shape: 1.95 h in all, flat for 1.16 h
RAW = [tess(s) for s in SECTORS]; BLIND = [np.concatenate(x) for x in zip(*[flatten(*r) for r in RAW])]

def ephemeris(t, y, e):
    """Clock of the dips from TESS alone; errors include red noise."""
    P = np.arange(15.1573, 15.1653, 2e-5); T = np.arange(2995.654, 2995.755, 0.001); gain = np.zeros((len(P), len(T)))
    for i, p in enumerate(P):
        q = near(t, p, 2995.704); m = np.abs(q) < 0.11; M = box(q[m][None] - (T - 2995.704)[:, None]); w = 1 / e[m]**2; gain[i] = np.clip(-(M * w) @ y[m], 0, None)**2 / (M**2 * w).sum(1)
    w = np.exp((gain - gain.max()) / 2 / RED**2); w /= w.sum(); mean = lambda x: ((w * x).sum(), np.sqrt((w * (x - (w * x).sum())**2).sum()))
    return gain.max()**.5, mean(P[:, None] + 0 * T), mean(T[None] + 0 * P[:, None]), mean(T[None] + 73 * P[:, None])

def depth(t, y, e, P, T, half=0.9 / 24):
    m = np.abs(near(t, P, T)) < half; w = 1 / e[m]**2; return -(w * y[m]).sum() / w.sum() * 1e6, w.sum()**-.5 * 1e6, m.sum()

if arg.search:
    from astropy.timeseries import BoxLeastSquares
    t, y, e = BLIND; P = 1 / np.arange(1 / 40, 1 / 6, 0.07 / 25 / np.ptp(t) * 0.9)
    for name, s in (('real', 1), ('upside down', -1)):
        r = BoxLeastSquares(t, s * y, e).power(P, [0.06, 0.08, 0.10], objective='snr', oversample=4); i = np.argmax(r.depth_snr); say('blind search, 6-40 d, %-11s: strongest period %.4f d at %.1f sigma (white noise)' % (name, P[i], r.depth_snr[i]))

snr, (P1, eP1), (T1, eT1), (TC, eTC) = ephemeris(*BLIND); say('TESS alone: P = %.5f +- %.5f d, %.1f sigma (%.1f with red noise); predicted for CHEOPS: BJD_TDB 2461102.%04d +- %.0f min' % (P1, eP1, snr, snr / RED, round((TC - 4102) * 1e4), eTC * 1440))
SEC = [flatten(*r, clock=(P1, T1)) for r in RAW]; t, y, e = [np.concatenate(x) for x in zip(*SEC)]
rng = np.random.default_rng(1); c = [depth(t, y, e, P1, T1 + s)[0] for s in rng.uniform(0.1, P1 - 0.1, 3000)]; say('random clocks with the same period: spread %.0f ppm (white noise %.0f), highest %.0f' % (np.std(c), depth(t, y, e, P1, T1)[1], max(c)))

# ---- CHEOPS: official light curve; roll angle, background, position and a slow curve are fitted together with the dip
C = np.genfromtxt(os.path.join(HERE, 'cheops_visit.csv'), delimiter=',', names=True); z = lambda x: (x - x.mean()) / x.std()
def terms(C):
    ct = C['bjd_tdb'] - 2457000; return ct, C['flux'] / np.median(C['flux']) - 1, np.column_stack([np.ones(len(ct)), z(ct), z(ct)**2] + [h(k * np.radians(C['roll_deg'])) for k in (1, 2, 3) for h in (np.sin, np.cos)] + [z(C[n]) for n in ('background', 'x', 'y', 'contamination')])
ct, cf, H = terms(C); r = cf - H @ np.linalg.lstsq(H, cf, rcond=None)[0]
for _ in range(3): ok = np.abs(r - np.median(r)) < 5 * mad(r); r = cf - H @ np.linalg.lstsq(H[ok], cf[ok], rcond=None)[0]      # cosmic-ray hits out (more than 5 sigma from a fit without any dip)
say('CHEOPS: %d of %d points used' % (ok.sum(), len(ok))); C = C[ok]; ct, cf, H = terms(C)
def cheops(t0, full=False):
    D = np.column_stack([H, -box(ct - t0)]) if t0 else H; A = D / C['flux_err'][:, None]; co = np.linalg.lstsq(A, cf / C['flux_err'], rcond=None)[0]; r = cf - D @ co; s2 = max(1, ((r / C['flux_err'])**2).sum() / (len(ct) - D.shape[1]))
    return (co, r, s2) if full else (co[-1] * 1e6, np.linalg.pinv(A.T @ A)[-1, -1]**.5 * s2**.5 * 1e6)
at = cheops(TC); scan = np.arange(ct[0] + .05, ct[-1] - .05, .002); S = np.array([cheops(x) for x in scan]); i = np.argmax(S[:, 0] / S[:, 1])
say('CHEOPS at the predicted moment: %.0f +- %.0f ppm; deepest dip of the visit: %.0f +- %.0f ppm, %+.0f min from the prediction' % (*at, *S[i], (scan[i] - TC) * 1440))

# ---- both telescopes together: shape and clock
TW, YW, EW, NW = [], [], [], []
for (tt, yy, ee) in SEC:
    for n in np.unique(np.round((tt - T1) / P1)):
        q = tt - T1 - n * P1; m = np.abs(q) < 5 / 24
        if (np.abs(q) < 0.03).sum() > 5: TW.append(tt[m]); YW.append(yy[m]); EW.append(ee[m] * RED); NW.append(np.full(m.sum(), n))
TW, YW, EW, NW = map(np.concatenate, (TW, YW, EW, NW)); each = (NW[:, None] == np.unique(NW)); UW = np.linalg.qr(np.column_stack([each, each * (TW - T1 - NW * P1)[:, None]]) / EW[:, None])[0]      # own level and slope for every transit
cs = C['flux_err'] * cheops(scan[i], True)[2]**.5 * 1.15; CU = np.linalg.qr(H / cs[:, None])[0]
def misfit(p):
    k, b, a, P, T = p; r = (YW + model(TW, k, b, a, P, T, U_TESS, 10 / 1440)) / EW; c = (cf + model(ct, k, b, a, P, T, U_CHEOPS, 1 / 1440)) / cs
    return ((a - ASTAR[0]) / ASTAR[1])**2 + r @ r - ((UW.T @ r)**2).sum() + c @ c - ((CU.T @ c)**2).sum()
def chain(seed, n=8000):
    g = np.random.default_rng(seed); p = np.array([.0235, .94 - .03 * g.random(), 22.4, P1, T1 + 0.0]); s = np.array([.0012, .015, 1.0, 2e-5, 2e-3]) * .45; x = misfit(p); out = []; cov = np.diag(s**2)
    for i in range(n):
        if i in (1500, 3000): cov = np.cov(np.array(out[i // 3:]).T) * 1.1 + np.diag((s * .02)**2)
        q = g.multivariate_normal(p, cov)
        if 0 < q[0] < .2 and 0 <= q[1] < 1 + q[0]:
            v = misfit(q)
            if np.log(g.random()) < (x - v) / 2: p, x = q, v
        out.append(p)
    return np.array(out[3000:])
chains = [chain(s) for s in range(4)]; M = np.concatenate(chains); G = [np.sqrt(np.var([c[:, j].mean() for c in chains], ddof=1) / np.mean([c[:, j].var() for c in chains]) + 1) for j in range(5)]
k, b, a, P, T = M.T; T3 = T + 73 * P; rp = k * np.random.default_rng(2).normal(*RSTAR, len(k)) * 109.08; dur = P / np.pi * 24 * np.arcsin(np.sqrt(np.clip((1 + k)**2 - b**2, 0, None)) / a / np.sin(np.arccos(b / a))); mid = np.median(M, 0); show = lambda x: '%.5g +- %.2g' % (np.median(x), (np.percentile(x, 84.1) - np.percentile(x, 15.9)) / 2)
best = misfit(mid); none = misfit([1e-6, .5, 22.4, P1, T1]); res = dict(period_d='%.5f +- %.5f' % (np.median(P), P.std()), mid_time_bjd_tdb='%.4f +- %.4f' % (np.median(T3) + 2457000, T3.std()), rp_over_rstar=show(k), radius_earth=show(rp), impact=show(b), inclination_deg=show(np.degrees(np.arccos(b / a))), duration_h=show(dur), a_over_rstar=show(a),
    centre_depth_ppm='%.0f' % (dip(mid[1], mid[0], U_TESS) * 1e6), chi2_gain='%.0f' % (none - best), chain_agreement='%.3f' % max(G)); say(json.dumps(res, indent=1))

# ---- single dips and simple counter-checks
P, T = mid[3], mid[4]; rows = [['telescope', 'sector_or_visit', 'transit_number', 'predicted_mid_bjd_tdb', 'mean_depth_ppm', 'error_ppm']]
for s, (tt, yy, ee) in zip(SECTORS, SEC):
    for n in np.unique(np.round((tt - T) / P)):
        m = np.abs(tt - T - n * P) < 0.2; d = depth(tt[m], yy[m], ee[m] * RED, P, T) if m.any() else (0, 0, 0)
        if d[2] > 5: rows.append(['TESS', 'S%d' % s, '%d' % (n - 73), '%.4f' % (T + n * P + 2457000), '%.0f' % d[0], '%.0f' % d[1]])
rows.append(['CHEOPS', 'PR149001_TG000507', '0', '%.4f' % (T + 73 * P + 2457000), '%.0f' % cheops(T + 73 * P)[0], '%.0f' % cheops(T + 73 * P)[1]]); csv.writer(open(os.path.join(HERE, 'transits.csv'), 'w', newline='')).writerows(rows); [say('  ', *r) for r in rows]
D = np.array([[float(r[4]), float(r[5]), int(r[2])] for r in rows[1:-1]]); mean = lambda d: (np.average(d[:, 0], weights=d[:, 1]**-2.), (d[:, 1]**-2.).sum()**-.5); say('mean TESS depth %.0f +- %.0f ppm; odd %.0f +- %.0f, even %.0f +- %.0f' % (*mean(D), *mean(D[D[:, 2] % 2 == 1]), *mean(D[D[:, 2] % 2 == 0])))
for name, p, o in (('half an orbit later', P, P / 2), ('one third later', P, P / 3), ('two thirds later', P, 2 * P / 3)): d = depth(t, y, e * RED, p, T + o); say('   %s: %.0f +- %.0f ppm' % (name, d[0], d[1]))

# ---- star's speeds: nightly means of public HARPS data outside planet b's transits; both orbits circular, phases fixed by the transits
V = np.genfromtxt(os.path.join(HERE, 'harps_nightly.csv'), delimiter=',', names=True); tv = V['bjd_tdb'] - 2457000; up = V['bjd_tdb'] > 2457173
A = np.column_stack([c for c in (up, ~up) if c.any()] + [-np.sin(2 * np.pi * near(tv, PB, TB) / PB), -np.sin(2 * np.pi * near(tv, P, T) / P)]).astype(float); jit = 0.
while True:
    w = 1 / (V['error_ms']**2 + jit**2); cov = np.linalg.inv(A.T @ (A * w[:, None])); K = cov @ A.T @ (w * V['velocity_ms']); chi = (w * (V['velocity_ms'] - A @ K)**2).sum()
    if chi <= len(tv) - A.shape[1] - 1: break
    jit += .02
eK = np.sqrt(np.diag(cov)); m = 28.4329 * 1.19**(-2 / 3) * (P / 365.25)**(-1 / 3) / 317.83; say('HARPS, %d nights: K(b) = %.2f +- %.2f m/s, K(15.16 d) = %.2f +- %.2f m/s = %.0f +- %.0f Earth masses, 3-sigma limit %.0f; extra noise %.1f m/s' % (len(tv), K[-2], eK[-2], K[-1], eK[-1], K[-1] / m, eK[-1] / m, (max(K[-1], 0) + 3 * eK[-1]) / m, jit))

# ---- folded light curves for the figure
co, r, s2 = cheops(T + 73 * P, True); cd = cf - H @ co[:-1]; q = near(t, P, T) * 24; qc = (ct - T - 73 * P) * 24; fold = [['series', 'hours_from_mid_transit', 'relative_flux', 'error']]
for name, x, v, w, step in (('TESS', q, y, e, .25), ('CHEOPS', qc, cd, C['flux_err'], .25)):
    for lo in np.arange(-6, 6, step):
        m = (x >= lo) & (x < lo + step)
        if m.sum() > 2: fold.append([name, '%.3f' % x[m].mean(), '%.6f' % (1 + np.average(v[m], weights=w[m]**-2)), '%.6f' % ((w[m]**-2).sum()**-.5)])
for x in np.arange(-6, 6.01, .1): fold.append(['model', '%.2f' % x, '%.6f' % (1 - model(np.array([T + x / 24]), *mid[:3], P, T, U_TESS, 0)[0]), '']) if abs(x) < 2.05 or abs(x * 2 % 1) < .01 else None
csv.writer(open(os.path.join(HERE, 'folded_light_curves.csv'), 'w', newline='')).writerows(fold); json.dump(res, open(os.path.join(HERE, 'results.json'), 'w'), indent=1)
