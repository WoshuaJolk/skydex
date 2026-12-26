#!/usr/bin/env python3
"""Optional independent extraction from VLT/FORS2 and VLT/VIMOS.

Usage: python3 archive.py CACHE_DIRECTORY --fetch
Needs Python 3.10+, numpy, scipy, pandas and astropy. The --fetch option
downloads missing public ESO data (about 200 MB uncompressed). Omit it
to use pre-downloaded files. Outputs are saved in CACHE_DIRECTORY/rebuilt.

ESO TAP at https://archive.eso.org/tap_obs/sync
  SELECT dp_id, ra, dec, filter_path, exposure, mjd_obs FROM dbo.raw
  WHERE instrument='FORS2' AND dp_cat='SCIENCE' AND
    ra BETWEEN 201.02 AND 201.28 AND dec BETWEEN -42.94 AND -42.76
  SELECT dp_id, dp_type, filter_path, mjd_obs FROM dbo.raw
  WHERE instrument='FORS2' AND det_chip1id='CCID20-14-5-3'
    AND dp_cat='CALIB' AND mjd_obs BETWEEN 55776 AND 55779
  SELECT obs_publisher_did, t_min, t_exptime, em_min, em_max FROM ivoa.obscore
  WHERE instrument_name='VIMOS' AND dataproduct_type='image'
    AND 1=CONTAINS(POINT('ICRS',201.14814,-42.851009),s_region)
The manifest identifies the exact detector, flat fields, biases and two
reduced V reference images. Gaia DR3 from VizieR I/355/gaiadr3, circle
of radius 280 arcsec about ICRS 201.190, -42.855 deg. Columns in gaia-dr3.csv.
"""
import argparse
import hashlib
import re
import subprocess
from pathlib import Path
from urllib.request import Request, urlopen
import warnings

from astropy.io import fits
from astropy.io.fits.verify import VerifyWarning
from astropy.wcs import WCS, FITSFixedWarning
import numpy as np
import pandas as pd
from scipy.ndimage import maximum_filter, gaussian_filter
from scipy.spatial import cKDTree

HERE = Path(__file__).resolve().parent
TARGET = 6088716819028539008
NORTH = 6088716823330757632


def files(folder, fetch):
    names = {}
    for obs in pd.read_csv(HERE / 'manifest.csv').itertuples():
        sid = obs.dp_id
        if not re.fullmatch(r'(FORS2|ADP)\.[0-9T.:-]+', sid):
            raise ValueError('Invalid archive identifier')
        base = folder / 'cal' if obs.kind in ('flat', 'bias') else folder
        base.mkdir(exist_ok=True, parents=True)
        path = base / (sid.replace(':', '-')+'.fits')
        missing = not path.exists()
        if missing and fetch:
            print('Fetching', sid, flush=True)
            request = Request('https://dataportal.eso.org/dataPortal/file/'+sid,
                              headers={'User-Agent': 'VLT-Photometry/1'})
            with urlopen(request, timeout=180) as response:
                data = response.read(120_000_000)
            if data[:2] == b'\x1f\x9d':
                # Some ESO raw files arrive Unix-compressed.
                data = subprocess.run(['uncompress', '-c'], input=data,
                                      capture_output=True, check=True, timeout=30).stdout
        else:
            data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != obs.sha256:
            raise ValueError('File does not match the manifest for '+sid)
        if missing:
            path.write_bytes(data)
        names.setdefault(obs.kind, []).append(path)
    return names


def stars(image):
    smooth = gaussian_filter(np.nan_to_num(image), 1.4)
    sky = np.median(smooth)
    rms = 1.4826*np.median(abs(smooth-sky))
    y, x = np.nonzero((smooth == maximum_filter(smooth, 9)) &
                      (smooth > sky+4*rms))
    good = ((x > 11) & (x < image.shape[1]-12) &
            (y > 11) & (y < image.shape[0]-12))
    x, y = x[good], y[good]
    shift = []
    for j in [0, 1]:
        a = smooth[y-j, x-1+j]
        b = smooth[y, x]
        c = smooth[y+j, x+1-j]
        shift.append(.5*(a-c)/(a+c-2*b-1e-15))
    return np.c_[x+shift[0], y+shift[1]]


def astrometry(cat, header, image, mjd):
    # Predict from proper motions, find the translation by pair differences,
    # then fit a gradually refined cubic distortion to the field.
    with warnings.catch_warnings():
        warnings.simplefilter('ignore', VerifyWarning)
        warnings.simplefilter('ignore', FITSFixedWarning)
        wcs = WCS(header)
    years = (mjd-57388.5)/365.25
    ra = cat.RA_ICRS + years*cat.pmRA.fillna(0)/(3.6e6*np.cos(np.deg2rad(cat.DE_ICRS)))
    dec = cat.DE_ICRS + years*cat.pmDE.fillna(0)/3.6e6
    pred = wcs.all_world2pix(np.c_[ra, dec], 0)
    use = (cat.index != TARGET) & (cat.RUWE < 1.4) & (cat.Gmag < 20)
    blobs = stars(image)
    delta = (blobs[None, :, :]-pred[use, None, :]).reshape(-1, 2)
    freq = np.histogram2d(*delta.T, bins=101, range=[[-50.5, 50.5]]*2)[0]
    shift = np.unravel_index(np.argmax(gaussian_filter(freq, 1.4)), freq.shape)
    pos = pred+np.array(shift)-50
    x, y = (pred/1000-1).T
    basis = np.c_[np.ones(len(x)), x, y, x*x, x*y, y*y,
                  x**3, x*x*y, x*y*y, y**3]
    tree = cKDTree(blobs)
    for k, tol in [(3, 8), (3, 5), (6, 3), (10, 2), (10, 1.5),
                   (10, 1), (10, .7), (10, .7)]:
        dist, idx = tree.query(pos)
        keep = use.to_numpy() & (dist < tol)
        if keep.sum() < 20:
            raise RuntimeError('Too few matches')
        diff = blobs[idx]-pred
        m = np.linalg.lstsq(basis[keep, :k], diff[keep], rcond=None)[0]
        pos = pred + basis[:, :k]@m
    print('Astrometric matches', keep.sum(), 'median residual (pixels)',
          round(np.median(dist[keep]), 3))
    return pos, keep.sum()


def region(im, x, y, half):
    j, i = int(round(y)), int(round(x))
    return im[j-half:j+half+1, i-half:i+half+1]


def info(im, x, y, scale):
    if not (25 < x < im.shape[1]-25 and 25 < y < im.shape[0]-25):
        return np.nan, np.nan, np.nan
    a = region(im, x, y, 20)
    iy, ix = np.mgrid[-20:21, -20:21]
    r = scale*np.hypot(ix+round(x)-x, iy+round(y)-y)
    ring = a[(r > 2.1) & (r < 3.5)]
    core = a[r < 1.5]
    if np.isfinite(ring).sum() < 100 or not np.isfinite(core).any():
        return np.nan, np.nan, np.nan
    return np.nanmedian(ring), np.nanmax(core), np.isnan(a[r < 1]).sum()


def read(path, cat, bias, flat):
    ref = path.name.startswith('ADP')
    with fits.open(path) as h:
        frame = h['CCD-60A'] if ref else h[0]
        raw = np.nan_to_num(frame.data.astype(float))
        mjd = h[0].header['MJD-OBS']
        pos, n = astrometry(cat, frame.header, raw, mjd)
    scale = .206 if ref else .252
    im = raw if ref else (raw-bias)/np.where((flat > .8) & (flat < 1.2), flat, np.nan)
    d = cat.copy()
    d['x'], d['y'] = pos.T
    d['mjd'], d['scale'], d['matches'] = mjd, scale, n
    d[['sky', 'peak', 'bad']] = [info(im, x, y, scale) for x, y in pos]
    return d, im


def controls(tables):
    first, second = tables[:2]
    good = ((first.RUWE < 1.4) & first.Gmag.between(15, 20.7) &
            first['BP-RP'].between(.5, 3.3) & ~first.index.isin([TARGET, NORTH]) &
            first.sky.between(200, 650) & second.sky.between(650, 1000))
    # Require usable local sky and no saturated peaks or masked core pixels.
    # No cut on measured source flux ratios or variability.
    for d in tables:
        good &= (d.peak < 49000) & (d.bad == 0)
    for d in tables[2:]:
        good &= d.sky.between(6500, 8000)
    return first.index[good]


def encode(a):
    # Quantize sky-subtracted intensities to one ADU. Masked pixels are dots.
    return ' '.join(str(round(v)) if np.isfinite(v) else '.' for v in a.ravel())


def rebuild(folder, fetch):
    allfiles = files(folder, fetch)
    cat = pd.read_csv(HERE / 'gaia-dr3.csv').set_index('Source')
    bias = np.median([fits.getdata(p).astype(np.float32) for p in allfiles['bias']], axis=0)
    planes = [fits.getdata(p)-bias for p in allfiles['flat']]
    flat = np.median([a/np.median(a) for a in planes], axis=0)
    series = allfiles['reference'] + allfiles['science']
    tables, images = zip(*(read(p, cat, bias, flat) for p in series))
    idx = [*controls(tables), TARGET, NORTH]
    stamps, overview = [], []
    for frame, (d, im) in enumerate(zip(tables, images)):
        for sid in idx:
            x, y, sky = d.loc[sid, ['x', 'y', 'sky']]
            patch = region(im, x, y, 8)-sky
            stamps.append(dict(frame=frame, source=sid, colour=d.at[sid, 'BP-RP'],
                               matches=d.at[sid, 'matches'], scale=d.at[sid, 'scale'],
                               x=x, y=y, sky=sky, pixels=encode(patch)))
            if sid == TARGET:
                wide = region(im, x, y, 33)-sky
                overview.append(dict(frame=frame, pixels=encode(wide)))
    out = folder / 'rebuilt'
    out.mkdir(exist_ok=True)
    pd.DataFrame(stamps).to_csv(out / 'stars.csv', index=False, float_format='%.6f')
    pd.DataFrame(overview).to_csv(out / 'field.csv', index=False)
    print('Saved stamps for', len(idx)-2, 'comparison stars, target and neighbour.')
    # For blank-sky tests use the same detector points on all four exposures.
    # Reject positions near Gaia DR3 sources. No image-based brightness cut.
    x, y = tables[2].loc[TARGET, ['x', 'y']]
    sx, sy = np.meshgrid(np.arange(-14, 6)*18, np.arange(-8, 8)*18)
    xy = np.c_[x+sx.ravel(), y+sy.ravel()]
    dist, _ = cKDTree(tables[2][['x', 'y']]).query(xy)
    rows = []
    for a, b in xy[dist > 18]:
        cube = np.array([region(im, a, b, 8) for im in images[2:]])
        patch = np.mean(cube, axis=0)
        if not np.isfinite(patch).all():
            continue
        rows.append(dict(x=a, y=b, pixels=encode(patch-np.median(patch))))
    pd.DataFrame(rows).to_csv(out / 'sky.csv', index=False, float_format='%.6f')
    print('Blank positions', len(rows))


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('cache', type=Path)
    ap.add_argument('--fetch', action='store_true')
    args = ap.parse_args()
    rebuild(args.cache, args.fetch)
