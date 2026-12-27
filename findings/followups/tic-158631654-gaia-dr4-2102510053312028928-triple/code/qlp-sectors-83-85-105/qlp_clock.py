"""Clock error of QLP light curves in sectors 83, 85 and 105, and the repair. Needs numpy and astropy.

QLP times refer to the Sun's barycentre: spacecraft time + (direction of the star) . (position of TESS) / c. In these files the position was wrong:
  sector 83, second orbit    axes of the Earth's orbit instead of the equator, on 13 chips. Right on camera 2 CCD 1 and camera 1 CCD 2. (Camera 1 CCD 1: no second-orbit data in the files read.)
  sector 85, second orbit    the same, on cameras 2 and 4. Right on cameras 1 and 3.
  sector 105 (v01), all      a fixed vector 9 light-seconds long instead of about 510, on all 16 chips.
The first kind of fault is the one MAST describes for sectors 74 to 79. Files of version 1 (v01) as downloaded in November and December 2026; the archive has announced repaired files, which must not be repaired twice.
Use:  python qlp_clock.py hlsp_qlp_tess_ffi_s0085-..._llc.fits [out.csv]"""
import os, sys
import numpy as np
from astropy.time import Time
from astropy.coordinates import get_body_barycentric
C = 299792.458; _t = np.arange(3540, 4240, .05); _E = get_body_barycentric('earth', Time(2457000 + _t, format='jd', scale='tdb')).xyz.to_value('km').T / C   # light-seconds
OB = np.radians(23.4392911); TO_ECLIPTIC = np.array([[1, 0, 0], [0, np.cos(OB), np.sin(OB)], [0, -np.sin(OB), np.cos(OB)]]); S105 = np.array([-5.35, 7.29, 2.05])   # fitted to the 43 stars
def earth(t): return np.stack([np.interp(t, _t, _E[:, i]) for i in range(3)], -1)
def unit(ra, dec): a, d = np.radians(ra), np.radians(dec); return np.array([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)])
def used(sector, camera, ccd, t):
    e = earth(t); second = {83: 3571.8, 85: 3623.3}
    if sector == 105: return np.broadcast_to(S105, e.shape)
    if (sector == 83 and (camera, ccd) not in ((2, 1), (1, 2))) or (sector == 85 and camera in (2, 4)): return np.where((t > second[sector])[..., None], e @ TO_ECLIPTIC.T, e)
    return e
def error(sector, camera, ccd, ra, dec, btjd):
    """seconds by which the QLP time is late (negative: early); right time = TIME - error / 86400"""
    t = np.asarray(btjd, float); g = t
    for _ in range(4): x = (used(sector, camera, ccd, g) - earth(g)) @ unit(ra, dec); g = t - x / 86400
    return x
if __name__ == '__main__':
    from astropy.io import fits
    if '_v01_' not in os.path.basename(sys.argv[1]): sys.exit('made for version 1 files (_v01_ in the name); a later version may already be repaired')
    with fits.open(sys.argv[1]) as h: H = h[0].header; t = np.array(h[1].data['TIME'], float); k = np.array(h[1].data['CADENCENO'])
    if int(H['SECTOR']) not in (83, 85, 105): sys.exit('only for sectors 83, 85 and 105')
    ok = np.isfinite(t); t, k = t[ok], k[ok]; e = error(int(H['SECTOR']), int(H['CAMERA']), int(H['CCD']), H['RA_OBJ'], H['DEC_OBJ'], t); print(f"sector {H['SECTOR']} camera {H['CAMERA']} CCD {H['CCD']}: TIME is off by {e.min():+.1f} to {e.max():+.1f} s")
    if len(sys.argv) > 2: open(sys.argv[2], 'w').write('frame,time_as_published,time_corrected\n' + ''.join(f'{a},{b:.8f},{c:.8f}\n' for a, b, c in zip(k, t, t - e / 86400)))
