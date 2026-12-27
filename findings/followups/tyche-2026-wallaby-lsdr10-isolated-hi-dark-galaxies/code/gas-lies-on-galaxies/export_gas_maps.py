"""WALLABY gas maps (moment 0) as a table of offsets from the posted position. usage: python export_gas_maps.py FOLDER > gas_maps.csv
FOLDER holds the mom0 and mom1 files of the sources named below, from ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/data/pub/WALLABY/"""
import sys, numpy as np, warnings
from astropy.io import fits
from astropy.wcs import WCS
warnings.filterwarnings('ignore')
F = [('J123905-022950', 'WALLABY_J123905-022950_NGC_4636_TR1', 189.774604, -2.497272),
     ('J130810+044441', 'WALLABY_J130810+044441_NGC_4808_TR1', 197.043351, 4.744826)]
print('cloud,map,east_arcsec,north_arcsec,gas_percent_of_peak,cz_km_s')
for cloud, name, ra, dec in F:
    h = fits.open(f'{sys.argv[1]}/{name}_mom0.fits')[0]
    m = np.nan_to_num(np.squeeze(h.data).astype(float))
    v = np.squeeze(fits.open(f'{sys.argv[1]}/{name}_mom1.fits')[0].data).astype(float)
    if np.nanmedian(v) > 1e6: v = 299792.458*(1420405751.768/v-1)
    y, x = np.nonzero(m > 0)
    r, d = WCS(h.header).celestial.wcs_pix2world(x, y, 0)
    e = (r-ra)*np.cos(np.radians(dec))*3600; n = (d-dec)*3600
    for a, b, i, j in zip(e, n, y, x):
        print(f"{cloud},{name},{a:.1f},{b:.1f},{100*m[i, j]/m.max():.1f},{v[i, j]:.0f}" if np.isfinite(v[i, j]) else f"{cloud},{name},{a:.1f},{b:.1f},{100*m[i, j]/m.max():.1f},")
