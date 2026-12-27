#!/usr/bin/env python3
"""Independent audit of the four self-lensing candidates in the Skydex entry kic-9632829-self-lensing-binaries.

Uses none of the entry's code or intermediate data. Public inputs, fetched on first run (about 60 MB): Kepler light curves and target pixels
from MAST; Gaia DR4 epoch astrometry, RVS epoch spectra and epoch velocities from the ESA data server.
Usage: python3 audit.py [data_dir]     Needs numpy, scipy, pandas, astropy. Writes audit_results.json.
"""
import glob, io, json, os, sys, time, urllib.parse, urllib.request, warnings, zipfile
import numpy as np, pandas as pd
from astropy.io import fits
from astropy.timeseries import BoxLeastSquares
from astropy.wcs import WCS
from scipy.optimize import least_squares, minimize
warnings.filterwarnings('ignore')
D = sys.argv[1] if len(sys.argv) > 1 else 'audit_data'; os.makedirs(D, exist_ok=True)
MAIN = 9632829; P0, T0 = 20.76663, 136.337                        # entry's ephemeris (BKJD)
GAIA = {9632829: 2107435040768890368, 5015667: 2053253616018994304, 2161250: 2051797656466491520, 4751561: 2053227910631778816}
RADEC = {9632829: (283.198234, 46.344588), 5015667: (293.138496, 40.1298), 2161250: (291.668639, 37.525909), 4751561: (293.212279, 39.824323)}
PLX_BIAS = {9632829: .056022, 5015667: .054457, 2161250: .054620, 4751561: .054675}   # minus Gaia DR4 tentative_parallax_bias, mas
PULSE = {5015667: (754.183, '2011073133259', 15.6), 2161250: (797.478, '2011073133259', 24.1), 4751561: (879.648, '2011177032512', 14.5)}
MSTAR = {9632829: 1.00, 5015667: .99, 2161250: 1.38, 4751561: .91}                    # star masses as in the entry's catalog.csv
PHOT = {9632829: (15.292, 14.614, 12.859, .086), 5015667: (16.520, 15.927, 14.336, .180), 2161250: (15.864, 15.321, 13.871, .165), 4751561: (16.175, 15.592, 14.032, .137)}  # KIC g, r, 2MASS Ks, KIC E(B-V)
TEMPLATES = [2072596018435832960, 5261944208778241280, 1604482378856317824, 6467714152090494208, 3609494604367804928]  # bright Gaia DR3 G/K stars
QT = '2009166043257 2009259160929 2009350155506 2010078095331 2010174085026 2010265121752 2010355172524 2011073133259 2011177032512 2011271113734 2012004120508 2012088054726 2012179063303 2012277125453 2013011073258 2013098041711 2013131215648'.split()
SKIP = (1 << 6) | (1 << 7) | (1 << 9) | (1 << 11) | (1 << 12) | (1 << 13)              # quality bits that do not spoil a cadence
JD0, RS, AU, CK, GM4 = 2457936.875, 6.957e5, 1.495978707e8, 299792.458, 5.9066          # last: 4 G Msun / c^2 in km
R = {}

# ---------------------------------------------------------------- downloads
def fetch(url, path, data=None, tries=6):
    if os.path.exists(path): return True
    for _ in range(tries):
        try: b = urllib.request.urlopen(url, data, timeout=420).read(); open(path, 'wb').write(b); return True
        except urllib.error.HTTPError as e:
            if e.code == 404: return False
        except Exception: pass
        time.sleep(3)
    raise SystemExit('could not download ' + path)
def mast(k, ts, kind):
    s = f'{k:09d}'; fn = f'kplr{s}-{ts}_' + ('llc.fits' if kind == 'lightcurves' else 'lpd-targ.fits.gz')
    fetch(f'https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:KEPLER/url/missions/kepler/{kind}/{s[:4]}/{s}/{fn}', f'{D}/{fn}')
def gaia(kind, ids, name, rel='Gaia DR4'):
    fetch('https://gea.esac.esa.int/data-server/data', f'{D}/{name}.zip', urllib.parse.urlencode(dict(RETRIEVAL_TYPE=kind, ID=','.join(f'{rel} {i}' for i in ids), RELEASE=rel, DATA_STRUCTURE='DATAMODEL_STANDARD', FORMAT='csv', USE_ZIP_ALWAYS='true')).encode())
    z = zipfile.ZipFile(f'{D}/{name}.zip'); return {n: pd.read_csv(z.open(n)) for n in z.namelist()}

# ---------------------------------------------------------------- Kepler light curves
def lightcurves(k):
    out = []
    for f in sorted(glob.glob(f'{D}/kplr{k:09d}-*_llc.fits')):
        h = fits.open(f); d = h[1].data; t, y = np.array(d['TIME'], float), np.array(d['PDCSAP_FLUX'], float); m = np.isfinite(t) & np.isfinite(y) & ((np.array(d['SAP_QUALITY'], int) & 0xFFFF & ~SKIP) == 0)
        out.append((h[0].header['QUARTER'], h[0].header['SEASON'], t[m], y[m] / np.median(y[m]), np.median(y[m]), h[1].header['FLFRCSAP']))
    return out
def flatten(t, f, P=None, T=None, win=1.0):                          # running quadratic; in-pulse points left out if an ephemeris is given
    r = np.full(len(t), np.nan); mask = np.ones(len(t), bool) if P is None else abs((t - T + P / 2) % P - P / 2) > .2
    for i in range(len(t)):
        w = (abs(t - t[i]) < win) & mask
        for _ in range(3):
            if w.sum() < 25: break
            c = np.polyfit(t[w] - t[i], f[w], 2); res = f - np.polyval(c, t - t[i]); w2 = (abs(t - t[i]) < win) & mask & (abs(res) < 4 * 1.48 * np.median(abs(res[w])))
            if (w2 == w).all(): break
            w = w2
        if w.sum() >= 25: r[i] = f[i] / c[2] - 1
    return r
def series(k, **kw):
    T_, F_, S_, Q_, Z_ = [], [], [], [], []
    for q, se, t, f, *_ in lightcurves(k):
        r = flatten(t, f, **kw); m = np.isfinite(r); s = 1.48 * np.median(abs(r[m])); m &= abs(r) < 5 * s
        T_.append(t[m]); F_.append(r[m]); S_.append(np.full(m.sum(), s)); Q_.append(np.full(m.sum(), q)); Z_.append(np.full(m.sum(), se))
    return map(np.concatenate, (T_, F_, S_, Q_, Z_))
def trap(x, h, d, g): return np.mean([h * np.clip((d / 2 + g / 2 - abs(x + q)) / g, 0, 1) for q in np.linspace(-.0102, .0102, 5)], 0)  # smeared over the 29.4-min cadence

def audit_pulse():
    t, f, s, q, se = series(MAIN); k = np.unique(np.floor(t * 24), return_inverse=True)[1]; W = np.bincount(k, 1 / s**2); tb, fb, sb = np.bincount(k, t / s**2) / W, np.bincount(k, f / s**2) / W, W**-.5; scan = {}
    for lo, hi in ((5, 10), (10, 30), (30, 60)):                     # blind search, brightenings and (control) dimmings
        per = 1 / np.arange(1 / hi, 1 / lo, .22 / hi / np.ptp(tb) / 2.5 * 1.6)
        for nm, sg in (('bright', -1), ('dim', 1)): p = BoxLeastSquares(tb, sg * fb, sb).power(per, [.15, .22, .32], objective='snr', oversample=4).power; scan.setdefault(nm, []).append((per, p))
    per, up, dn = (np.concatenate([a[i] for a in scan[n]]) for n, i in (('bright', 0), ('bright', 1), ('dim', 1)))
    R['kepler_blind'] = dict(best_period_d=per[up.argmax()], snr=up.max(), largest_dimming_snr=dn.max()); R['plot_kepler'] = curve(per, up)
    t, f, s, q, se = series(MAIN, P=P0, T=T0); sc = np.array([2e-4, .02, 2e-5, .02, .3]); x0 = np.array([P0, T0, 2.4e-4, .21, np.log(.03)])
    def chi(u):
        P, T, h, d, lg = x0 + u * sc; g = np.exp(lg)
        if not 0 < g <= d < .6: return 1e9
        x = (t - T + P / 2) % P - P / 2; m = abs(x) < .6; return (((f[m] - trap(x[m], h, d, g)) / s[m])**2).sum() - ((f[m] / s[m])**2).sum()
    b = minimize(chi, np.zeros(5), method='Nelder-Mead', options=dict(initial_simplex=np.vstack([np.zeros(5), np.eye(5)]), maxiter=5000, xatol=1e-3, fatol=1e-3)); P, T, h, d, lg = x0 + b.x * sc
    x = (t - T + P / 2) % P - P / 2; n = np.round((t - T) / P).astype(int); on = abs(x) < d / 2
    dep = lambda m: [1e6 * (f[m] / s[m]**2).sum() / (1 / s[m]**2).sum(), 1e6 * (1 / s[m]**2).sum()**-.5]
    off = [dep(abs((t - T - a + P / 2) % P - P / 2) < d / 2)[0] for a in np.arange(.6, P - .6, .22)]
    R['pulse'] = dict(period_d=P, mid_bkjd=T, height_ppm=h * 1e6, fwhm_h=d * 24, ingress_h=np.exp(lg) * 24, dchi2=-b.fun, passes=len(set(n[on])), mean_ppm=dep(on), odd=dep(on & (n % 2 == 1)), even=dep(on & (n % 2 == 0)), first_half=dep(on & (t < np.median(t))), second_half=dep(on & (t >= np.median(t))),
        seasons=[dep(on & (se == i)) for i in range(4)], opposite_phase=dep(abs(abs(x) - P / 2) < d / 2), off_pulse_scatter_ppm=np.std(off), off_pulse_max_ppm=max(off), quarters_positive=int(sum(dep(on & (q == i))[0] > 0 for i in set(q[on]))), quarters=len(set(q[on])))
    e = np.arange(-12, 12.1, .8) / 24; R['plot_pulse'] = [[round(24 * (a + b_) / 2, 1)] + [round(v) for v in dep((x >= a) & (x < b_))] for a, b_ in zip(e[:-1], e[1:])]; return P, T
def curve(x, y, n=110):                                              # maximum in equal log-period bins, for plotting
    b = np.unique(np.clip(((np.log(x) - np.log(5)) / np.log(12) * n).astype(int), 0, n), return_inverse=True)[1]
    return [[round(float(x[b == i][y[b == i].argmax()]), 2), round(float(y[b == i].max()), 1)] for i in range(b.max() + 1)]

# ---------------------------------------------------------------- Kepler pixels
def pixels(f):
    h = fits.open(f); d, hd = h[1].data, h[1].header; t, F = np.array(d['TIME'], float), np.array(d['FLUX'], float); ok = np.isfinite(t) & ((np.array(d['QUALITY'], int) & 0xFFFF & ~SKIP) == 0); F = F[ok]
    w = WCS(naxis=2); w.wcs.crpix = hd['1CRPX5'], hd['2CRPX5']; w.wcs.crval = hd['1CRVL5'], hd['2CRVL5']; w.wcs.cdelt = hd['1CDLT5'], hd['2CDLT5']; w.wcs.pc = [[hd['11PC5'], hd['12PC5']], [hd['21PC5'], hd['22PC5']]]; w.wcs.ctype = hd['1CTYP5'], hd['2CTYP5']
    return t[ok], F, np.isfinite(F).mean(0) > .98, (h[2].data & 2) > 0, w
def excess(t, Y, on, out):                                           # mean in-pulse minus quadratic baseline, per pixel
    X = np.vander(t, 3); N = np.linalg.inv(X[out].T @ X[out]); c = N @ (X[out].T @ Y[out]); g = X[on].mean(0); s2 = (1.4826 * np.median(abs(Y[out] - X[out] @ c), 0))**2; return Y[on].mean(0) - g @ c, s2 * (1 / on.sum() + g @ N @ g)
def locate(items, radec):                                            # D = A (M shifted by dE, dN): height and sky offset of the excess
    H = np.zeros((3, 3)); b = np.zeros(3); y2 = n = 0
    for D_, V, M, use, w in items:
        M0 = np.nan_to_num(M - np.nanpercentile(np.where(use, M, np.nan), 5)) * use; gy, gx = np.gradient(M0); ra, de = radec; c = w.wcs_world2pix([[ra, de]], 0)[0]; e = w.wcs_world2pix([[ra + 1 / 3600 / np.cos(np.radians(de)), de]], 0)[0] - c; m = w.wcs_world2pix([[ra, de + 1 / 3600]], 0)[0] - c
        X = np.stack([M0, -(gx * e[0] + gy * e[1]), -(gx * m[0] + gy * m[1])], -1)[use]; H += (X.T / V) @ X; b += X.T @ (D_ / V); y2 += (D_**2 / V).sum(); n += len(D_)
    C = np.linalg.inv(H); x = C @ b; s = max(1, ((y2 - x @ b) / (n - 3))**.5); return dict(height_ppm=[x[0] * 1e6, C[0, 0]**.5 * s * 1e6], offset_arcsec_E_N=list(x[1:] / x[0]), offset_err=list(np.diag(C)[1:]**.5 / abs(x[0]) * s))
def audit_pixels(P, T):
    it = []
    for f in sorted(glob.glob(f'{D}/kplr{MAIN:09d}-*_lpd-targ.fits.gz')):
        t, F, use, ap, w = pixels(f); n = np.round((t - T) / P); x = t - T - n * P; S = W = 0
        for k in np.unique(n):
            i, o = (n == k) & (abs(x) < .1), (n == k) & (abs(x) > .17) & (abs(x) < .6)
            if i.sum() < 6 or (o & (x < 0)).sum() < 10 or (o & (x > 0)).sum() < 10: continue
            Y = np.nan_to_num(F[:, use]); m = i | o; d, v = excess(x[m], Y[m], i[m], o[m]); S, W = S + d / np.median(v), W + 1 / np.median(v); it_v = v / np.median(v)
        if np.ndim(S): it.append((S / W, it_v / W, np.nanmean(F, 0), use, w))
    R['pixels_main'] = dict(quarters=len(it), **locate(it, RADEC[MAIN]))
def audit_single(k):
    T, ts, W = PULSE[k]; q = [x for x in lightcurves(k) if x[2].min() < T < x[2].max()][0]; m = abs(q[2] - T) < 2.2; t, f = q[2][m] - T, q[3][m]; o = abs(t) > .75; c = np.polyfit(t[o], f[o], 3); s = 1.48 * np.median(abs(f[o] - np.polyval(c, t[o])))
    r = least_squares(lambda p: (f - np.polyval(p[:4], t) - trap(t - p[4], p[5], p[6], abs(p[7]) + 1e-3)) / s, np.r_[c, 0, .004, .7, .05], x_scale=[1e-3, 1e-3, 1e-3, 1, .01, 1e-3, .1, .05], loss='soft_l1'); e = np.diag(np.linalg.pinv(r.jac.T @ r.jac))**.5
    t, F, use, ap, w = pixels(f'{D}/kplr{k:09d}-{ts}_lpd-targ.fits.gz'); m = abs(t - T) < 1.8; t, F = t[m] - T, F[m]; h = W / 48; Y = np.nan_to_num(F[:, use]); M = np.nanmean(F, 0); out = abs(t) > 1.35 * h
    pos = [locate([(*excess(t, Y, sel, out), M, use, w)], RADEC[k]) for sel in (abs(t) < .85 * h, (t > -.85 * h) & (t < -.28 * h), (t > .28 * h) & (t < .85 * h))]
    dr = np.subtract(pos[2]['offset_arcsec_E_N'], pos[1]['offset_arcsec_E_N']); de = np.hypot(pos[2]['offset_err'], pos[1]['offset_err']); dx = excess(t, Y, abs(t) < .85 * h, out)[0]
    R[f'single_{k}'] = dict(mid_bkjd=[T + r.x[4], e[4]], height_ppm=[r.x[5] * 1e6, e[5] * 1e6], fwhm_h=[r.x[6] * 24, e[6] * 24], offset=pos[0], drift_arcsec_E_N=list(dr), drift_err=list(de), drift_baseline_h=1.13 * h * 24, aperture_excess_e_per_s=float(dx[ap[use]].sum()))

# ---------------------------------------------------------------- Gaia epoch astrometry
arr = lambda s: np.array([float(a) if a.strip().lower() not in ('nan', 'null', '') else np.nan for a in str(s).strip('()[] ').split(',')])
def epochs(tab):                                                     # one along-scan position per transit
    o = []
    for _, r in tab.iterrows():
        w, s, psi, t = arr(r.centroid_pos_al), arr(r.centroid_pos_error_al), arr(r.scan_pos_angle), arr(r.obs_time_tcb); used = np.array(['true' in a.lower() for a in str(r.used_by_agis_al).split(',')]); ok = used & np.isfinite(w) & (s > 0) & np.isin(arr(r.ccd_proc_flags), (0, 8192)); ok[0] = False
        if ok.sum() < 5: continue
        m = np.median(w[ok]); ok &= abs(w - m) <= 3 * max(1.4826 * np.median(abs(w[ok] - m)), 1e-3); W = 1 / s[ok]**2; c = (W * w[ok]).sum() / W.sum(); x = (((w[ok] - c)**2 * W).sum() / max(ok.sum() - 1, 1))**.5
        o.append(((t[ok].mean() + r.obs_time_bary_corr) / 86400e9 + 2455197.5 - JD0, np.radians(psi[ok].mean()), r.parallax_factor_al, c, max(1, x) / W.sum()**.5))
    return np.array(sorted(o)).T
def lsq(a, cols, j): w = (a[4]**2 + j * j)**-.5; A = np.stack(cols, 1) * w[:, None]; C = np.linalg.inv(A.T @ A); x = C @ (A.T @ (a[3] * w)); r = a[3] * w - A @ x; return x, C, r @ r, -.5 * (r @ r) + np.log(w).sum(), r
def base(a): s, c = np.sin(a[1]), np.cos(a[1]); y = a[0] / 365.25; return [s, c, a[2], y * s, y * c]
def orb(a, P, T, both=True): th = 2 * np.pi * (a[0] - T) / P; s, c = np.sin(a[1]), np.cos(a[1]); o = [np.sin(th) * s, np.sin(th) * c]; return o + [np.cos(th) * s, np.cos(th) * c] if both else o
def jit(a, cols): g = np.linspace(0, .4, 81); return g[np.argmax([lsq(a, cols, j)[3] for j in g])]
def audit_astrometry(tab, P, T):
    a = epochs(tab); Tg = 2454833 + T - JD0; j = jit(a, base(a) + orb(a, P, Tg, False)); c5 = lsq(a, base(a), j)[2]; x, C, c2, *_ = lsq(a, base(a) + orb(a, P, Tg, False), j); y, Cy, c4, *_ = lsq(a, base(a) + orb(a, P, Tg), j); rng = np.random.default_rng(1)
    rnd = [c5 - lsq(a, base(a) + orb(a, p, rng.uniform(0, p), False), j)[2] for p in np.exp(rng.uniform(np.log(12), np.log(40), 20000))]; per = 1 / np.arange(1 / 60, 1 / 5, 1 / 12000); d4 = np.array([c5 - lsq(a, base(a) + orb(a, p, 0), j)[2] for p in per])
    R['wobble'] = dict(transits=len(a[0]), jitter_mas=j, a0_mas=np.hypot(*x[5:7]), a0_err=C[5, 5]**.5, dchi2_locked=c5 - c2, random_ephemerides_reaching_it=float(np.mean(np.array(rnd) >= c5 - c2)), out_of_phase_mas=list(y[7:9]), out_of_phase_err=list(np.diag(Cy)[7:9]**.5), blind_period_d=per[d4.argmax()], blind_dchi2=d4.max(), next_peak_dchi2=d4[abs(1 / per - 1 / per[d4.argmax()]) > 1 / 1500].max(), parallax=[x[2], C[2, 2]**.5]); R['plot_wobble'] = curve(per, d4)
def audit_blend():                                                    # KIC 4751561: the pulse against the star's whole light, scaled from the two uncrowded stars by Gaia G
    G = {5015667: 15.9599, 2161250: 15.3693, 4751561: 15.6445}; k = 4751561; tot = np.mean([np.median([q[4] for q in lightcurves(i)]) * 10**(-.4 * (G[k] - G[i])) for i in (5015667, 2161250)]); q = [x for x in lightcurves(k) if x[2].min() < PULSE[k][0] < x[2].max()][0]; e = R[f'single_{k}']['aperture_excess_e_per_s']; p = R[f'orbit_{k}']
    R['blend_4751561'] = dict(star_total_e_per_s=tot, pulse_excess_e_per_s=e, lowest_possible_height_ppm=1e6 * e / tot, height_ppm_with_pipeline_aperture_fraction=1e6 * e / tot / q[5], aperture_fraction=q[5], predicted_height_ppm=[p['predicted_height_ppm'], p['predicted_height_ppm'] * np.hypot(p['companion_msun'][1] / p['companion_msun'][0], .08)])
def audit_long_orbit(k, tab):                                        # Gaia-only circular orbit against the 2011 pulse
    a = epochs(tab); G = np.arange(600, 1800, 1.); tp = 2454833 + PULSE[k][0] - JD0; rng = np.random.default_rng(4)
    for _ in range(5):
        p = min((lsq(a, base(a) + orb(a, p, 0), .05)[2], p) for p in G[::5])[1]; r = lsq(a, base(a) + orb(a, p, 0), .05)[4]; g = abs(r) < 4.5 * max(1, 1.48 * np.median(abs(r)))
        if g.all(): break
        a = a[:, g]
    j = jit(a, base(a) + orb(a, p, 0)); S = [lsq(a, base(a) + orb(a, p, 0), j) for p in G]; c = np.array([s[2] for s in S]); w = np.exp(-.5 * (c - c.min())); w /= w.sum(); L = np.array([lsq(a, base(a) + orb(a, p, tp, False), j)[2] for p in G]); inc, dt, m2 = [], [], []
    for i in rng.choice(len(G), 3000, p=w):
        x = rng.multivariate_normal(S[i][0], S[i][1]); s, q = x[5:7], x[7:9]; A, B, X = s @ s, q @ q, s @ q; r = np.hypot((A - B) / 2, X); inc.append(np.degrees(np.arccos(((max((A + B) / 2 - r, 0)) / ((A + B) / 2 + r))**.5)))
        th = .5 * np.arctan2(2 * X, B - A); v = lambda u: B * np.cos(u)**2 + A * np.sin(u)**2 + 2 * X * np.sin(u) * np.cos(u); th += np.pi / 2 * (v(th) > v(th + np.pi / 2)); d = th * G[i] / 2 / np.pi - tp; dt.append(d - round(2 * d / G[i]) * G[i] / 2); f = (((A + B) / 2 + r)**.5 / (x[2] + PLX_BIAS[k]))**3 / (G[i] / 365.25)**2; u = 1.
        for _ in range(100): u = (f * (MSTAR[k] + u)**2)**(1 / 3)
        m2.append(u)
    pl = G[L.argmin()]; m = np.median(m2); ay = ((MSTAR[k] + m) * (pl / 365.25)**2)**(1 / 3); x = lsq(a, base(a) + orb(a, pl, tp, False), j)[0]; Rs = theta(k) / (x[2] + PLX_BIAS[k]); rw = .0114 * ((m / 1.44)**(-2 / 3) - (m / 1.44)**(2 / 3))**.5
    R[f'orbit_{k}'] = dict(transits=len(a[0]), orbit_dchi2=lsq(a, base(a), j)[2] - c.min(), gaia_only_period_d=[(w * G).sum(), ((w * (G - (w * G).sum())**2).sum())**.5], degrees_from_edge_on=[90 - np.median(inc), np.std(inc)], conjunction_minus_pulse_d=[np.median(dt), np.std(dt)], companion_msun=[m, np.std(m2)], period_locked_to_pulse_d=pl, chi2_cost_of_edge_on_at_pulse=L.min() - c.min(), star_radius_rsun=Rs, predicted_height_ppm=1e6 * (2 * GM4 * m * ay * AU / (Rs * RS)**2 - (rw / Rs)**2), predicted_central_duration_h=2 * Rs * RS / (2 * np.pi * ay * AU / (pl * 24)))
def theta(k): g, r, K, e = PHOT[k]; K0 = K - .35 * e; vk = g - .59 * (g - r) - .01 - 3.1 * e - K0; return 107.5 * 10**(.0755 * vk + .5170 - .2 * K0)   # stellar radius in Rsun per kpc: V-K surface brightness (Kervella et al. 2004)

# ---------------------------------------------------------------- Gaia RVS epoch spectra
V = np.arange(-420, 421, 4.)
def likes(spec, tmpl):                                               # ln-likelihood of each visit against a template on a velocity grid, cubic continuum
    L = np.zeros((len(spec), len(V)))
    for i, x in enumerate(spec):
        w, f, e = (pd.to_numeric(x[c], errors='coerce').to_numpy() for c in ('wavelength', 'flux', 'flux_error')); g = np.isfinite(f) & np.isfinite(e) & (e > 0) & (w > 847.5) & (w < 868.5); s = 1.4826 * np.median(abs(f[g] - np.median(f[g]))); g &= abs(f - np.median(f[g])) < 5 * s; e = np.maximum(e[g], .7 * s); B = np.vander((w[g] - 858) / 12, 4) / e[:, None]; y = f[g] / e
        for t0, f0 in tmpl:
            for j, v in enumerate(V): A = B * np.interp(w[g] / (1 + v / CK), t0, f0, left=1, right=1)[:, None]; b = A.T @ y; L[i, j] += .5 * b @ np.linalg.solve(A.T @ A, b) / len(tmpl)
    return L - L.mean(1, keepdims=True)
def stack(L, sh, K, g): return sum(np.interp((g[None] + K[:, None] * s).ravel(), V, l).reshape(len(K), len(g)) for l, s in zip(L, sh))
def audit_spectra(P, T):
    vis = pd.concat(gaia('EPOCH_PARAMETERS_RVS_SINGLE', GAIA.values(), 'EPOCH_PARAMETERS_RVS_SINGLE').values()).set_index('transit_id').obs_time_rv + 2455197.5
    tm = [(x.wavelength[x.flux.notna()].to_numpy(), x.flux[x.flux.notna()].to_numpy()) for x in gaia('RVS', TEMPLATES, 'RVS_templates', 'Gaia DR3').values()]; K, g = np.arange(-160, 161, 2.), np.arange(-80, 41, 2.); z = len(K) // 2; rng = np.random.default_rng(5)
    for k in (MAIN, 2161250):                                        # the second star is a control at the same period
        sp = sorted(((vis[int(x.transit_id.iloc[0])], x) for x in gaia('EPOCH_SPECTRUM_RVS', [GAIA[k]], f'EPOCH_SPECTRUM_RVS_{k}').values() if int(x.transit_id.iloc[0]) in vis.index), key=lambda a: a[0]); t = np.array([a[0] for a in sp]) - 2454833; L = likes([a[1] for a in sp], tm); sh = -np.sin(2 * np.pi * (t - T) / P); S = stack(L, sh, K, g)
        if k != MAIN: R['spectra_control'] = dict(star=k, visits=len(sp), gain_lnL=S.max() - S[z].max()); continue
        q = np.exp(S - S.max()).sum(1); q /= q.sum(); m = (q * K).sum(); bs = [K[np.unravel_index((s := stack(L[i], sh[i], K, g)).argmax(), s.shape)[0]] for i in (rng.integers(0, len(sp), len(sp)) for _ in range(300))]; Kc, gc = np.arange(-160, 161, 8.), np.arange(-80, 41, 6.)
        gain = lambda s: s.max() - s[len(Kc) // 2].max(); shuf = [gain(stack(L[rng.permutation(len(sp))], sh, Kc, gc)) for _ in range(3000)]; per = 1 / np.arange(1 / 60, 1 / 6, 1 / 8400); Kd = np.arange(20, 121, 10.); G = np.array([max(stack(L, -np.sin(2 * np.pi * ((t - T) / p - u)), Kd, gc).max() for u in np.arange(0, 1, 1 / 12)) for p in per]) - S[z].max()
        R['spectra'] = dict(visits=len(sp), K_kms=m, K_err=((q * (K - m)**2).sum())**.5, K_bootstrap=list(np.percentile(bs, [16, 50, 84])), gamma_kms=g[np.unravel_index(S.argmax(), S.shape)[1]], gain_lnL=S.max() - S[z].max(), coarse_gain=gain(stack(L, sh, Kc, gc)), largest_shuffled_gain=max(shuf), shuffles=3000, blind_period_d=per[G.argmax()], blind_gain=G.max()); R['plot_spectra'] = curve(per, G)

# ---------------------------------------------------------------- companion mass of KIC 9632829
def audit_mass():
    p, w, s = R['pulse'], R['wobble'], R['spectra']; n = 1500000; sK = max(s['K_err'], np.ptp(s['K_bootstrap'][::2]) / 2); R['mass'] = {}; R['plot_mass'] = {}
    for nm, use in (('pulse', 'H'), ('velocity', 'K'), ('wobble', 'A'), ('pulse_and_velocity', 'HK'), ('all', 'HKA')):
        r = np.random.default_rng(11); M1, M2, plx, b = r.normal(1, .08, n).clip(.7, 1.6), r.uniform(.3, 4.5, n), r.normal(.6725 + PLX_BIAS[MAIN], .0139, n), r.uniform(0, 1, n); Rs = theta(MAIN) / plx * np.exp(r.normal(0, .03, n)); ay = ((M1 + M2) * (p['period_d'] / 365.25)**2)**(1 / 3); a1 = ay * M2 / (M1 + M2); si = (1 - (b * Rs * RS / ay / AU)**2)**.5; K1 = 2 * np.pi * a1 * AU / (p['period_d'] * 86400) * si; x = np.minimum(M2, 1.379) / 1.44
        rw = np.where(M2 < 1.38, .0114 * (x**(-2 / 3) - x**(2 / 3))**.5, 2e-5); ld = (1 - .6 * (1 - .8 * (1 - b * b)**.5)) / .8; H = (2 * GM4 * M2 * ay * AU / (Rs * RS)**2 - (rw / Rs)**2) * ld * 1e6; d = 2 * Rs * RS * (1 - b * b)**.5 / (2 * np.pi * ay * AU / (p['period_d'] * 24)); l = np.zeros(n)
        if 'H' in use: l -= .5 * ((H - p['height_ppm']) / np.hypot(13, .03 * p['height_ppm']))**2 + .5 * ((d - p['fwhm_h']) / .25)**2
        if 'K' in use: l -= .5 * ((K1 - s['K_kms']) / sK)**2
        if 'A' in use: l -= .5 * ((a1 * plx - w['a0_mas']) / w['a0_err'])**2
        W = np.exp(l - l.max()); i = r.choice(n, 40000, p=W / W.sum()); q = np.percentile(M2[i], [2.5, 16, 50, 84, 97.5]); R['mass'][nm] = dict(msun=q[2], plus=q[3] - q[2], minus=q[2] - q[1], range95=[q[0], q[4]], prob_above_1p38=float((M2[i] > 1.38).mean()), star_radius=np.median(Rs[i]), impact=np.median(b[i]), K_kms=np.median(K1[i]), a0_mas=[np.median((a1 * plx)[i]), np.std((a1 * plx)[i])]); R['plot_mass'][nm] = [round(v, 2) for v in np.histogram(M2[i], np.arange(.6, 4.61, .1), density=True)[0]]
    l = np.linspace(430, 890, 300); B = lambda T: (l**-4. / (np.exp(1.4388e7 / l / T) - 1)).sum(); lim = 1e-6 * (p['opposite_phase'][0] + 2 * p['off_pulse_scatter_ppm']); R['white_dwarf_teff_limit_K'] = int(next(T for T in range(3000, 40000, 100) if (.0055 / R['mass']['all']['star_radius'])**2 * B(T) / B(5250) > lim))   # no dip when it is behind the star, 2 sigma, blackbodies
    a = R['mass']['pulse_and_velocity']['a0_mas']; R['wobble']['excess_over_pulse_and_velocity_sigma'] = (w['a0_mas'] - a[0]) / np.hypot(w['a0_err'], a[1])

if __name__ == '__main__':
    for k in GAIA:
        for ts in QT: mast(k, ts, 'lightcurves')
    for ts in QT: mast(MAIN, ts, 'target_pixel_files')
    for k, v in PULSE.items(): mast(k, v[1], 'target_pixel_files')
    ast = gaia('EPOCH_ASTROMETRY', GAIA.values(), 'EPOCH_ASTROMETRY'); ast = {int(x.source_id.iloc[0]): x for x in ast.values()}
    P, T = audit_pulse(); audit_pixels(P, T); audit_astrometry(ast[GAIA[MAIN]], P, T); audit_spectra(P, T); audit_mass()
    for k in PULSE: audit_single(k); audit_long_orbit(k, ast[GAIA[k]])
    audit_blend()
    fix = lambda o: {k: fix(v) for k, v in o.items()} if isinstance(o, dict) else [fix(v) for v in o] if isinstance(o, (list, tuple)) else o if isinstance(o, (int, str)) and not isinstance(o, np.generic) else float(f'{float(o):.5g}')
    R['pulse']['period_d'] = round(float(R['pulse']['period_d']), 5); out = fix(R); out['pulse']['mid_bkjd'] = round(float(T), 4)
    json.dump(out, open('audit_results.json', 'w'), separators=(',', ':')); print(json.dumps({k: v for k, v in out.items() if not k.startswith('plot')}, indent=1))
