"""Repeat the transit fits of Rowe et al. 2014 (ApJ 784, 45) on Kepler light curves with right (TDB) time stamps.

The recipe follows the paper: long-cadence SAP flux, cadences without quality flag, every point divided by a cubic
polynomial fitted to the data within one day on the same gap-free stretch (cadences within one transit duration of any
transit centre are left out of the polynomial), the other planets of the star removed, then one fit with a free epoch,
period, depth, duration and zero point. The fit is repeated for several spans of quarters, so that the result can be
compared with every table made by the same program (Q1-Q8, Q1-Q10, Q1-Q12, Q1-Q16).

Quality bits 18 and higher (rolling band, thruster firing) did not exist when the tables were made and are ignored.

Usage: python3 refit_like_rowe.py KOI_TABLE LIGHT_CURVE_DIR LIST OUT PART NPARTS [CACHE_DIR]
  KOI_TABLE        DR25 KOI table of the NASA Exoplanet Archive (csv)
  LIGHT_CURVE_DIR  holds <9-digit kepid>/*_llc.fits from MAST (Data Release 25)
  CACHE_DIR        optional: light curves are kept here as <kepid>.npy and read from here next time
  LIST             csv with column koi: the objects to fit
  OUT              csv written; T0 is BJD-2454833 (TDB) at the DR25 epoch, with period, covariance and errors
"""
import glob, math, os, sys
import numpy as np, numba as nb, pandas as pd, batman
from astropy.io import fits

EXPOSURE = 0.0204336                       # long cadence, days
SPANS = {'8': 8, '10': 10, '12': 12, '17': 17}
OLD_FLAGS = 2**17 - 1
ROW = [('t', 'f8'), ('sap', 'f4'), ('pdc', 'f4'), ('ql', 'i4'), ('q', 'i2')]


def read_star(folder, cache):
    """Time, flux (quarter median = 1) and quarter of all unflagged cadences; Q0 is not used, as in the papers."""
    kept = os.path.join(cache, str(int(os.path.basename(folder))) + '.npy') if cache else ''
    if kept and os.path.exists(kept):
        z = np.load(kept)
    else:
        out = []
        for f in sorted(glob.glob(os.path.join(folder, '*_llc.fits'))):
            with fits.open(f, memmap=False) as h:
                q = h[0].header['QUARTER']
                assert h[1].header['TIMESYS'] == 'TDB' and h[1].header['BJDREFI'] == 2454833
                d = h[1].data; g = np.isfinite(d['TIME']) & np.isfinite(d['SAP_FLUX'])
                if q < 1 or g.sum() < 50: continue
                z = np.zeros(g.sum(), ROW); z['q'] = q
                for a, b in (('t', 'TIME'), ('sap', 'SAP_FLUX'), ('pdc', 'PDCSAP_FLUX'), ('ql', 'SAP_QUALITY')): z[a] = d[b][g]
                out.append(z)
        if not out: return None
        z = np.concatenate(out)
        if kept: np.save(kept, z)
    z = z[(z['ql'] & OLD_FLAGS) == 0]; z = z[np.argsort(z['t'], kind='stable')]; y = z['sap'].astype('f8')
    for q in np.unique(z['q']): y[z['q'] == q] /= np.median(y[z['q'] == q])
    return z['t'], y, z['q']


@nb.njit(cache=True)
def detrend(t, y, free, start, stop, half, edge):
    """Divide each point by a cubic fitted to the free points within `half` days on the same stretch."""
    n = len(t); r = np.full(n, np.nan)
    for i in range(n):
        lo, hi = start[i], stop[i]
        if t[i] - t[lo] < edge or t[hi - 1] - t[i] < edge:
            continue
        A = np.zeros((4, 4)); b = np.zeros(4); m = 0
        a = i
        while a > lo and t[i] - t[a - 1] <= half: a -= 1
        for j in range(a, hi):
            x = (t[j] - t[i]) / half
            if x > 1: break
            if not free[j]: continue
            m += 1; p = (1.0, x, x * x, x * x * x)
            for u in range(4):
                b[u] += p[u] * y[j]
                for v in range(4): A[u, v] += p[u] * p[v]
        if m < 12: continue
        for u in range(4): A[u, u] += 1e-9
        r[i] = y[i] / np.linalg.solve(A, b)[0] - 1
    return r


def template(P, ror, b, T14, teff):
    """Transit shape (depth 1, symmetric) averaged over the exposure, on a one-minute grid."""
    ror = float(np.clip(ror, .003, .3)); b = float(np.clip(b, 0, .97 if ror < .1 else 1 + ror / 2))
    s = math.sin(min(math.pi * T14 / P, 1.4)); a = max(math.sqrt(((1 + ror)**2 - b * b) / s**2 + b * b), 1.05 + ror)
    pm = batman.TransitParams(); pm.t0, pm.per, pm.rp, pm.a, pm.ecc, pm.w = 0, P, ror, a, 0, 90
    pm.inc = math.degrees(math.acos(min(b, a * .999) / a)); pm.limb_dark = 'quadratic'
    pm.u = [float(np.clip(.42 - (teff - 5700) * 1.3e-4, .2, .7)), float(np.clip(.25 + (teff - 5700) * .7e-4, .05, .35))]
    n = int(math.ceil((T14 * 1.6 + .06) * 1440)); x = np.arange(-n, n + 1) / 1440
    f = batman.TransitModel(pm, x, supersample_factor=11, exp_time=EXPOSURE).light_curve(pm) - 1
    f = (f + f[::-1]) / 2
    return x, f / -f.min(), -f.min()


def fit(t, r, k, sigma):
    """Least squares for epoch, period, depth, duration scale and zero point on the detrended light."""
    x0, s, d0 = template(k.P, k.ror, k.b, k.T14, k.teff); ds = np.gradient(s, x0)
    ph = (t - k.T0 + k.P / 2) % k.P - k.P / 2
    use = np.abs(ph) < min(2.0 * k.T14 + .06, k.P / 2)
    t, r = t[use], r[use]
    if len(t) < 10: return None
    n = np.round((t - k.T0) / k.P)
    if len(np.unique(n)) < 2: return None
    n0 = round(np.median(n)); p = np.array([k.T0 + n0 * k.P, k.P, k.depth, 0., 0.]); n = n - n0
    if k.fixed_period: free = np.array([0, 2, 3, 4])
    else: free = np.arange(5)
    ok = np.ones(len(t), bool); prior = np.array([0, 0, 0, 1 / .15**2, 0])
    for it in range(25):
        e = math.exp(-p[3]); x = t - p[0] - n * p[1]; y = x * e
        S = np.interp(y, x0, s, 0, 0); dS = np.interp(y, x0, ds, 0, 0)
        J = np.array([-p[2] * dS * e, -p[2] * dS * e * n, S, -p[2] * dS * y, np.ones(len(t))])
        q = r - p[2] * S - p[4]
        if it in (4, 8, 12): ok = np.abs(q) < 5 * max(sigma, 1.4826 * np.median(np.abs(q)))
        w = ok / sigma**2
        H = (J * w) @ J.T + np.diag(prior); g = (J * w) @ q - prior * p
        H, g = H[np.ix_(free, free)], g[free]; D = np.sqrt(np.maximum(np.diag(H), 1e-30))
        C = np.linalg.pinv(H / np.outer(D, D), rcond=1e-10) / np.outer(D, D); st = np.zeros(5); st[free] = C @ g
        lim = .2 * k.T14; st[0] = np.clip(st[0], -lim, lim); m = lim / max(np.abs(n).max(), 1); st[1] = np.clip(st[1], -m, m)
        st[3] = np.clip(st[3], -.1, .1); p = p + st; p[3] = np.clip(p[3], -.5, .5); p[2] = max(p[2], 1e-6)
        if it > 13 and abs(st[0]) < 1e-7: break
    intr = np.abs(x) < k.T14 / 2; N = len(np.unique(n[intr & ok]))
    if N < 2: return None
    full = np.zeros((5, 5)); full[np.ix_(free, free)] = C
    chi = np.sum(w * q**2) / max(ok.sum() - 5, 1)
    n25 = -n0
    v = full[0, 0] + 2 * n25 * full[0, 1] + n25**2 * full[1, 1]
    return dict(T0=p[0] + n25 * p[1], P=p[1], nc=n0, Tc=p[0], eTc=math.sqrt(full[0, 0]), eP=math.sqrt(full[1, 1]),
                covTP=full[0, 1], eT0=math.sqrt(max(v, 0)), depth=p[2], lnD=p[3], n=N, chi=chi, sigma=sigma)


def main():
    koi_table, lc_dir, wanted, out, part, nparts = sys.argv[1:7]
    cache = sys.argv[7] if len(sys.argv) > 7 else ''
    K = pd.read_csv(koi_table, low_memory=False).drop_duplicates('kepoi_name')
    K = K.rename(columns=dict(koi_time0bk='T0', koi_period='P', koi_impact='b', koi_steff='teff'))
    K['T14'] = K.koi_duration / 24; K['depth'] = K.koi_depth * 1e-6; K['b'] = K.b.fillna(.3); K['teff'] = K.teff.fillna(5700)
    K['ror'] = K.koi_ror.fillna(np.sqrt(K.depth.clip(1e-5))); K['fixed_period'] = False
    K = K[np.isfinite(K['T0'] * K.P * K.T14 * K.depth) & (K.depth > 0) & (K.T14 > 0)]
    names = set(pd.read_csv(wanted).koi); stars = sorted(K[K.kepoi_name.isin(names)].kepid.unique())[int(part)::int(nparts)]
    rows = []
    for kid in stars:
        folder = os.path.join(lc_dir, '%09d' % kid)
        lc = read_star(folder, cache) if os.path.isdir(folder) else None
        if lc is None: continue
        t, y, q = lc; planets = K[(K.kepid == kid) & (K.kepoi_name.isin(names) | (K.koi_disposition != 'FALSE POSITIVE'))]
        free = np.ones(len(t), bool); model = np.zeros(len(t)); own = {}
        for k in planets.itertuples():
            ph = (t - k.T0 + k.P / 2) % k.P - k.P / 2; free &= np.abs(ph) > k.T14
            x0, s, d0 = template(k.P, k.ror, k.b, k.T14, k.teff); own[k.kepoi_name] = k.depth * np.interp(ph, x0, s, 0, 0); model += own[k.kepoi_name]
        cut = np.flatnonzero((np.diff(t) > 5 * EXPOSURE) | (np.diff(q) != 0)) + 1; b = np.r_[0, cut, len(t)]
        start = np.repeat(b[:-1], np.diff(b)); stop = np.repeat(b[1:], np.diff(b))
        r = detrend(t, y, free, start, stop, 1.0, .15)
        g = np.isfinite(r); sg = 1.4826 * np.median(np.abs(r[g & free] - np.median(r[g & free])))
        g &= ~(free & (np.abs(r) > 6 * sg))
        for k in planets.itertuples():
            if k.kepoi_name not in names: continue
            for tag, qmax in SPANS.items():
                u = g & (q <= qmax)
                f = fit(t[u], r[u] - (model - own[k.kepoi_name])[u], k, sg)
                if f: rows.append(dict(koi=k.kepoi_name, kepid=kid, span=tag, T14=k.T14, snr=k.koi_model_snr, **f))
    pd.DataFrame(rows).to_csv(out, index=False)


if __name__ == '__main__':
    if len(sys.argv) < 7: sys.exit(__doc__)
    main()
