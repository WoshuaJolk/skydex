"""Shared settings and pixel photometry for TIC 231295289."""
import glob, os, sys, warnings
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS

warnings.filterwarnings("ignore")

RA, DEC = 44.90719, -48.96491              # J2000 degrees, TESS Input Catalog
GAIA_ID = 4748986643889357824
BTJD0 = 2457000.0                          # BTJD = BJD - 2457000
GAIA0 = 2455197.5                          # Gaia epoch times count days from J2010
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
FIGS = os.path.join(HERE, "..", "figures")
WORK = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "work")
for d in (DATA, FIGS, WORK):
    os.makedirs(d, exist_ok=True)


def load_sector(path):
    """Read one TESScut file. Returns time, sky-subtracted cube, pixel distances, sky, raw median image."""
    with fits.open(path) as h:
        d = h[1].data
        t, cube, q = d["TIME"].astype(float), d["FLUX"].astype(float), d["QUALITY"].copy()
        x, y = [float(v) for v in WCS(h[2].header).all_world2pix(RA, DEC, 0)]
    ok = (q == 0) & np.isfinite(t) & np.isfinite(cube).all((1, 2)) & (cube.sum((1, 2)) > 0)
    return t[ok], cube[ok], x, y


def geometry(cube, x, y):
    """Distance of every pixel from the star, and the mask of faint pixels used as sky."""
    med = np.median(cube, 0)
    yy, xx = np.mgrid[:med.shape[0], :med.shape[1]]
    r = np.hypot(xx - x, yy - y)
    return r, (r > 3) & (med < np.percentile(med[r > 3], 35))


def sectors():
    """{sector number: path of its cutout}"""
    out = {}
    for f in sorted(glob.glob(os.path.join(WORK, "tess", "s*", "*.fits"))):
        out[int(os.path.basename(os.path.dirname(f))[1:])] = f
    if not out:
        sys.exit("No TESS cutouts found. Run 1_download.py first.")
    return out
