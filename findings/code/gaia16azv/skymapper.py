"""Brightness at the place of Gaia16azv on SkyMapper DR4 images; writes skymapper.csv and skymapper_cutouts.csv.
Run: uv run --with numpy,astropy,photutils,scipy python skymapper.py PS1.tsv IMAGE.fits [IMAGE.fits ...]
IMAGE.fits: cut-outs of 0.1 degree, https://api.skymapper.nci.org.au/public/siap/dr4/get_image?image=NAME&format=fits&pos=95.20962,-8.49844&size=0.1,0.1 (NAME: see skymapper.csv)
PS1.tsv: Pan-STARRS1 DR1 within 4 arcmin (VizieR II/349, tab-separated, columns RAJ2000 DEJ2000 Nd imag iKmag zmag zKmag, comment lines removed)"""
import csv, os, sys, warnings
import numpy as np
from astropy.io import fits
from astropy.stats import sigma_clipped_stats
from astropy.wcs import WCS
from photutils.aperture import CircularAperture, CircularAnnulus, aperture_photometry
from scipy.ndimage import map_coordinates
warnings.filterwarnings('ignore')
RA, DEC, R, SIDE = 95.20962, -8.49844, 3.5, 20       # aperture radius in pixels of 0.497 arcsec; half size of the cut-outs
P = np.genfromtxt(sys.argv[1], delimiter='\t', names=True, dtype=float); rows, cuts = [], []
for f in sys.argv[2:]:
    h = fits.open(f)[0]; im, w, band = h.data.astype(float), WCS(h.header), h.header['FILTER'].strip(); m, mk = P[band + 'mag'], P[band + 'Kmag']; ny, nx = im.shape
    x, y = w.all_world2pix(P['RAJ2000'], P['DEJ2000'], 0); X, Y = map(float, w.all_world2pix(RA, DEC, 0)); inside = (x > 20) & (x < nx - 20) & (y > 20) & (y < ny - 20)
    def light(a, b):
        ring = CircularAnnulus((a, b), 11, 17).to_mask(method='center'); v = ring.multiply(im)[ring.data > 0]
        return aperture_photometry(im, CircularAperture((a, b), R))['aperture_sum'][0] - sigma_clipped_stats(v)[1] * np.pi * R * R
    k = inside & (m > 13.8) & (m < 17.8) & (P['Nd'] > 20) & (abs(m - mk) < .1); k &= np.array([((np.hypot(x - a, y - b) < 11) & (m < c + 2.5)).sum() <= 1 for a, b, c in zip(x, y, m)])
    zp = np.array([c + 2.5 * np.log10(max(light(a, b), 1)) for a, b, c in zip(x[k], y[k], m[k])]); z0 = np.median(zp); q = abs(zp - z0) < .2; z0 = np.median(zp[q])
    rng = np.random.default_rng(1); blank = []        # empty places in the same picture give the noise
    while len(blank) < 500:
        a, b = rng.uniform(20, nx - 20), rng.uniform(20, ny - 20)
        if (np.hypot(x[m < 19.5] - a, y[m < 19.5] - b) > 10).all() and np.hypot(a - X, b - Y) > 20: blank.append(light(a, b))
    blank = np.array(blank); noise = 1.4826 * np.median(abs(blank - np.median(blank))); c = light(X, Y); name = os.path.basename(f)[:-5]; mjd = h.header['MJD-OBS']
    rows.append([name, band, '%.3f' % mjd, '%.1f' % (mjd - 57602.883), '%g' % h.header['EXPTIME'], '%.0f' % c, '%.0f' % noise, '%.3f' % z0, q.sum(), '%.3f' % zp[q].std(), (blank >= c).sum()]); print(rows[-1])
    dx, dy = np.meshgrid(np.arange(-SIDE, SIDE + 1) * .497, np.arange(SIDE, -SIDE - 1, -1) * .497)      # north up, east left
    px, py = w.all_world2pix(RA - dx / 3600 / np.cos(np.radians(DEC)), DEC + dy / 3600, 0); s = map_coordinates(im - sigma_clipped_stats(im)[1], [py, px], order=1) / sigma_clipped_stats(im)[2]
    cuts += [[name, i] + ['%.1f' % v for v in r] for i, r in enumerate(s)]
csv.writer(open('skymapper.csv', 'w'), lineterminator='\n').writerows([['image', 'band', 'mjd', 'day', 'exposure_s', 'counts_at_place', 'noise_of_blank_places', 'zero_point', 'stars', 'star_scatter', 'blank_places_as_bright_of_500']] + rows)
csv.writer(open('skymapper_cutouts.csv', 'w'), lineterminator='\n').writerows([['image', 'row'] + ['c%d' % i for i in range(2 * SIDE + 1)]] + cuts)
