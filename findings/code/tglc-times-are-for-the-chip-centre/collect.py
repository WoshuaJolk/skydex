"""From the FITS files to the tables: pairs.csv (stars with a TGLC and a TESS-SPOC file in the same sector), stars.csv (all TGLC files read), oneframe.csv (time at the same frame number, all stars of a chip).
usage: collect.py <folder with tglc/sNNNN/*.fits and tess-spoc/sNNNN/*.fits>. Needs numpy, astropy."""
import csv, glob, re, sys, warnings; warnings.filterwarnings('ignore')
import numpy as np
from astropy.io import fits
from tglc_clock import error
L = sys.argv[1]; P = csv.writer(open('pairs.csv', 'w')); S = csv.writer(open('stars.csv', 'w'))
P.writerow('sector camera ccd tic gaia_dr3 ra dec exposures error_mean error_min error_max left_mean left_absmax'.split() + [x + str(i) for i in range(1, 6) for x in ('tglc_time', 'spoc_time')])
S.writerow('sector camera ccd gaia_dr3 ra dec exposures time_first time_middle time_last chipmates largest_gap_s'.split())
def read(f, cols):
    with fits.open(f, memmap=False) as h: return h[0].header, [np.array(h[1].data[c], float) for c in cols]
for s in range(1, 56):
    spoc = {}
    for f in sorted(glob.glob(f'{L}/tess-spoc/s{s:04d}/*.fits')):
        H, (t, k) = read(f, ('TIME', 'CADENCENO')); ok = np.isfinite(t); spoc[int(H['TICID'])] = t[ok], k[ok]
    rows = []; clock = {}
    for f in sorted(glob.glob(f'{L}/tglc/s{s:04d}/*.fits')):
        H, (t, k) = read(f, ('time', 'cadence_num')); ok = np.isfinite(t); t, k = t[ok], k[ok]; c = (s, H['CAMERA'], H['CCD']); g = re.search(r'gaiaid-(\d+)', f)[1]; tic = int(H['TICID']); ra, de = H['RA_OBJ'], H['DEC_OBJ']
        for a, b in zip(k.astype(int), t): v = clock.setdefault((c, a), [b, b]); v[0] = min(v[0], b); v[1] = max(v[1], b)
        rows.append((c, g, ra, de, len(t), t[0], t[len(t) // 2], t[-1]))
        if tic in spoc:
            T, K = spoc[tic]; _, i, j = np.intersect1d(k, K, return_indices=True); d = (t[i] - T[j]) * 86400; r = d - error(*c, ra, de, t[i]); q = np.linspace(0, len(d) - 1, 5).astype(int)
            P.writerow([*c, tic, g, ra, de, len(d)] + ['%.3f' % x for x in (d.mean(), d.min(), d.max(), r.mean(), abs(r).max())] + [x for a in q for x in ('%.8f' % t[i][a], '%.8f' % T[j][a])])
    for r in rows: S.writerow([*r[0], *r[1:5], *('%.5f' % x for x in r[5:]), sum(x[0] == r[0] for x in rows) - 1, '%.6f' % max((v[1] - v[0]) * 86400 for (c, a), v in clock.items() if c == r[0])])
    print(s, len(rows), len(spoc), flush=True)
