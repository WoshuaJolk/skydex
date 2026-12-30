"""Check the six additional reduced TESS series using local MAST cutouts."""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import median_filter

HERE = Path(__file__).resolve().parent
CENTRES = {"4607": (267.076812, 34.326106), "8588": (176.040792, 60.508611)}


def mad_sigma(x):
    return 1.4826 * np.median(np.abs(x - np.median(x)))


def extract(path, centre):
    with fits.open(path) as hdus:
        data = hdus[1].data
        x, y = WCS(hdus[2].header).all_world2pix([centre], 0)[0]
        t = data["TIME"].astype(float)
        flux = data["FLUX"].astype(float)
        keep = np.isfinite(t) & np.isfinite(flux).all(axis=(1, 2)) & (data["QUALITY"] == 0)
    t, flux = t[keep], flux[keep]
    median = np.median(flux, axis=0)
    yy, xx = np.indices((7, 7))
    radius = np.hypot(xx - x, yy - y)
    outer = radius > 2.75
    sky = outer & (median < np.median(median[outer]))
    bg = np.median(flux[:, sky], axis=1)
    pixels = flux - bg[:, None, None]
    aperture = radius < 1.4
    total = pixels[:, aperture].sum(axis=1)
    width = max(7, int(0.72 / np.median(np.diff(t))) // 2 * 2 + 1)
    residual = total - median_filter(total, width, mode="nearest")
    use = ((np.abs(residual - np.median(residual)) < 8 * mad_sigma(residual)) &
           (np.abs(bg - np.median(bg)) < 8 * max(1., mad_sigma(bg))))
    t = t[use]
    series = pd.DataFrame(pixels[use][:, aperture], index=pd.to_timedelta(t, unit="D"))
    trend = series.rolling("18h", center=True, min_periods=5).median()
    return t, (series - trend).to_numpy().sum(axis=1)


if __name__ == "__main__":
    tables = ["sectors4607.csv", "sector80.csv", "sectors8588.csv"]
    series = pd.concat([pd.read_csv(HERE / p) for p in tables]).groupby("series")
    assert len(series) == 6
    for name, ref in series:
        t, y = extract(Path(sys.argv[1]) / (name + ".fits"), CENTRES[name[:4]])
        np.testing.assert_allclose(t, ref.time_d, rtol=0, atol=1e-9)
        np.testing.assert_allclose(y, ref.value, rtol=6e-7, atol=1e-8)
        print(name, len(t), "reproduced")
