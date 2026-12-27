"""From the 25 public SDSS DR20 spectrum files of the star to the three tables here. Needs numpy, astropy and the files listed in files.txt.
usage: python build_tables.py FOLDER_WITH_THE_FITS_FILES"""
import glob, sys, warnings
import numpy as np
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import SkyCoord, EarthLocation
import astropy.units as u
from astropy.utils import iers
warnings.filterwarnings('ignore'); iers.conf.auto_download = False; iers.conf.iers_degraded_accuracy = 'ignore'

APO = EarthLocation.from_geodetic(-105.820417, 32.780361, 2788)
STAR = SkyCoord(170.45311, 10.659458, unit='deg')
rows = []
for name in sorted(glob.glob(sys.argv[1] + '/**/spec-*.fits', recursive=True)):
    for hdu in fits.open(name, memmap=False)[2:]:
        if getattr(hdu, 'columns', None) is None or hdu.header.get('TAI-BEG') is None: continue
        d, h = hdu.data, hdu.header
        w = 10 ** np.asarray(d['LOGLAM'], float); f = np.asarray(d['FLUX'], float); v = np.asarray(d['IVAR'], float)
        ok = np.isfinite(f) & (v > 0)
        rows.append((h['TAI-BEG'] + h['EXPTIME'] / 2, int(h['EXPOSURE']), w[ok], f[ok], v[ok], np.median(np.diff(w))))
t = Time(np.array([r[0] for r in rows]) / 86400, format='mjd', scale='tai', location=APO)
bjd = (t.tdb + t.light_travel_time(STAR)).mjd
order = np.argsort(bjd)

def binned(w, f, v, lo, hi, step):
    n = int(round((hi - lo) / step)); j = np.floor((w - lo) / step).astype(int); k = (j >= 0) & (j < n)
    V = np.bincount(j[k], v[k], n); F = np.bincount(j[k], (f * v)[k], n) / np.maximum(V, 1e-30)
    return F, np.where(V > 0, np.maximum(V, 1e-30) ** -.5, 0)

def band(w, f, v, lo, hi):          # photon-weighted mean flux in a band, its error
    k = (w >= lo) & (w <= hi); q = w[k]; return (f[k] * q).sum() / q.sum(), np.sqrt((q ** 2 / v[k]).sum()) / q.sum(), k.sum()

out = open('exposures.csv', 'w'); out.write('exposure,mjd_bjd_tdb,green_4100_5500,green_error,red_5700_7300,red_error\n')
tab = {k: open(k, 'w') for k in ('wide_15A.csv', 'dips_5A.csv')}
spec = {'wide_15A.csv': (3900, 8205, 15), 'dips_5A.csv': (7080, 7600, 5)}
for k, (a, b, s) in spec.items(): tab[k].write('exposure,quantity,' + ','.join('%g' % x for x in np.arange(a + s / 2, b, s)) + '\n')
for i in order:
    _, e, w, f, v, _ = rows[i]
    g, eg, _ = band(w, f, v, 4100, 5500); r, er, _ = band(w, f, v, 5700, 7300)
    out.write('%d,%.5f,%.3f,%.3f,%.3f,%.3f\n' % (e, bjd[i], g, eg, r, er))
    for k, (a, b, s) in spec.items():
        F, E = binned(w, f, v, a, b, s)
        tab[k].write('%d,flux,' % e + ','.join('%.2f' % x for x in F) + '\n'); tab[k].write('%d,error,' % e + ','.join('%.3f' % x for x in E) + '\n')
print(len(rows), 'exposures')
