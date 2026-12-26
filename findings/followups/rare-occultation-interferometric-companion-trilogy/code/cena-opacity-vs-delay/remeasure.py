#!/usr/bin/env python3
"""Optional reconstruction of w1.csv from public IRSA WISE single-exposure cuts.

python3 remeasure.py CACHE_DIRECTORY
Dependencies: astropy, numpy, scipy, pandas. About 50 MB of uncompressed
0.12-degree cutouts. Retains each FITS to permit resuming a failed download.

The two small input inventories are projections of these IRSA queries:
  IBE search /wise/merge/merge_p1bm_frm
  POS=201.14814,-42.851009 INTERSECT=COVERS WHERE=band=1 RESPONSEFORMAT=CSV
  Keep qual_frame > 0, sort by mjd_obs.
  IRSA TAP SELECT designation,ra,dec,w1mpro,w1rchi2,cc_flags,ext_flg
  FROM allwise_p3as_psd WHERE 1=CONTAINS(POINT('ICRS',ra,dec),
  CIRCLE('ICRS',201.14814,-42.851009,0.04)).

The response model is an empirical Moffat approximating the pixel response.
One robust fit per reference star estimates its width, shift, and relative
calibration for each image. A linear fit measures the target, its neighbour
and field objects at fixed sky coordinates in native pixels. This estimates
relative W1 variability, not a physical dust extinction law.
"""
import csv
import gzip
from pathlib import Path
import sys
import time
from urllib.request import urlopen
from urllib.parse import urlencode
import warnings

import numpy as np
import pandas as pd
from scipy.optimize import least_squares
from scipy.spatial.distance import cdist
from astropy.wcs import WCS, FITSFixedWarning
from astropy.io import fits

warnings.simplefilter('ignore', FITSFixedWarning)
HERE = Path(__file__).resolve().parent
ra, dec = 201.14814, -42.851009
co = np.cos(np.deg2rad(dec))
# Gaia DR3 6088716819028539008 and 6088716823330757632
ast = [ra, dec]
ngh = [201.14822350429938, -42.84979475933092]


def getcat():
    df = pd.read_csv(HERE/'allwise.csv', dtype={'cc_flags':str}).sort_values('w1mpro')
    sep = 3600*np.hypot(co*(df.ra-ra), df.dec-dec)
    # The AllWISE entry 2.9 arcsec north of the target is a blend.
    df = df[(sep>9)&(df.w1mpro<17.5)]
    coords = np.vstack([ast, ngh, df[['ra','dec']].to_numpy()])
    xy = coords*[co*3600, 3600]
    distances = cdist(xy, xy)
    np.fill_diagonal(distances, 1e9)
    # First two placeholders are only for the isolation cuts, never a flux prior.
    mag = np.r_[15.9, 15.2, df.w1mpro]
    chi = np.r_[0, 0, df.w1rchi2]
    clean = np.r_[False, False, (df.cc_flags.str[0]=='0')&(df.ext_flg==0)]
    alone = np.sum((distances<14)&((mag[None,:]-mag[:,None])<2.5), axis=1)==0
    ok = (mag<16.4)&(chi<1.65)&clean&alone
    return coords, mag, np.flatnonzero(ok&(mag<13.78)), np.flatnonzero(ok&(mag>=13.78)), distances


coords, mags, calibrators, controls, dist = getcat()


def psf(u, v, fwhm, beta=3.3):
    a2 = .25*fwhm*fwhm/(2**(1/beta)-1)
    return (beta-1)/(np.pi*a2)*(1+(u*u+v*v)/a2)**(-beta)


def pixels(d, x, y, r):
    i, j = int(round(x)), int(round(y))
    if not (r<=i<d.shape[1]-r and r<=j<d.shape[0]-r):
        return
    v,u = np.mgrid[j-r:j+r+1,i-r:i+r+1]
    z = d[v,u]
    ok = np.isfinite(z)&(np.hypot(u-x,v-y)<r+.5)
    if np.sum(ok) >= 2*r*r:
        return u[ok], v[ok], z[ok]


def response(d, xy, j):
    pix = pixels(d, *xy[j], 4)
    if pix is None:
        return
    x,y,z = pix
    u, v = x-xy[j,0], y-xy[j,1]
    def residual(q):
        dx,dy,width,a,b = q
        return b+a*psf(u-dx,v-dy,width)-z
    q0 = [0,0,2.2,10**(.4*(20.76-mags[j])),np.median(z)]
    o = least_squares(residual,q0,loss='soft_l1',f_scale=12,
                       bounds=([-.9,-.9,1.5,10,-100],[.9,.9,3.5,50000,200]))
    dx,dy,width,a,_ = o.x
    if abs(dx)>.75 or abs(dy)>.75 or width<1.6 or width>3.2 or not(.6<a/q0[3]<1.5):
        return
    return np.r_[dx,dy,width,a/q0[3]]


def measure(d, xy, j, width):
    pix = pixels(d, *xy[j], 5)
    if pix is None:
        return
    x,y,z = pix
    idx = np.r_[j,np.flatnonzero(dist[j]<18.8)]
    A = psf(x[:,None]-xy[idx,0], y[:,None]-xy[idx,1], width)
    A = np.column_stack([A,np.ones(len(x))])
    B = np.linalg.pinv(A)
    q = B@z
    residual = z-A@q
    scatter = max(2,1.4826*np.median(np.abs(residual-np.median(residual))))
    keep = np.abs(residual)<5*scatter
    if not np.all(keep):
        B = np.linalg.pinv(A[keep])
        q = B@z[keep]
    if np.linalg.norm(B[0]) <= 15:
        return q


def frame(r, folder):
    scan = r['scan_id']
    num = r['frame_num'].zfill(3)
    key = f'{scan}{num}-w1-int-1b'
    dest = folder / (key+'.fits')
    if not dest.exists():
        prefix = 'https://irsa.ipac.caltech.edu/ibe/data/wise/'
        suffix = f"/{r['scangrp']}/{scan}/{num}/{dest.name}"
        query = urlencode(dict(center=f'{ra},{dec}',size='0.12'))
        for trial in range(4):
            try:
                with urlopen(prefix+'merge/merge_p1bm_frm'+suffix+'?'+query,timeout=60) as resp:
                    content = resp.read(8500000)
                if content[:2] == b'\x1f\x8b':
                    content = gzip.decompress(content)
                if not content.startswith(b'SIMPLE'):
                    raise ValueError('Not a FITS cutout')
                dest.write_bytes(content)
                break
            except (OSError,ValueError):
                if trial==3:
                    raise
                time.sleep(2**trial)
    raw,h = fits.getdata(dest,header=True)
    d = raw.astype(float)
    now = coords.copy()
    mjd = float(r['mjd_obs'])
    years = (mjd-57388.5)/365.25
    now[0] = np.array([201.14814411232626,-42.85100518076945])+years*np.array([-8.71607452/co,-8.81575682])/3600000
    xy = WCS(h).all_world2pix(now,0)
    scales = [v for j in calibrators if (v:=response(d,xy,j)) is not None]
    out = dict(key=key, mjd=mjd, cal=len(scales), qual=int(r['qual_frame']))
    if len(scales)<4:
        return out
    dx,dy,width,k = np.median(scales,axis=0)
    xy += np.array([dx,dy])
    out.update(dx=dx,dy=dy,fwhm=width,scale=k)
    for j in np.r_[0, controls]:
        phot = measure(d,xy,j,width)
        if phot is None:
            continue
        if j == 0:
            out.update(flux=phot[0]/k, near=phot[1]/k)
        else:
            out[f'c{j}'] = phot[0]/k
    return out


if __name__=='__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Usage: python3 remeasure.py CACHE_DIRECTORY')
    folder = Path(sys.argv[1])
    folder.mkdir(parents=True,exist_ok=True)
    with (HERE/'w1-frames.csv').open() as f:
        rows = [frame(r,folder) for r in csv.DictReader(f)]
    tbl = pd.DataFrame(rows)
    print(len(rows),'frames,',tbl.flux.count(),'usable')
    tbl.to_csv(folder/'w1.csv',index=False,float_format='%.9g')
