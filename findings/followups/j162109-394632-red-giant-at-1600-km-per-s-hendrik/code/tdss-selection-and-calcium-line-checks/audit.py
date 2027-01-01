# /// script
# requires-python = ">=3.11"
# dependencies = ["astropy>=6", "numpy>=1.26", "scipy>=1.12"]
# ///
"""Reproduce the TDSS metadata, Ca II checks and DESI field lookup for J1621+3946."""

import hashlib
import io
from pathlib import Path
from urllib.request import urlopen

import numpy as np
from astropy.coordinates import SkyCoord
from astropy.io import fits
from scipy.optimize import brentq, minimize_scalar

SDSS = ("https://dev-mirror.sdss.org/sas/dr17/eboss/spectro/redux/v5_13_2/"
        "spectra/full/10730/spec-10730-58244-0850.fits")
DESI = ("https://data.desi.lbl.gov/public/dr1/spectro/redux/iron/healpix/"
        "main/dark/98/9809/redrock-main-dark-9809.fits")
REST = np.array([8500.36, 8544.44, 8664.52])  # vacuum Angstroms
C = 299792.458  # km/s


def read_fits(url, digest):
    with urlopen(url, timeout=90) as response:
        data = response.read()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f"Archive file changed: {url}")
    return fits.open(io.BytesIO(data), memmap=False)


def shift(v):
    return np.sqrt((C + v) / (C - v))


def line_windows(t, strict=False):
    """Each fixed window has its own straight continuum and absorption depth."""
    wave = 10.0 ** t["loglam"].astype(float)
    flux = t["flux"].astype(float)
    ivar = t["ivar"].astype(float)
    usable = (ivar > 0) & np.isfinite(ivar) & np.isfinite(flux)
    if strict:
        usable &= t["or_mask"] == 0
    windows = []
    for rest in REST:
        offset = wave - rest * shift(1600.0)
        keep = usable & (np.abs(offset) < 17)
        weight = np.sqrt(ivar[keep])
        design = np.column_stack([weight, weight * offset[keep]])
        q, _ = np.linalg.qr(design)
        # Remove the weighted local continuum from both data and trial profiles.
        project = np.eye(keep.sum()) - q @ q.T
        windows.append((rest, wave[keep], weight, project, project @ (flux[keep] * weight)))
        if not strict and "or_mask" in [n.lower() for n in t.names]:
            masks, counts = np.unique(t["or_mask"][keep], return_counts=True)
            print(f"{rest:.2f} A, OR_MASK counts", dict(zip(masks.tolist(), counts.tolist())))
    return windows


def chi2(v, windows):
    total = 0.0
    for rest, wave, weight, project, y in windows:
        x = (wave - rest * shift(v)) / 2.6
        profile = project @ (weight * np.exp(-0.5 * x**2))
        amplitude = min(0.0, (profile @ y) / (profile @ profile))
        residual = y - amplitude * profile
        total += residual @ residual
    return total


def fit(name, windows):
    """Local check around the reported velocity, with formal profile errors."""
    grid = np.arange(1370, 1811, 5)
    peak = grid[np.argmin([chi2(v, windows) for v in grid])]
    result = minimize_scalar(chi2, bounds=(peak - 5, peak + 5),
                             args=(windows,), method="bounded")
    v = result.x
    def delta(u):
        return chi2(u, windows) - result.fun
    bounds = [brentq(lambda u: delta(u) - 1.0, *sorted((v, v + sign * 80)))
              for sign in (-1, 1)]
    n = sum(len(w[1]) for w in windows)
    print(f"{name:26} {n:3} pixels  {v:6.1f} km/s  [{bounds[0]:.1f}, {bounds[1]:.1f}]")
    return delta


def main():
    with read_fits(SDSS, "d01c0e3f82fe00bb7e15d20611ce0117d8dd9b26727ef81914d9c36675b4b783") as h:
        header = h[0].header
        for key in ("TELESCOP", "PLATEID", "MJD", "FIBERID", "EXPTIME", "NEXP"):
            print(key, header[key])
        target = SkyCoord(header["PLUG_RA"], header["PLUG_DEC"], unit="deg")
        info = h["SPALL"].data[0]
        for key in ("PROGRAMNAME", "CHUNK", "PLATEQUALITY", "EBOSS_TARGET1", "EBOSS_TARGET2"):
            print(key, info[key])
        # SDSS DR17 bitmasks: EBOSS_TARGET1 bit 30 and EBOSS_TARGET2 bit 26.
        assert info["EBOSS_TARGET1"] == 1 << 30 and info["EBOSS_TARGET2"] == 1 << 26
        print("TDSS_TARGET / TDSS_B")
        arms = [(x.header["CAMERAS"], x.header["EXPOSURE"]) for x in h[4:]]
        print("Camera/exposure pairs", arms)
        t = h["COADD"].data
        full = line_windows(t)
        clean = line_windows(t, strict=True)
        print("Intervals below use local delta chi-square = 1, without systematics.")
        all_fit = fit("All positive IVAR", full)
        clean_fit = fit("OR_MASK = 0", clean)
        for label, windows in [("All", full), ("Clean", clean)]:
            fit(label + ", middle only", [windows[1]])
            fit(label + ", outer pair", windows[::2])

        # Jointly fit red cameras on their own wavelength grids, omitting one at a time.
        red = {x.header["EXPOSURE"]: line_windows(x.data) for x in h[4:]
               if x.header["CAMERAS"] == "r2"}
        for omit in [None, *red]:
            group = [w for exp, windows in red.items() if exp != omit for w in windows]
            fit("Joint red, omit " + str(omit), group)

        points = [(v, all_fit(v), clean_fit(v)) for v in range(1500, 1701, 2)]
        np.savetxt(Path(__file__).with_name("profiles.csv"), points,
                   delimiter=",", header="kms,all_pixels,unflagged", comments="",
                   fmt=["%d", "%.4f", "%.4f"])

    # Gaia DR4, source_id = 1380513883206452736, rounded catalog inputs.
    # SELECT parallax_error FROM gaiadr4.gaia_source WHERE source_id=1380513883206452736
    # SELECT distance_gspphot FROM gaiadr4.ap_xp WHERE source_id=1380513883206452736
    difference = 1 / 95.80141 - 1 / 400  # kpc -> mas
    print(f"Parallax separation {difference:.5f} mas = {difference / 0.22329813:.3f} sigma")

    with read_fits(DESI, "96b1e1aa28c5ed3622da031a7678d42ba909ab235a6021f4f90345b1dc116b92") as h:
        tab = h["FIBERMAP"].data
        coords = SkyCoord(tab["TARGET_RA"], tab["TARGET_DEC"], unit="deg")
        distance = target.separation(coords).arcsec
        print(f"DESI DR1 main/dark 9809, {len(tab)} rows, nearest {distance.min():.2f} arcsec")


if __name__ == "__main__":
    main()
