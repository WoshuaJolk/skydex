"""Is the TIME column wrong, or the frame number? Slide the TGLC brightness of a variable star over its TESS-SPOC brightness, once by frame number and once by TIME. Writes flux_lags.csv (seconds; positive = TGLC late).
usage: match_flux.py <folder with tglc/sNNNN/*.fits and tess-spoc/sNNNN/*.fits>. Needs numpy, astropy, scipy.
Taken: star-sectors with smooth changes of at least 2% (standard deviation), and a lag measured to 6 s or better."""
import csv, glob, sys, warnings; warnings.filterwarnings('ignore')
import numpy as np
from astropy.io import fits
from scipy.interpolate import CubicSpline
L = sys.argv[1]; out = []
def lag(x, y, X, Y, unit):
    c = CubicSpline(X, Y); j = np.searchsorted(X, x); ok = (j > 0) & (j < len(X)); ok[ok] &= (X[j[ok]] - X[j[ok] - 1]) < 1.6 * np.median(np.diff(X)); x, y = x[ok], y[ok]; z = np.arange(-240, 241, 10.); v = []
    for l in z:   # scale, offset and slope free; worst tenth of the points left out
        A = np.column_stack([c(x - l / unit), np.ones(len(x)), x - x.mean()]); e = y - A @ np.linalg.lstsq(A, y, rcond=None)[0]; w = abs(e) < np.quantile(abs(e), .9); v.append(np.mean((y[w] - A[w] @ np.linalg.lstsq(A[w], y[w], rcond=None)[0]) ** 2))
    v = np.array(v); i = int(np.argmin(v))
    if i < 4 or i > len(z) - 5: return np.nan, np.nan
    p = np.polyfit(z[i - 4:i + 5], v[i - 4:i + 5], 2); return -p[1] / 2 / p[0], np.sqrt(v.min() / len(x) / p[0])
for r in csv.DictReader(open('pairs.csv')):
    s, tic = int(r['sector']), int(r['tic'])
    with fits.open(glob.glob(f'{L}/tess-spoc/s{s:04d}/*{tic:016d}*')[0], memmap=False) as h: D = h[1].data; T, K, Y = (np.array(D[c], float) for c in ('TIME', 'CADENCENO', 'SAP_FLUX')); ok = np.isfinite(T) & np.isfinite(Y) & (D['QUALITY'] == 0)
    T, K, Y = T[ok], K[ok], Y[ok] / np.nanmedian(Y[ok])
    if len(Y) < 300 or np.std(Y) < .02 or np.median(abs(np.diff(Y))) > .35 * np.std(Y): continue
    with fits.open(glob.glob(f"{L}/tglc/s{s:04d}/*gaiaid-{r['gaia_dr3']}-*")[0], memmap=False) as h: D = h[1].data; t, k, y = (np.array(D[c], float) for c in ('time', 'cadence_num', 'aperture_flux')); ok = np.isfinite(t) & np.isfinite(y) & (D['TESS_flags'] == 0)
    t, k, y = t[ok], k[ok], y[ok] / np.nanmedian(y[ok]); a, ea = lag(k, y, K, Y, np.median(np.diff(T)) * 86400); b, eb = lag(t, y, T, Y, 86400.)
    if ea <= 6 and eb <= 6: out.append((s, tic, np.std(Y), a, ea, b, eb, float(r['error_mean'])))
W = csv.writer(open('flux_lags.csv', 'w')); W.writerow('sector tic variation lag_by_frame err lag_by_time err time_column_error'.split())
for o in out: W.writerow([o[0], o[1], '%.3f' % o[2], *('%.1f' % x for x in o[3:])])
print(len(out))
