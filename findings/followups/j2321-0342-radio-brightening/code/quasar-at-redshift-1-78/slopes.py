"""VLASS's own slope between 2 and 4 GHz (the map "alpha" of the finer processing) at the source.
Needs numpy, astropy and the maps, saved as vlass/se2.1.image.pbcor.tt0.fits, vlass/se2.1.alpha.fits and the same for 3.1 in the working folder (names in the README). Run: python3 slopes.py"""
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS

for e in ('2.1', '3.1'):
    m = {}
    for k in ('image.pbcor.tt0', 'alpha'):
        h = [x for x in fits.open('vlass/se%s.%s.fits' % (e, k)) if x.data is not None][0]
        m[k] = np.squeeze(h.data), h.header
    light, head = m['image.pbcor.tt0']
    slope = m['alpha'][0]
    x, y = WCS(head).celestial.world_to_pixel_values(350.3324037, -3.7116053)
    i, j = int(round(float(y))), int(round(float(x)))
    a = np.unravel_index(np.nanargmax(light[i - 4:i + 5, j - 4:j + 5]), (9, 9))
    i, j = i - 4 + a[0], j - 4 + a[1]
    Y, X = np.indices(light.shape)
    near = (np.hypot(Y - i, X - j) < 8) & (light > light[i, j] / 2) & np.isfinite(slope)
    print('%s, %s: brightest pixel %.1f mJy, slope %+.2f. In the %d pixels over half of that: mean %+.2f, scatter %.2f' % (
        e, head['DATE-OBS'][:10], light[i, j] * 1e3, slope[i, j], near.sum(), np.average(slope[near], weights=light[near]), slope[near].std()))
