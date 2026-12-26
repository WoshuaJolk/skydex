"""Brightness of the star, or how faint it must have been, on the single frames of the Isaac Newton Telescope (IGAPS image archive). Writes int_frames.csv.
Needs (not attached): the frames r<run>-4.fits.fz, linked by run and CCD number from www.igapsimages.org, and raw/igaps.csv as in plate_peaks.py.
Usage: int_frames.py <folder with the frames> [folder with igaps.csv]. Needs numpy, pandas, scipy, astropy."""
import sys, warnings, numpy as np, pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter, map_coordinates
warnings.filterwarnings('ignore')
FR = sys.argv[1]; raw = sys.argv[2] if len(sys.argv) > 2 else 'raw'; RA, DE = 283.241496, 7.293282; cat = pd.read_csv(f'{raw}/igaps.csv'); out = []
RUNS = dict(r=(406354, 406357, 622727, 622731, 687349, 687352, 899005, 1004215, 1004218), i=(406355, 406358, 687350, 687353, 1004216, 1004219))
X = np.c_[(cat.ra-RA)*np.cos(np.radians(DE)), cat.dec-DE]*3600; dist = np.hypot(*X.T)
for band, runs in RUNS.items():
    for run in runs:
        h = fits.open(f'{FR}/r{run}-4.fits.fz')[1]; w = WCS(h.header); ps = np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600; x0, y0 = map(float, w.all_world2pix(RA, DE, 0)); q = int(330/ps)
        a, b = max(0, int(x0)-q), max(0, int(y0)-q); im = h.data[b:int(y0)+q, a:int(x0)+q].astype(float); see = float(h.header.get('SEEING', 1.5))
        n = int(20/ps); ny, nx = im.shape; m = np.array([[np.nanmedian(im[y:y+n, x:x+n]) for x in range(0, nx, n)] for y in range(0, ny, n)]); yy, xx = np.mgrid[:ny, :nx]
        g = gaussian_filter(im-map_coordinates(m, [(yy-n/2)/n, (xx-n/2)/n], order=1, mode='nearest'), see/2.355/ps)            # best filter for a star of this width
        s = np.arange(-.6, .61, .3)/ps; peak = lambda x, y: max(map_coordinates(g, [[y+d], [x+c]], order=1)[0] for c in s for d in s)
        x, y = w.all_world2pix(cat.ra, cat.dec, 0); x, y = x-a, y-b; mag = cat[band].values; ok = np.isfinite(mag) & (mag > 14.5) & (mag < (19 if band == 'r' else 18)) & (dist > 3) & (x > 15) & (y > 15) & (x < nx-15) & (y < ny-15)
        ok &= np.array([k and not ((np.hypot(*(X-X[j]).T) < 5) & (np.arange(len(X)) != j) & ~(mag > mag[j]+2.5)).any() for j, k in enumerate(ok)])      # alone within 5 arcsec
        zp = mag[ok]+2.5*np.log10([max(peak(c, d), 1e-9) for c, d in zip(x[ok], y[ok])]); z = np.median(zp); sc = 1.4826*np.median(abs(zp-z))
        rng = np.random.default_rng(1); E = []                                                          # empty places: at least 3.5 arcsec from every catalogued star
        while len(E) < 400:
            p = rng.uniform(-150, 150, 2)
            if np.hypot(*(X-p).T).min() > 3.5: u, v = w.all_world2pix(RA+p[0]/3600/np.cos(np.radians(DE)), DE+p[1]/3600, 0); u, v = u-a, v-b; E += [peak(u, v)] if 9 < u < nx-9 and 9 < v < ny-9 else []
        md = np.median(E); sd = 1.4826*np.median(abs(E-md)); t = peak(x0-a, y0-b); S = (t-md)/sd
        out.append((run, str(h.header.get('DATE-OBS'))[:10], band, round(see, 2), int(ok.sum()), round(sc, 3), round(S, 1), round(z-2.5*np.log10(t), 2) if S > 5 else np.nan, round(z-2.5*np.log10(5*sd), 1))); print(out[-1], flush=True)
pd.DataFrame(out, columns='run,date,band,seeing_arcsec,comparison_stars,scatter_mag,target_sigma,mag,limit_5sigma_mag'.split(',')).sort_values(['date', 'run']).to_csv('int_frames.csv', index=False)
