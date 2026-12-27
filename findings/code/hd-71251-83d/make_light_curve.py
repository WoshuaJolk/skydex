"""Light of HD 71251 in TESS sector 88 (January and February 2025), from the public full-frame images (TESScut service of MAST).

Writes tess_sector88.csv: half-hour medians. Usage: python3 make_light_curve.py [downloaded cut-out]
"""
import io, os, sys, urllib.request, zipfile
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS

HERE = os.path.dirname(os.path.abspath(__file__)); RA, DEC = 126.55049, -5.75225
if len(sys.argv) > 1: cube = fits.open(sys.argv[1])
else:
    url = 'https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=%f&dec=%f&y=15&x=15&sector=88' % (RA, DEC)
    pack = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'python-research'}), timeout=300).read()))
    cube = fits.open(io.BytesIO(pack.read([n for n in pack.namelist() if n.endswith('.fits')][0])))
d = cube[1].data; time, flag, pixels = (np.asarray(d[k], float) for k in ('TIME', 'QUALITY', 'FLUX'))
x, y = WCS(cube[2].header, naxis=2).all_world2pix([[RA, DEC]], 0)[0]; row, col = np.mgrid[:pixels.shape[1], :pixels.shape[2]]; far = np.hypot(col - x, row - y)
sky = np.nanmedian(pixels[:, far > 6], axis=1); light = np.nansum(pixels[:, far < 3.1], axis=1) - sky * (far < 3.1).sum()
good = np.isfinite(time) & (flag == 0) & (light > 0); time, light, sky = time[good], light[good] / np.median(light[good]), sky[good]
slot = np.floor(time * 48).astype(int)
with open(os.path.join(HERE, 'tess_sector88.csv'), 'w', newline='\n') as f:
    f.write('btjd,relative_flux,sky\n')
    for k in np.unique(slot):
        j = slot == k
        if j.sum() > 3: f.write('%.4f,%.6f,%.1f\n' % (time[j].mean(), np.median(light[j]), np.median(sky[j])))
print('written')
