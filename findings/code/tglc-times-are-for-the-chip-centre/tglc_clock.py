"""Clock error of a TGLC light curve, and the repair. Needs numpy and astropy.

TGLC (files on MAST, sectors 1 to 55) gives every star on a chip the barycentric time of the chip centre, pixel (1068, 1024).
    error = TIME - right time = (direction of chip centre - direction of star) . Earth position / c        [seconds]
    right time = TIME - error / 86400                                                                       [days]
Use:  python tglc_clock.py hlsp_tglc_..._llc.fits          prints the error at the start, middle and end of the file
      python tglc_clock.py hlsp_tglc_..._llc.fits out.csv  also writes frame number, TIME and the right time
The Earth stands in for TESS, which stays within 1.4 light-seconds of it: this costs at most 0.2 s here."""
import csv, os, sys
import numpy as np
from astropy.time import Time
from astropy.coordinates import get_body_barycentric
C = 299792.458
GRID = np.arange(1310, 2830, .1)   # BTJD, sectors 1 to 55
EARTH = get_body_barycentric('earth', Time(2457000 + GRID, format='jd', scale='tdb')).xyz.to_value('km').T / C   # light-seconds
CHIPS = {(int(r['sector']), int(r['camera']), int(r['ccd'])): r for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'chips.csv')))}

def earth(btjd): return np.stack([np.interp(btjd, GRID, EARTH[:, i]) for i in range(3)], -1)
def unit(ra, dec): a, d = np.radians(ra), np.radians(dec); return np.stack([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)], -1)
def centre(sector, camera, ccd): r = CHIPS[sector, camera, ccd]; return float(r['ra_centre']), float(r['dec_centre'])
def error(sector, camera, ccd, ra, dec, btjd):
    """seconds by which the TGLC time is late (negative: early)"""
    return earth(np.asarray(btjd, float)) @ (unit(*centre(sector, camera, ccd)) - unit(ra, dec))

if __name__ == '__main__':
    from astropy.io import fits
    if '_v1_' not in os.path.basename(sys.argv[1]): sys.exit('made for version 1 files (_v1_ in the name); a later version may already be repaired')
    with fits.open(sys.argv[1]) as h: H = h[0].header; t = np.array(h[1].data['time'], float); k = np.array(h[1].data['cadence_num'])
    e = error(int(H['SECTOR']), int(H['CAMERA']), int(H['CCD']), H['RA_OBJ'], H['DEC_OBJ'], t); g = np.where(np.isfinite(t))[0]
    print(f"sector {H['SECTOR']} camera {H['CAMERA']} CCD {H['CCD']}: TIME is off by", ', '.join(f'{e[i]:+.1f} s at {t[i]:.2f}' for i in (g[0], g[len(g) // 2], g[-1])))
    if len(sys.argv) > 2:
        with open(sys.argv[2], 'w') as f: f.write('frame,time_as_published,time_corrected\n' + ''.join(f'{a},{b:.8f},{c:.8f}\n' for a, b, c in zip(k[g], t[g], (t - e / 86400)[g])))
