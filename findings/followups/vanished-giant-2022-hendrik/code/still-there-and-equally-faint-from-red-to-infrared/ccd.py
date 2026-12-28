"""Cut 1 x 1 arcmin around the star out of a DECam file (own download, deleted afterwards)"""
import sys,os,numpy as np,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
for y in sys.argv[1:]:
    h=fits.open(f'dc/{y}.fz')
    for k in h[1:]:
        w=WCS(k.header);x,v=w.all_world2pix(263.59529,-36.71401,0,quiet=True) if 0 else w.wcs_world2pix(263.59529,-36.71401,0)
        nx,ny=k.header.get('ZNAXIS1',k.header['NAXIS1']),k.header.get('ZNAXIS2',k.header['NAXIS2'])
        if -300<x<nx+300 and -300<v<ny+300:
            try:x,v=w.all_world2pix(263.59529,-36.71401,0)
            except Exception:continue
            print(y,k.header.get('CCDNUM'),round(float(x)),round(float(v)),nx,ny)
            if 0<x<nx and 0<v<ny:
                a,b=int(x),int(v);r=500;y0,x0=max(0,b-r),max(0,a-r);d=k.data[y0:b+r,x0:a+r].astype('f4');H=w.to_header(relax=True);H['CRPIX1']-=x0;H['CRPIX2']-=y0;H['MJD']=h[0].header.get('MJD-OBS');H['EXPT']=h[0].header.get('EXPTIME');H['FW']=k.header.get('FWHM',0);H['MZ']=h[0].header.get('MAGZERO',0);H['FIL']=h[0].header.get('FILTER');fits.writeto(f'dc/c{y}.fits',d,H,overwrite=True);print('saved',d.shape,H['MJD'],H['MZ'],H['FW'],H['EXPT'])
