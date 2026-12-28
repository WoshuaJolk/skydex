"""One check of the zero level in Swift/BAT: a neutron star that is known to be hidden in every orbit, IGR J16418-4532 = SWIFT J1641.9-4531.
Eclipses from Coley et al. 2015 (arXiv:1506.03051, table 1): period 3.73880 d, middle MJD 55087.714, 0.175 of the orbit.
usage: bat_zero.py OUT.csv BAT_157m_eight_band_snapshot_SWIFT_J1641.9-4531.lc.gz"""
import sys, numpy as np
from astropy.io import fits
from eclipse import ratio
P, T0, HALF, REF = 3.73880, 55087.714, 0.175 * 3.73880 / 2, 6.704          # REF: IGR J16194-2810 outside its window, 1e-5 count/s (bat_controls.csv)
with fits.open(sys.argv[2], memmap=False) as h:
    d = h[1].data; t = 51910 + (np.asarray(d['TIME'], float) + np.asarray(d['TIME_STOP'], float)) / 2 / 86400
    y = np.asarray(d['RATE'], float)[:, :4].sum(1) * 1e5; s = np.sqrt((np.asarray(d['RATE_ERR'], float)[:, :4] ** 2).sum(1)) * 1e5; g = np.asarray(d['EXPOSURE'], float) * np.asarray(d['PCODEFR'], float)
g = np.where(np.isfinite(g) & (g > 0), g, np.nanmedian(g)); q = np.empty(len(g), int); q[np.argsort(g)] = np.arange(len(g)) * 50 // len(g)
ok = np.isfinite(y + s) & (s > 0.5 * np.array([np.median(s[q == i]) for i in range(50)])[q]); t, y, w = t[ok], y[ok], 1 / s[ok] ** 2      # same cut as bat_tables.py
ph = np.abs((t - T0 + P / 2) % P - P / 2); o = ph > 0.2 * P; out = (w * y)[o].sum() / w[o].sum(); L = ['half_width_d,cycles,in_eclipse_1e5,err,err_from_cycles,out_1e5,of_own_flux,of_IGR_J16194_normal_flux,err_from_cycles_same_unit']
for f in (1, .8, .6):
    i = ph < f * HALF; a, e = (w * y)[i].sum() / w[i].sum(), w[i].sum() ** -.5; u, c = np.unique(np.round((t[i] - T0) / P), return_inverse=True); S, E = np.bincount(c, (w * y)[i]), np.bincount(c, w[i])
    k = np.random.default_rng(1).integers(0, len(u), (3000, len(u))); b = (S[k].sum(1) / E[k].sum(1)).std(); L.append('%.3f,%d,%.2f,%.2f,%.2f,%.2f,%.3f,%.2f,%.2f' % (f * HALF, len(u), a, e, b, out, a / out, a / REF, b / REF))
open(sys.argv[1], 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
