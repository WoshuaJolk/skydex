"""H-alpha in one SDSS 'lite' spectrum. Run: uv run --with numpy,scipy,astropy python measure_halpha.py FILE.fits [...]
The files are public: SDSS DR20, spectro/boss/redux/v6_2_1/spectra/daily/lite/<field group>/<field>/<mjd>/<name in sdss_halpha.csv>"""
import sys
import numpy as np
from astropy.io import fits
from scipy.optimize import curve_fit


def measure(path):
    h = fits.open(path, memmap=False)[1].data
    c = {x.lower(): x for x in h.names}
    w = 10 ** np.asarray(h[c['loglam']], float)                       # vacuum wavelength, angstrom
    y, iv = np.asarray(h[c['flux']], float), np.asarray(h[c['ivar']], float)
    ok = (iv > 0) & np.isfinite(y)
    a, b, m = ok & (w > 6480) & (w < 6535), ok & (w > 6595) & (w < 6650), ok & (abs(w - 6564.6) < 18)
    if a.sum() < 30 or b.sum() < 30 or m.sum() < 20:
        return None
    ya, yb = np.median(y[a]), np.median(y[b])
    if ya <= 0 or yb <= 0:
        return None
    f = y / (ya + (yb - ya) * (w - 6507.5) / 115)                     # divided by the neighbouring light
    dw = np.gradient(w)
    s = 1.4826 * np.median(abs(np.r_[f[a], f[b]] - 1))
    ew = ((1 - f) * dw)[m].sum()                                      # positive: absorption, negative: emission
    err = np.hypot(s * np.sqrt(m.sum()) * dw[m].mean(), s / np.sqrt(60) * 36)
    return ew, err, bool(ew < -0.5 and ew / err < -3)                 # width, error, net emission



def line_width(path):
    """Full width of the emission line at half height and the instrument's own width, km/s.
    Fit: a narrow bell curve in emission minus a broad one in absorption."""
    h = fits.open(path, memmap=False)[1].data
    c = {x.lower(): x for x in h.names}
    w = 10 ** np.asarray(h[c['loglam']], float)
    y, iv = np.asarray(h[c['flux']], float), np.asarray(h[c['ivar']], float)
    ok = (iv > 0) & np.isfinite(y)
    ya, yb = np.median(y[ok & (w > 6480) & (w < 6535)]), np.median(y[ok & (w > 6595) & (w < 6650)])
    near = ya + (yb - ya) * (w - 6507.5) / 115
    m = ok & (w > 6500) & (w < 6630)
    f, e = y[m] / near[m] - 1, 1 / np.sqrt(iv[m]) / near[m]
    bell = lambda x, a, x0, s: a * np.exp(-.5 * ((x - x0) / s) ** 2)
    p, _ = curve_fit(lambda x, a, x0, s, b, x1, s1: bell(x, a, x0, s) - bell(x, b, x1, s1), w[m], f, sigma=e, maxfev=20000,
                     p0=(f.max(), 6565, 2.5, .1, 6565, 12), bounds=([0, 6555, 1, 0, 6550, 5], [20, 6575, 15, 1, 6580, 40]))
    res = np.median(np.asarray(h[c['wresl']], float)[abs(w - 6564.6) < 15])
    return 2.3548 * p[2] / 6564.6 * 299792.458, res / 6564.6 * 299792.458


if __name__ == '__main__':
    for p in sys.argv[1:]:
        r = measure(p)
        print(p, r, line_width(p) if r and r[2] else '')
