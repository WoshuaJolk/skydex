"""Makes tess.csv from TESSCut cut-outs (15 x 15 pixels, sectors 11, 38, 65) around RA 224.240995, Dec -30.926377.
usage: python prepare_tess.py CUTOUT_11.fits CUTOUT_38.fits CUTOUT_65.fits    (needs numpy, astropy)
Light: sum of the 3 x 3 pixels around the star minus 9 times the median of the pixels 4 to 7 pixels away, after the median frame is removed.
Then a running median (0.8 days) is removed. Times: the cut-out's own Sun correction is for another place on the detector, so it is undone and
the correction for this star is applied (observer taken at the Earth's centre: error below 1.5 s). Result: BJD(TDB), mid-exposure."""
import sys, numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from astropy.time import Time
from astropy.coordinates import SkyCoord, get_body_barycentric
RA, DEC = 224.240995, -30.926377
u = SkyCoord(RA, DEC, unit='deg').cartesian.xyz.value
print('sector,bjd_tdb,flux_e_per_s')
for s, fn in zip((11, 38, 65), sys.argv[1:4]):
    h = fits.open(fn); d = h[1].data; t = d['TIME'].astype(float); f = d['FLUX'].astype(float); w = WCS(h[2].header)
    x, y = map(float, w.all_world2pix(RA, DEC, 0)); ny, nx = f.shape[1:]; yy, xx = np.mgrid[:ny, :nx]; r = np.hypot(xx - x, yy - y)
    ok = (d['QUALITY'] == 0) & np.isfinite(t) & np.isfinite(f).all((1, 2)); t, f, tc = t[ok], f[ok], d['TIMECORR'].astype(float)[ok]
    f = f - np.median(f, 0)
    b = np.median(f[:, (r > 4) & (r < 7)], 1); xi, yi = round(x), round(y); a = f[:, yi-1:yi+2, xi-1:xi+2].sum((1, 2)) - 9*b
    raw = t - tc; e = get_body_barycentric('earth', Time(raw + 2457000, format='jd', scale='tdb')).xyz.to('AU').value; t = raw + (e.T @ u)*499.004784/86400
    med = np.array([np.median(a[np.searchsorted(t, q-.4):np.searchsorted(t, q+.4)]) for q in t]); q = a - med
    # frames with much scattered light: background far from its usual value; then single outliers
    k = np.abs(b - np.median(b)) < 8*1.4826*np.median(np.abs(b - np.median(b))) + 3
    sd = 1.4826*np.median(np.abs(q[k])); k &= np.abs(q) < 6*sd
    print(f'sector {s}: {k.sum()} of {len(d)} frames used, scatter {sd:.2f} e/s, star at pixel ({x:.2f}, {y:.2f}); time change {np.median(t-raw-tc)*86400:.0f} s', file=sys.stderr)
    for i in np.flatnonzero(k): print(f'{s},{t[i]+2457000:.5f},{q[i]:.2f}')
