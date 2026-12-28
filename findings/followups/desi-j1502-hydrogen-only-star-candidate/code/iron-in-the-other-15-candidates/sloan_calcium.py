#!/usr/bin/env python3
"""Calcium K line of DESI J1228+4912 and DESI J0006+2724 in public Sloan (SDSS DR20) spectra.

Each star has three separate Sloan spectra. The limit is the strength that the model line has at
[Ca/H] = -3.1, the value that goes with [Fe/H] = -3.5 in ordinary old stars, at Sloan's sharpness.
Needs numpy and astropy, and a network connection.
"""
import numpy as np
from astropy.io import fits

BASE = "https://dr20.sdss.org/sas/dr20/spectro/"
EPOCH = BASE + "boss/redux/v6_2_1/spectra/epoch/lite/015XXX/015238/{0}/spec-015238-{0}-4351929580.fits"
BOSS = BASE + "sdss/redux/v5_13_2/spectra/lite/{0}/spec-{0}-{1}-{2}.fits"
LEGACY = BASE + "sdss/redux/26/spectra/lite/{0}/spec-{0}-{1}-{2}.fits"
CA_K = 3934.777                 # vacuum wavelength
SIGMA_LINE = 0.97               # line width in Angstrom, nearly all from the instrument
C_KMS = 299792.458
# star: (speed from DESI in km/s, limit in A, its error for 150 K, spectra)
STARS = {
    "DESI J1228+4912": (-217.1, 1.044, 0.121, [EPOCH.format(d) for d in (59257, 59340, 59375)]),
    "DESI J0006+2724": (-283.2, 0.693, 0.107, [LEGACY.format("2824", 54452, "0025"),
                                               BOSS.format("6877", 56544, "0880"),
                                               BOSS.format("7135", 56564, "0292")]),
}


def fetch(url):
    for attempt in range(6):            # the archive sometimes drops a connection
        try:
            with fits.open(url, cache=False) as hdul:
                d = hdul[1].data
                return 10 ** d["loglam"].astype(float), d["flux"].astype(float), d["ivar"].astype(float)
        except OSError:
            if attempt == 5:
                raise


def calcium_k(wave, flux, ivar):
    """Weighted fit of a line of fixed shape on a quadratic continuum, 3916 to 3950 A."""
    k = (wave > 3916) & (wave < 3950) & (ivar > 0)
    u = wave[k] - CA_K
    line = np.exp(-0.5 * (u / SIGMA_LINE) ** 2) / (SIGMA_LINE * np.sqrt(2 * np.pi))
    a = np.stack([np.ones_like(u), u / 15, (u / 15) ** 2, -line], axis=1)
    y, w = flux[k], np.sqrt(ivar[k])
    for _ in range(3):
        p = np.linalg.lstsq(a * w[:, None], y * w, rcond=None)[0]
        z = (y - a @ p) * w
        w = np.where(np.abs(z) > 4.5, 0, w)
    scatter = max(1, (((y - a @ p) * w) ** 2).sum() / max(1, (w > 0).sum() - 4))
    cov = np.linalg.inv((a * w[:, None]).T @ (a * w[:, None])) * scatter
    return p[3] / p[0], np.sqrt(cov[3, 3]) / p[0]


def main():
    for star, (speed, limit, limit_err, urls) in STARS.items():
        rows = []
        for url in urls:
            wave, flux, ivar = fetch(url)
            rows.append(calcium_k(wave / (1 + speed / C_KMS), flux, ivar))
            print(f"{star}  {url.rsplit('/', 1)[1]:38s} {rows[-1][0]:.2f} +/- {rows[-1][1]:.2f} A")
        ew, err = np.array(rows).T
        w = err ** -2
        mean, noise = (ew * w).sum() / w.sum(), w.sum() ** -0.5
        chi2 = ((ew - mean) ** 2 * w).sum() / (len(ew) - 1)
        noise *= max(1, np.sqrt(chi2))          # the visits of J1228+4912 scatter more than their noise
        print(f"{star}  mean {mean:.2f} +/- {noise:.2f} A, limit {limit:.2f} +/- {limit_err:.2f} A: "
              f"{(limit - mean) / np.hypot(noise, limit_err):.1f} sigma below\n")


if __name__ == "__main__":
    main()
