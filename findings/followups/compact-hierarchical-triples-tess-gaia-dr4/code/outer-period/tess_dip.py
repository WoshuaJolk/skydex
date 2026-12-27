"""TESS sector 64 cut-out -> tess_dip.csv: python tess_dip.py cutout.fits
3x3-pixel aperture, sky from the faintest quarter of the pixels; the wave of the pair (6 harmonics) and a 5th-order
polynomial are fitted outside 1.2 d of the dip and removed. Neighbours' light in the aperture is not corrected."""
import sys, numpy as np
from astropy.io import fits
from orbit import P_IN
h = fits.open(sys.argv[1])[1].data; t = h['TIME']+2457000.0; F = np.nan_to_num(np.array(h['FLUX'], float))
ok = (h['QUALITY'] == 0) & np.isfinite(t) & (F.sum((1, 2)) > 0); t, F = t[ok], F[ok]; m = np.median(F, 0); c = m.shape[0]//2
ap = np.zeros(m.shape, bool); ap[c-1:c+2, c-1:c+2] = True
y = F[:, ap].sum(1)-np.median(F[:, m < np.percentile(m, 25)], 1)*ap.sum(); y /= np.median(y)
x = (t-t.mean())/14; w = 2*np.pi*(t-2460000)/P_IN
A = np.column_stack([x**k for k in range(6)]+[f(k*w) for k in range(1, 7) for f in (np.sin, np.cos)]); u = np.abs(t-2460063.0) > 1.2
for _ in range(6):
    p = np.linalg.lstsq(A[u], y[u], rcond=None)[0]; r = y-A@p; s = 1.4826*np.median(np.abs(r[u]-np.median(r[u]))); u &= np.abs(r) < 5*s
r = y/(A@p)-1; b = np.floor(t*72); out = [(t[b == k].mean(), r[b == k].mean(), (b == k).sum()) for k in np.unique(b) if abs(k/72-2460063) < 7]
np.savetxt('tess_dip.csv', out, fmt=['%.5f', '%.5f', '%d'], delimiter=',', header='bjd_tdb,relative_flux,images', comments='')
print(len(t), 'images, scatter', round(s, 5), 'rows', len(out))
