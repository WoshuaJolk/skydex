"""N2+ bands at 3914 and 4278 A in the sky column of SDSS single exposures.

  python measure.py extract ROOT files.csv OUT.npz [processes]   read the 14,359 spectra (13 GB; first copy them below ROOT, see full_path)
  python measure.py nights OUT.npz OMNI_DIR nights.csv          geometry, cuts, band brightness, one row per site and night

Needs numpy, astropy, pandas. OMNI_DIR holds NASA's hourly omni2_YYYY.dat files (spdf.gsfc.nasa.gov/pub/data/omni/low_res_omni/).
"""
import sys, os, re, glob, warnings
import numpy as np
warnings.filterwarnings('ignore')
C = 299792.458
GB = np.arange(3800., 4421.)
GR = np.arange(6270., 6601.)
DIAM = {'APO 2000-2009': 3.0, 'APO 2009-2020': 2.0, 'APO 2020-2025': 2.0, 'LCO 2023-2025': 1.3}   # fibre diameter, arcsec
SITE = {'APO': (-105.820417, 32.780361, 2788.), 'LCO': (-70.6926, -29.0146, 2380.)}
RE = 6371.

def num(x):
    try: return float(x)
    except (TypeError, ValueError): return np.nan

def full_path(line):
    """files.csv row -> path below rsync://dtn.sdss.org/dr17/ (runs 26, 103, 104, v5_13_2) or /dr20/ (run dr20: spectra of v6_2_1, daily)"""
    r, a, b, c = line.strip().split(','); a = int(a)
    if r == 'dr20': return f'spectro/boss/redux/v6_2_1/spectra/daily/full/{a // 1000:03d}XXX/{a:06d}/{b}/spec-{a:06d}-{b}-{c}.fits'
    return ('eboss/spectro/redux/v5_13_2/spectra/full/' if r == 'v5_13_2' else f'sdss/spectro/redux/{r}/spectra/') + f'{a:04d}/spec-{a:04d}-{b}-{int(c):04d}.fits'

def read(a):
    """sky spectrum of every exposure in one file, on the wavelengths seen by the telescope (stored = seen x (1 - HELIO_RV/c))"""
    from astropy.io import fits
    root, path = a; out = {}
    try:
        with fits.open(os.path.join(root, path), memmap=False) as h:
            for x in h[1:]:
                m = re.match(r'([BR])\d-', x.name); joint = x.name.startswith('MJD_EXP')
                if not m and not joint: continue
                q, d = x.header, x.data; v = num(q.get('HELIO_RV'))
                w = 10.**d['loglam'].astype(float) * (1 + v / C); s = d['sky'].astype(float)
                ok = np.isfinite(w) & np.isfinite(s) & (s != 0); o = np.argsort(w[ok]); w, s = w[ok][o], s[ok][o]
                if len(w) < 500 or not 1e-6 < abs(v) < 40: continue
                e = out.setdefault(int(q['EXPOSURE']), {})
                site = 'LCO' if 'LCO' in str(q.get('OBSERVAT', '')) else 'APO'
                per = ('LCO 2023-2025' if site == 'LCO' else 'APO 2020-2025') if joint else 'APO 2009-2020' if path.startswith('eboss') else 'APO 2000-2009'
                e['meta'] = [num(q.get(k)) for k in ('TAI-BEG', 'EXPTIME', 'RADEG', 'DECDEG')]; e['id'] = (per, path)
                if joint or m[1] == 'B': e['b'] = np.interp(GB, w, s, np.nan, np.nan).astype('f4')
                if joint or m[1] == 'R': e['r'] = np.interp(GR, w, s, np.nan, np.nan).astype('f4')
    except Exception as ex: return [], path + ' ' + repr(ex)[:120]
    return [(*e['id'], k, e['meta'], e['b'], e.get('r', np.full(len(GR), np.nan, 'f4'))) for k, e in out.items() if 'b' in e], None

def extract(root, lst, out, nproc=2):
    from multiprocessing import Pool
    P = [full_path(l) for l in list(open(lst))[1:]]; R = []; bad = []
    with Pool(int(nproc)) as p:
        for i, (r, b) in enumerate(p.imap(read, [(root, q) for q in P], chunksize=20)):
            R += r; bad += [b] if b else []
            if i % 1000 == 0: print(i, len(R), flush=True)
    print('files', len(P), 'exposures', len(R), 'unreadable', len(bad), *bad[:10], sep='\n')
    np.savez(out, period=np.array([r[0] for r in R]), path=np.array([r[1] for r in R]), expno=np.array([r[2] for r in R]), meta=np.array([r[3] for r in R], float), blue=np.array([r[4] for r in R]), red=np.array([r[5] for r in R]))

def geometry(mjd, site, ra, dec):
    """altitude of the Moon and of the target, and lowest height (km) on the line of sight that sunlight reaches (cylindrical shadow of a sphere; 99999: none)"""
    import astropy.units as u
    from astropy.time import Time
    from astropy.coordinates import EarthLocation, AltAz, SkyCoord, get_body
    from astropy.utils import iers; iers.conf.auto_download = False; iers.conf.iers_degraded_accuracy = 'ignore'
    lon, lat, el = SITE[site]; L = EarthLocation.from_geodetic(lon, lat, el); t = Time(mjd, format='mjd', scale='utc'); f = AltAz(obstime=t, location=L)
    vec = lambda c: np.array([np.cos(c.alt.rad) * np.sin(c.az.rad), np.cos(c.alt.rad) * np.cos(c.az.rad), np.sin(c.alt.rad)])
    s = vec(get_body('sun', t, L).transform_to(f)); moon = get_body('moon', t, L).transform_to(f).alt.deg; tc = SkyCoord(ra * u.deg, dec * u.deg).transform_to(f); n = vec(tc)
    low = np.full(len(mjd), 99999.); r0 = RE + el / 1000
    for H in np.r_[np.arange(20000, 3000, -200.), np.arange(3000, 9, -10.)]:
        k = -r0 * n[2] + np.sqrt((r0 * n[2])**2 - r0**2 + (RE + H)**2); P = n * k; P[2] += r0; a = (P * s).sum(0)
        lit = (a > 0) | ((P**2).sum(0) - a**2 > RE**2); low[lit] = H
    return moon, tc.alt.deg, low

def band(v2, grid, T=500., fwhm=2.2):
    """N2+ B-X (0,v2) band, area 1: P and R branches, nuclear weights 2:1; vacuum wavelengths"""
    nu = {0: 25566.05, 1: 23391.25}[v2]; B1 = 2.07456 - .024 / 2; B2 = 1.93176 - .01881 * (v2 + .5); w = []; I = []
    for N in range(80):
        F = B1 * N * (N + 1) - 6.17e-6 * (N * (N + 1))**2; p = np.exp(-1.4388 * F / T) * (2 if N % 2 else 1)
        for K, S in ((N + 1, N + 1), (N - 1, N)):
            if K >= 0 and S: w.append(1e8 / (nu + F - B2 * K * (K + 1) + 5.75e-6 * (K * (K + 1))**2)); I.append(p * S)
    w, I = np.array(w), np.array(I) / np.sum(I); g = fwhm / 2.3548
    return (I[:, None] * np.exp(-.5 * ((grid - w[:, None]) / g)**2)).sum(0) / (g * np.sqrt(2 * np.pi))

def rayleigh(lam, diam):
    """1e-17 erg/s/cm2 in one fibre for one rayleigh (1e6 photons /s/cm2 /4pi sr)"""
    return 1e6 / (4 * np.pi) * np.pi * (diam / 2)**2 * 2.350443e-11 * (1.98644586e-8 / lam) / 1e-17

# windows (A, vacuum) fixed from the mean dark sky and the band model before any comparison with Dst
WIN = {'3914': (3908, 3917), '4278': (4268, 4281), '3992': (3988, 3997), '4115': (4110, 4119), '4212': (4205, 4218), '4310': (4303, 4316)}   # the last four hold no N2+ band: controls
S39 = [(3812, 3824), (3828, 3833), (3834, 3840), (3841, 3851), (3855, 3863), (3864, 3873), (3874, 3880), (3920, 3926), (3927, 3938), (3939, 3950), (3951, 3962), (3963, 3974), (3976, 3990), (3991, 4010), (4045, 4052), (4066, 4074), (4165, 4176)]
S42 = [(3828, 3840), (4045, 4052), (4066, 4074), (4165, 4176), (4200, 4212), (4213, 4226), (4227, 4237), (4283, 4290), (4291, 4301), (4302, 4312), (4313, 4324), (4325, 4335), (4354, 4364)]
SIDE = {'3914': S39, '4278': S42, '3992': S39[:12] + S39[14:] + [(3970, 3986), (4000, 4010)], '4115': S42 + [(4095, 4108), (4121, 4132)],
        '4212': S42[:4] + S42[6:] + [(4190, 4203), (4220, 4226)], '4310': S42[:9] + S42[11:] + [(4291, 4301), (4318, 4324)]}

def excess(Y, k, diam):
    """rayleighs in window k above what the side windows predict; the prediction is learnt from all exposures of the period, clipped at 4 sigma, without Dst"""
    q = lambda w: Y[:, (GB >= w[0]) & (GB <= w[1])]
    X = np.stack([q(w).mean(1) for w in SIDE[k]], 1); s = np.maximum(X.mean(1), 1e-3); A = np.c_[X, np.full(len(X), np.median(s))] / s[:, None]; y = q(WIN[k]).mean(1) / s; use = np.ones(len(y), bool)
    for _ in range(6): r = y - A @ np.linalg.lstsq(A[use], y[use], rcond=None)[0]; use = abs(r) < 4 * 1.4826 * np.median(abs(r[use] - np.median(r[use])))
    in_w = (GB >= WIN[k][0]) & (GB <= WIN[k][1]); share = band(0 if k == '3914' else 1, GB)[in_w].sum() if k in ('3914', '4278') else .7
    return r * s * in_w.sum() / share / rayleigh(np.mean(WIN[k]), diam)

def hourly_dst(folder):
    H, V = [], []
    for f in sorted(glob.glob(folder + '/omni2_*.dat')):
        for l in open(f):
            w = l.split(); H.append(((np.datetime64(w[0] + '-01-01') - np.datetime64('1858-11-17')).astype(int) + int(w[1]) - 1) * 24 + int(w[2])); V.append(np.nan if w[40] == '99999' else float(w[40]))
    H = np.array(H); d = np.full(H.max() - H.min() + 1, np.nan); d[H - H.min()] = V; return H.min(), d

def exposures(npz, omni):
    import pandas as pd
    z = np.load(npz); D = pd.DataFrame(z['meta'], columns=['tai', 'exptime', 'ra', 'dec']); D['period'] = z['period']; D['path'] = z['path']; D['expno'] = z['expno']; D['row'] = np.arange(len(D))
    blue, red = z['blue'], z['red']; n = [len(D)]
    D = D.drop_duplicates(['period', 'expno']); D = D[(D.exptime >= 300) & np.isfinite(D[['tai', 'ra', 'dec']]).all(axis=1) & np.isfinite(blue[D.row, 12:565]).all(1)].reset_index(drop=True); n.append(len(D))
    D['mjd'] = (D.tai + D.exptime / 2) / 86400 - 35 / 86400.   # middle of the exposure, TAI to UTC to about 5 s
    for s in SITE:
        i = np.where(D.period.str.startswith(s))[0]; g = [geometry(D.mjd.values[i] + f * D.exptime.values[i] / 86400, s, D.ra.values[i], D.dec.values[i]) for f in (-.5, 0, .5)]
        D.loc[i, 'moon'] = np.max([x[0] for x in g], 0); D.loc[i, 'alt'] = g[1][1]; D.loc[i, 'dark_to'] = np.min([x[2] for x in g], 0)
    D = D[(D.moon < 0) & (D.dark_to > 1000) & (D.alt > 15)].reset_index(drop=True); n.append(len(D))
    D['cont'] = blue[D.row][:, (GB >= 4200) & (GB <= 4335)].mean(1); r = D.cont / D.groupby('period').cont.transform('median'); D = D[(r > .3) & (r < 4)].reset_index(drop=True); n.append(len(D))
    for p, i in D.groupby('period').groups.items():
        for k in WIN: D.loc[i, 'R' + k] = excess(blue[D.row[i]].astype(float), k, DIAM[p])
    m0, dst = hourly_dst(omni); D['hour'] = np.floor(D.mjd * 24).astype(int) - m0; D['dst'] = dst[D.hour]; D['night'] = np.floor(D.mjd + .25).astype(int)
    return D, blue[D.row], red[D.row], dst, n

def by_night(D):
    a = {'R' + k: ('R' + k, 'median') for k in WIN}; return D.groupby(['period', 'night']).agg(exposures=('dst', 'size'), dst=('dst', 'min'), ut_first=('mjd', 'min'), ut_last=('mjd', 'max'), **a).reset_index()

if __name__ == '__main__':
    if sys.argv[1] == 'extract': extract(*sys.argv[2:])
    else:
        D, b, r, dst, n = exposures(sys.argv[2], sys.argv[3]); print('exposures read, usable, Moon down and unlit below 1000 km, sky level in range:', n); N = by_night(D)
        N.insert(2, 'date', [str(np.datetime64('1858-11-17') + int(x)) for x in N.night]); N['ut_first'] = N.ut_first % 1 * 24; N['ut_last'] = N.ut_last % 1 * 24; N.round(2).to_csv(sys.argv[4], index=False); print(N.groupby('period').size())
