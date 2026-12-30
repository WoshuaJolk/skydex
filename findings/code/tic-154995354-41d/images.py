"""Reads the TESS images fetched by get_images.py. Used by make_light_curve.py and position.py."""
import os, json, warnings, numpy as np
from astropy.io import fits
from astropy.wcs import WCS
warnings.filterwarnings("ignore"); STAR = json.load(open("star.json"))
def mad(x): return 1.4826 * np.median(np.abs(x - np.median(x)))
def moved(ra, dec, pmra, pmdec, year):
    """place on the sky in a given year, from the place in 2016.0 and the motion in mas per year"""
    d = dec + pmdec / 3.6e6 * (year - 2016); return ra + pmra / 3.6e6 * (year - 2016) / np.cos(np.radians(dec)), d
def load(folder, sector, everything=False):
    """-> images (rows, columns, times), times (BJD_TDB - 2457000), column and row of the star in the image; everything=True: also year and the function that turns the sky into pixels"""
    h = fits.open(os.path.join(folder, "tic%d_s%04d.fits" % (STAR["tic"], sector))); d = h[1].data; a = np.moveaxis(np.asarray(d["FLUX"], float), 0, 2); t = np.asarray(d["TIME"], float); q = np.asarray(d["QUALITY"], int)
    ok = np.isfinite(t) & ((q & 31423) == 0) & np.isfinite(a.sum((0, 1))) & (a.sum((0, 1)) != 0); a, t = a[:, :, ok], t[ok]; year = 2015 + (np.median(t) - 22.5) / 365.25; w = WCS(h[2].header); sky = lambda ra, dec: np.array(w.all_world2pix(ra, dec, 0), float); x, y = sky(*moved(STAR["ra"], STAR["dec"], STAR["pmra"], STAR["pmdec"], year))
    return (a, t, float(x), float(y), year, sky) if everything else (a, t, float(x), float(y))
