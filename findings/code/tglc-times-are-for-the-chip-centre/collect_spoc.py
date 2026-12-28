"""From the FITS files to two more tables. spoc_frames.csv: SPOC's own times and light-travel corrections (3 exposures of each TESS-SPOC file, sectors 14 to 55; 40 of each 2-minute file, sectors 1 to 13).
early.csv: 3 exposures of each TGLC file of sectors 1 to 13, where no TESS-SPOC file exists.
usage: collect_spoc.py <folder with tglc/sNNNN, tess-spoc/sNNNN and spoc/sNNNN>. Needs numpy, astropy."""
import csv, glob, re, sys, warnings; warnings.filterwarnings('ignore')
import numpy as np
from astropy.io import fits
L = sys.argv[1]; A = csv.writer(open('spoc_frames.csv', 'w')); A.writerow('sector kind tic ra dec frame time correction_s'.split()); B = csv.writer(open('early.csv', 'w')); B.writerow('sector camera ccd gaia_dr3 ra dec'.split() + [x + str(i) for i in (1, 2, 3) for x in ('frame', 'time')])
def read(f, cols):
    with fits.open(f, memmap=False) as h: x = [np.array(h[1].data[c], float) for c in cols]; ok = np.all(np.isfinite(x), 0); return h[0].header, [v[ok] for v in x]
for s in range(1, 56):
    for f in sorted(glob.glob(f"{L}/{'spoc' if s < 14 else 'tess-spoc'}/s{s:04d}/*.fits")):
        H, (t, c, k) = read(f, ('TIME', 'TIMECORR', 'CADENCENO'))
        for i in np.linspace(0, len(t) - 1, 40 if s < 14 else 3).astype(int): A.writerow([s, '2-minute' if s < 14 else 'full-frame', H['TICID'], '%.5f' % H['RA_OBJ'], '%.5f' % H['DEC_OBJ'], int(k[i]), '%.8f' % t[i], '%.3f' % (c[i] * 86400)])
    for f in sorted(glob.glob(f'{L}/tglc/s{s:04d}/*.fits')) if s < 14 else []:
        H, (t, k) = read(f, ('time', 'cadence_num')); B.writerow([s, H['CAMERA'], H['CCD'], re.search(r'gaiaid-(\d+)', f)[1], '%.5f' % H['RA_OBJ'], '%.5f' % H['DEC_OBJ']] + [x for i in np.linspace(0, len(t) - 1, 3).astype(int) for x in (int(k[i]), '%.8f' % t[i])])
