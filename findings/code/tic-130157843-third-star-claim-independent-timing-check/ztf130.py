"""Eclipse timings of TIC 130157843 from ZTF, one per observing season and band.

Times are converted to BJD_TDB (BTJD) with astropy (Palomar, barycentric light time).
The TESS template (from tim130.py) is slid in time; flux = a + b*(template-1) is fitted
per season and band, so depth differences between bands do not matter.
Usage: python ztf130.py <ztf.csv> <tim130_r2.0.json> <outdir>
"""
import sys, os, csv, json
import numpy as np
from astropy.time import Time
from astropy.coordinates import SkyCoord, EarthLocation
import astropy.units as u

ZC, TJ, OUT = sys.argv[1:4]
tj = json.load(open(TJ)); P, T0 = tj['P'], tj['T0']
xs, ys = np.array(tj['tmpl_phase']), np.array(tj['tmpl_flux'])
tm = lambda p: np.interp(p, xs, ys)
rows = [r for r in csv.DictReader(open(ZC)) if r['catflags'] == '0']
c = SkyCoord(117.148084 * u.deg, 29.685744 * u.deg)
pal = EarthLocation.of_site('Palomar') if False else EarthLocation.from_geodetic(-116.8650 * u.deg, 33.3563 * u.deg, 1712 * u.m)
mjd = np.array([float(r['mjd']) for r in rows])
tt = Time(mjd, format='mjd', scale='utc', location=pal)
bjd = (tt.tdb + tt.light_travel_time(c)).jd - 2457000.0
flux = 10 ** (-0.4 * np.array([float(r['mag']) for r in rows]))
band = np.array([r['filtercode'] for r in rows]); oid = np.array([r['oid'] for r in rows])


def phase(t, sh):
    return ((t - sh / 1440 - T0) / P + 0.25) % 1 - 0.25


grid = np.arange(-50, 50.01, 0.1)
season = np.floor((bjd + 2457000 - 2451544.5 - 200) / 365.25)   # seasons split in summer (RA 117 deg)
res = []
for s in np.unique(season):
    for key in np.unique(oid):
        m = (season == s) & (oid == key)
        if m.sum() < 40:
            continue
        t, f = bjd[m], flux[m] / np.median(flux[m])
        chi = []
        for sh in grid:
            x = tm(phase(t, sh)) - 1
            A = np.c_[np.ones_like(x), x]
            cc, *_ = np.linalg.lstsq(A, f - 1, rcond=None)
            chi.append(np.sum((f - 1 - A @ cc) ** 2))
        chi = np.array(chi); j = np.argmin(chi)
        # robust clip of outliers, then recompute
        x = tm(phase(t, grid[j])) - 1; A = np.c_[np.ones_like(x), x]
        cc, *_ = np.linalg.lstsq(A, f - 1, rcond=None); r = f - 1 - A @ cc
        k = np.abs(r) < 4 * 1.4826 * np.median(np.abs(r))
        t, f = t[k], f[k]
        chi = []; scl = []
        for sh in grid:
            x = tm(phase(t, sh)) - 1; A = np.c_[np.ones_like(x), x]
            cc, *_ = np.linalg.lstsq(A, f - 1, rcond=None); chi.append(np.sum((f - 1 - A @ cc) ** 2)); scl.append(cc[1])
        chi = np.array(chi); j = np.argmin(chi); n = len(t)
        chi = chi / (chi[j] / (n - 3))
        lo, hi = max(j - 40, 0), min(j + 41, len(grid))
        a, b, _ = np.polyfit(grid[lo:hi], chi[lo:hi], 2)
        # how many points fall inside eclipses (phase within 0.05 of 0 or 0.5)
        p = phase(t, grid[j]); nin = int(((np.abs(p) < 0.05) | (np.abs(p - 0.5) < 0.05)).sum())
        res.append(dict(season=int(s), oid=key, band=band[m][0], n=n, n_in_ecl=nin, t_mid=float(np.median(t)),
                        shift=float(-b / (2 * a)), err=float(1 / np.sqrt(a)), depth_scale=float(scl[j]),
                        edge=bool(j < 5 or j > len(grid) - 6)))
        r_ = res[-1]
        print(f"{2000 + r_['season']}/{r_['band']} {key[-4:]} n={n:4d} in-ecl={nin:3d} t={r_['t_mid']:8.1f} "
              f"shift={r_['shift']:7.2f}±{r_['err']:.2f} scale={r_['depth_scale']:.2f}{' EDGE' if r_['edge'] else ''}")
os.makedirs(OUT, exist_ok=True)
json.dump(res, open(os.path.join(OUT, 'ztf130.json'), 'w'), indent=1)
