"""Optional re-extraction from local copies of the named Roman L4 catalogs.

The regular check uses the compact table and does not need these products.
This module has no network functions. See README.md for archive locations.
"""
from pathlib import Path
import argparse
import csv
from datetime import datetime
import re
import warnings

import numpy as np
from scipy.spatial import ConvexHull, cKDTree

HERE = Path(__file__).resolve().parent
COLUMNS = ('ra_psf', 'dec_psf', 'psf_flux', 'aper02_flux')
COORDS = (80.40955140308918, -69.73981232925667)
SCALE = np.array([3600 * np.cos(np.deg2rad(COORDS[1])), 3600])


def table(name):
    with (HERE / name).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def mad(x):
    center = np.nanmedian(x, axis=1, keepdims=True)
    return 1.482603 * np.nanmedian(abs(x - center), axis=1)


def measure(ref, columns):
    """Match in a local tangent-plane approximation. Exclude both test stars from registration."""
    ra, dec, f, a = (columns[k] for k in COLUMNS)
    take = (abs(ra - COORDS[0]) * SCALE[0] < 96) & (abs(dec - COORDS[1]) * SCALE[1] < 96)
    p = (np.column_stack((ra[take], dec[take])) - COORDS) * SCALE
    tree = cKDTree(p)
    xy = (np.array([(float(r['ra_deg']), float(r['dec_deg'])) for r in ref]) - COORDS) * SCALE
    design = np.column_stack((np.ones(len(xy)), xy / 45))
    offset = np.zeros((3, 2))
    for radius in (0.45, 0.14, 0.07):
        dist, hit = tree.query(xy + design @ offset, k=2)
        keep = (dist[:, 0] < radius) & (dist[:, 1] > 0.19)
        keep[:2] = False
        residual = p[hit[:, 0]] - xy
        dc = np.median(residual[keep], axis=0)
        if radius == 0.45:
            offset[0] = dc
            continue
        delta = abs(residual - dc)
        scatter = np.maximum(0.008, 1.4826 * np.median(delta[keep], axis=0))
        keep &= (delta < 3.8 * scatter).all(axis=1)
        if keep.sum() < 20:
            raise ValueError("Insufficient reference stars")
        offset = np.linalg.lstsq(design[keep], residual[keep], rcond=1e-5)[0]
    guess = xy + design @ offset
    dist, hit = tree.query(guess, k=2)
    flux = np.column_stack((f[take], a[take]))[hit[:, 0]].astype(float)
    ok = (dist[:, 0] < 0.075) & (dist[:, 1] > 0.18) & (np.isfinite(flux) & (flux > 0)).all(axis=1)
    ok &= np.bincount(hit[ok, 0], minlength=len(p))[hit[:, 0]] == 1
    edge = ConvexHull(p).equations
    clearance = -(guess @ edge[:, :2].T + edge[:, 2]).max(axis=1)
    flux[~ok] = np.nan
    return flux, clearance, keep.sum(), np.median(dist[keep, 0]), dist[0, 0]


def reduce_data(ref, observations, read):
    """Remove the median comparison-star changes in each filter and epoch."""
    visit = np.array([r['visit'] for r in observations])
    band = np.array([r['product'].split('_')[3] for r in observations])
    groups = np.char.add(np.where(visit == 'X', 'L', visit), band)
    peer = np.array([r['role'] == 'control' for r in ref])
    values = [measure(ref, read(r)) for r in observations]
    flux, edge, nref, scatter, sep = (np.asarray(v) for v in zip(*values))
    flags = (~np.isfinite(flux[:, 0]).all(axis=1)).astype(int)
    flags[(nref < 35) | (scatter >= 0.022)] |= 2
    flags[edge[:, 0] < 0.75] |= 4
    x = np.log(flux)
    x[edge < 0.75] = np.nan
    x[(flags & 2) != 0] = np.nan
    z = np.zeros((len(x), 2))
    loss = np.full_like(x, np.nan)
    count = np.zeros(len(x), dtype=int)
    with warnings.catch_warnings():
        warnings.filterwarnings('ignore', message='All-NaN slice encountered')
        for key in sorted(set(groups)):
            i = np.flatnonzero(groups == key)
            main = i[visit[i] == key[0]]
            for _ in range(3):
                base = np.nanmedian(x[main] - z[main, None, :], axis=0)
                base[np.isfinite(x[main]).all(axis=2).sum(axis=0) < 6] = np.nan
                dif = x[i] - base
                use = dif[:, peer]
                count[i] = np.isfinite(use).all(axis=2).sum(axis=1)
                z[i] = np.nanmedian(use, axis=1)
                z[i] -= np.nanmedian(z[main], axis=0)
            loss[i] = 100 * (1 - np.exp(dif - z[i, None, :]))
    # Flux, scatter and depth have percentage units. Positive values mean dimming.
    mu = loss.mean(axis=2)
    delta = loss[:, :, 0] - loss[:, :, 1]
    sig = mad(mu[:, peer])
    flags[(count < 40) | ~np.isfinite(sig)] |= 64
    flags[mad(loss[:, peer]).max(axis=1) > np.where(visit == 'Q', 9, 5)] |= 128
    flags[abs(mu[:, 0]) > np.maximum(8, 7 * sig)] |= 256
    flags[abs(delta[:, 0]) > np.maximum(4, 6 * mad(delta[:, peer]))] |= 512
    return dict(flags=flags, refs=nref, matched=count, offset_mas=1000 * sep,
                psf_flux=flux[:, 0, 0], aper02_flux=flux[:, 0, 1],
                profile=loss[:, 0, 0], aperture=loss[:, 0, 1], scatter=sig,
                near_profile=loss[:, 1, 0], near_aperture=loss[:, 1, 1]), mu


def image_flux(sci, dq, xy, radius=1.75):
    """Measure unmasked, sky-subtracted aperture sums in an L2 image.

    xy is a list of zero-based detector coordinates in the supplied array.
    Require unflagged pixels within the aperture, including fractional edges.
    """
    centers = np.asarray(xy, dtype=float)
    grid = np.mgrid[-6:7, -6:7].reshape(2, -1)[::-1].T
    pix = np.rint(centers).astype(int)[:, None] + grid[None, :]
    x, y = pix.transpose(2, 0, 1)
    fx, fy = (pix - centers[:, None]).transpose(2, 0, 1)
    v = sci[y, x].astype(float)
    valid = (dq[y, x] == 0) & np.isfinite(v)
    r = np.hypot(fx, fy)
    annulus = (r >= 3.75) & (r < 5.5) & valid
    sky = np.nanmedian(np.where(annulus, v, np.nan), axis=1)
    # Integrate vertical chords over 32 horizontal subpixels.
    dx = fx[:, :, None] + (np.arange(32) + 0.5) / 32 - 0.5
    top = np.sqrt(np.maximum(0., radius**2 - dx**2))
    length = np.minimum(fy[:, :, None] + 0.5, top) - np.maximum(fy[:, :, None] - 0.5, -top)
    area = np.mean(np.maximum(length, 0), axis=2)
    adequate = np.all(valid | (area == 0), axis=1) & (np.sum(annulus, axis=1) >= 18)
    sums = np.nansum((v - sky[:, None]) * area, axis=1)
    return np.where(adequate & (sums > 0), sums, np.nan)


def main():
    import pyarrow.parquet as parquet

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path, help='Local directory of public Roman L4 files')
    parser.add_argument('--spot', action='store_true', help='Audit the available subset without a full recalibration')
    args = parser.parse_args()
    observations = table('light.csv')
    ref = table('stars.csv')

    def read(r):
        name = r['product']
        if not re.fullmatch(r'r[0-9]{19}_[0-9]{4}_wfi[0-9]{2}_f[0-9]{3}_cat.parquet', name):
            raise ValueError(name)
        data = parquet.read_table(args.directory / name, columns=list(COLUMNS), use_threads=False)
        times = []
        for key in ('start_time', 'end_time'):
            raw = data.schema.metadata[('roman.meta.exposure.' + key).encode()].decode()
            times.append((datetime.fromisoformat(raw) - datetime(1858, 11, 17)).total_seconds())
        if abs(sum(times) / 172800 - float(r['mjd_utc'])) > 1e-8:
            raise ValueError('Timestamp changed in ' + name)
        return {k: data[k].to_numpy() for k in COLUMNS}

    if args.spot:
        available = [r for r in observations if (args.directory / r['product']).is_file()]
        if not available:
            parser.error('No listed catalogs found')
        for row in available:
            flux, _, count, _, separation = measure(ref, read(row))
            wanted = [float(row[k]) if row[k] else np.nan for k in ('psf_flux', 'aper02_flux')]
            np.testing.assert_allclose(flux[0], wanted, atol=1e-6, rtol=1e-7, equal_nan=True)
            np.testing.assert_allclose([count, 1000 * separation], [int(row['refs']), float(row['offset_mas'])],
                                       atol=1e-5, rtol=1e-7)
        print(f"Reproduced times and matched fluxes in {len(available)} available catalogs")
        return

    cols, _ = reduce_data(ref, observations, read)
    for k, y in cols.items():
        x = np.array([float(r[k]) if r[k] else np.nan for r in observations])
        np.testing.assert_allclose(y, x, rtol=1e-5, atol=1e-5, equal_nan=True, err_msg=k)
    print(f"Reproduced {len(observations)} catalog measurements and cuts")


if __name__ == '__main__':
    main()
