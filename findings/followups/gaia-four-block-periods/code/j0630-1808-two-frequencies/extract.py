"""Optional pixel-level rebuild. Run after downloading the six MAST TESSCut files."""
import argparse
import csv
from pathlib import Path

import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter1d

SECTORS = (43, 44, 45, 71, 72, 1751)
RADII = (0.78, 1.0, 1.5)
FREQ = (71.1443725, 74.789145)
POSITION = (97.6968905, 18.1446344)


def extract(path, sector):
    with fits.open(path) as hdus:
        assert int(hdus[0].header["SECTOR"]) == sector
        x, y = WCS(hdus[2].header).all_world2pix([POSITION], 0)[0]
        data = hdus[1].data
        ok = ((data["QUALITY"] == 0) & np.isfinite(data["TIME"])
              & np.isfinite(data["FLUX"]).all(axis=(1, 2)))
        t = data["TIME"][ok].astype(float)
        cube = data["FLUX"][ok].astype(float)
    assert cube.shape[1:] == (9, 9)
    row, col = np.indices((9, 9))
    radius = np.hypot(col - x, row - y)
    cube -= np.median(cube[:, radius > 3], axis=1)[:, None, None]
    sigma = 0.04 / np.median(np.diff(t))
    z = cube.reshape(len(t), -1)
    for _ in range(2):
        residual = z - gaussian_filter1d(z, sigma, axis=0)
        distance = np.abs(residual - np.median(residual, axis=0))
        clean = distance < 6 * 1.4826 * np.median(distance, axis=0)
        use = clean.mean(axis=1) > 0.98
        t, z, residual = t[use], z[use], residual[use]

    light = []
    for r in RADII:
        flux = residual[:, radius.ravel() < r].sum(axis=1)
        light.append(flux / flux.std())
    # At externally specified frequencies, compare amplitude to local pixel noise.
    a = np.column_stack([np.ones(len(t))] + [
        fn(2 * np.pi * f * (t - 2000)) for f in FREQ for fn in (np.cos, np.sin)])
    coeff = np.linalg.lstsq(a, residual, rcond=None)[0]
    score = np.hypot(coeff[1::2], coeff[2::2]) / (residual - a @ coeff).std(axis=0)
    peaks = [value for j in np.argmax(score, axis=1) for value in (j % 9, j // 9)]
    return np.column_stack([t] + light), [sector, len(t), round(x, 4), round(y, 4)] + peaks


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("fits_dir", type=Path)
    parser.add_argument("output_dir", type=Path)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    with (args.output_dir / "pixels.csv").open("w", newline="") as h:
        writer = csv.writer(h)
        writer.writerow("sector,n,x_target,y_target,x1,y1,x2,y2".split(","))
        for sector in SECTORS:
            light, info = extract(args.fits_dir / f"s{sector}.fits", sector)
            writer.writerow(info)
            np.savetxt(args.output_dir / f"s{sector}.csv", light, delimiter=",",
                       header="btjd,r078,r100,r150", comments="",
                       fmt=["%.10f", "%.7f", "%.7f", "%.7f"])


if __name__ == "__main__":
    main()
