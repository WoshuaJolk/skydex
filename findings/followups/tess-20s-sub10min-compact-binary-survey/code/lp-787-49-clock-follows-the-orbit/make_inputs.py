"""Builds the four small tables used by clock.py from public files. Not needed to check the result.
Usage: python3 make_inputs.py FOLDER, where FOLDER holds
  TESS light curves of TIC 296782690 from MAST: sectors 8 and 35 (*_lc.fits, 120 s), 62, 89 and 99 (*a_fast-lc.fits, 20 s)
  gaia.csv  epoch photometry of Gaia DR4 5681903877597244032: columns tcb (barycentric JD - 2455197.5), g_flux, g_flux_error
  ztf.json  ZTF points from db.ztf.snad.space (circle/full/json, radius 2.5 arcsec); its times are already moved to the Sun
  ADP.*.fits  reduced X-shooter spectra (VIS arm) from the ESO archive, names in STARS below
Needs numpy, astropy."""
import csv, glob, json, os, sys
import numpy as np
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import get_body_barycentric
F0 = 558.815   # reference frequency in cycles a day; the blocks hold the wave relative to it
STARS = {'ADP.2014-05-17T16:30:08.633': 'LP 787-49', 'ADP.2014-05-16T21:59:39.907': 'WD 2115-560', 'ADP.2019-02-11T15:37:50.369': 'WDJ0916-6311', 'ADP.2023-11-20T10:05:34.935': 'WDJ0134+0315',
         'ADP.2023-10-27T06:24:51.269': 'WDJ2216-3546', 'ADP.2019-10-11T08:12:50.235': 'WDJ0209-0140', 'ADP.2014-06-03T08:04:00.190': 'WD 1544-377', 'ADP.2025-08-29T12:17:28.948': 'WDJ0002-5229'}
def main(D):
    here = os.path.dirname(os.path.abspath(__file__))
    # TESS: blocks of 0.125 day. In each block divide by the median, clip at 4.5 sigma, take off the mean, and store the wave as two sums.
    with open(os.path.join(here, 'tess_blocks.csv'), 'w', newline='') as o:
        w = csv.writer(o); w.writerow('sector exposure_s btjd n sigma cos1 sin1 cos_half sin_half'.split())
        for fn in sorted(glob.glob(os.path.join(D, 'tess*lc.fits'))):
            h = fits.open(fn); d = h[1].data; sec = h[0].header['SECTOR']; ex = 20 if 'fast' in fn else 120
            q = (d['QUALITY'] == 0) & np.isfinite(d['PDCSAP_FLUX']) & np.isfinite(d['TIME']); t = d['TIME'][q].astype(float); y = d['PDCSAP_FLUX'][q].astype(float); b = np.floor(t / 0.125).astype(int)
            for k in np.unique(b):
                i = b == k; ti, r = t[i], y[i] / np.median(y[i]) - 1
                if i.sum() < (100 if ex == 20 else 40): continue
                for _ in range(3): s = 1.4826 * np.median(np.abs(r - np.median(r))); g = np.abs(r - np.median(r)) < 4.5 * s; ti, r = ti[g], r[g]
                r = r - r.mean(); p = 2 * np.pi * np.mod(F0 * ti, 1); p2 = 2 * np.pi * np.mod(F0 / 2 * ti, 1)
                w.writerow([sec, ex, '%.6f' % ti.mean(), len(ti), '%.6f' % r.std()] + ['%.6f' % v for v in ((r * np.cos(p)).sum(), (r * np.sin(p)).sum(), (r * np.cos(p2)).sum(), (r * np.sin(p2)).sum())])
    # Gaia G: TCB to TDB
    R = [(float(x['tcb']), float(x['g_flux']), float(x['g_flux_error'])) for x in csv.DictReader(open(os.path.join(D, 'gaia.csv'))) if x['g_flux'] not in ('', 'nan')]; m = np.median([r[1] for r in R])
    with open(os.path.join(here, 'gaia_g.csv'), 'w', newline='') as o:
        w = csv.writer(o); w.writerow(['btjd_tdb', 'g_over_median', 'error'])
        for t, f, e in sorted(R): jd = t + 2455197.5; w.writerow(['%.6f' % (jd - 1.550519768e-8 * (jd - 2443144.5003725) - 2457000), '%.6f' % (f / m), '%.6f' % (e / m)])
    # ZTF: heliocentric UTC to barycentric TDB
    ra, de = np.radians(142.4315), np.radians(-17.5489); n = np.array([np.cos(de) * np.cos(ra), np.cos(de) * np.sin(ra), np.sin(de)])
    with open(os.path.join(here, 'ztf.csv'), 'w', newline='') as o:
        w = csv.writer(o); w.writerow(['band', 'btjd_tdb', 'mag', 'magerr'])
        for v in json.load(open(os.path.join(D, 'ztf.json'))).values():
            for p in v['lc']:
                if p.get('catflags', 0): continue
                tt = Time(p['mjd'], format='mjd', scale='utc').tdb; s = get_body_barycentric('sun', tt).xyz.to_value('au'); w.writerow([v['meta']['filter'], '%.6f' % (tt.jd - 2457000 + (n @ s) * 499.004784 / 86400), p['mag'], p['magerr']])
    # H-alpha, heliocentric velocity, 10 km/s steps, continuum from the red and blue ends set to 1, all at the resolution of the LP 787-49 spectrum
    C = 299792.458; V = np.arange(-1500, 1501, 10.); cols = {}
    for i, nm in STARS.items():
        h = fits.open(os.path.join(D, i + '.fits')); d = h[1].data; wl = d['WAVE'][0] * 10.; f = d['FLUX'][0].astype(float); R0 = h[0].header['SPEC_RES']; vb = 0. if h[0].header.get('SPECSYS') == 'BARYCENT' else h[0].header.get('HIERARCH ESO QC VRAD BARYCOR') or 0.
        g = (wl > 6400) & (wl < 6800); wl, f = wl[g], f[g]
        for _ in range(3):   # cosmic rays
            md = np.median(np.lib.stride_tricks.sliding_window_view(np.pad(f, 4, mode='edge'), 9), 1); r = f - md; f = np.where((r > 5 * 1.4826 * np.median(np.abs(r))), md, f)
        if R0 > 9100:
            s = 6563 / 2.3548 * np.sqrt(1 / 8935.**2 - 1 / R0**2) / np.median(np.diff(wl)); x = np.arange(-int(5 * s) - 1, int(5 * s) + 2); k = np.exp(-x * x / 2 / s / s); f = np.convolve(f, k / k.sum(), 'same')
        c = ((wl > 6405) & (wl < 6440)) | ((wl > 6700) & (wl < 6790)); f = f / np.polyval(np.polyfit(wl[c] - 6563, f[c], 1), wl - 6563); v = (wl * (1 + vb / C) / 6562.79 - 1) * C
        cols[nm] = [f[(v >= a - 5) & (v < a + 5)].mean() if ((v >= a - 5) & (v < a + 5)).any() else np.interp(a, v, f) for a in V]; print(nm, h[0].header.get('OBJECT'), h[0].header.get('DATE-OBS'), h[0].header.get('PROG_ID'), 'R', R0, 'SPECSYS', h[0].header.get('SPECSYS'), 'barycentric correction', vb)
    with open(os.path.join(here, 'halpha.csv'), 'w', newline='') as o:
        w = csv.writer(o); w.writerow(['velocity_km_s'] + list(cols))
        for j, a in enumerate(V): w.writerow(['%.0f' % a] + ['%.4f' % cols[k][j] for k in cols])
if __name__ == '__main__': main(sys.argv[1])
