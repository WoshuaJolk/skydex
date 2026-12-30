"""Rebuild per-exposure ATLAS measurements from the public CATCH cutouts."""
from pathlib import Path
import warnings
from urllib.request import urlopen
import numpy as np
import pandas as pd
from astropy.wcs import WCS, FITSFixedWarning
from astropy.io import fits
from astropy.time import Time
D=Path(__file__).resolve().parent
# Local sky and fractional aperture masks. No difference-image template.
yy,xx=np.mgrid[-14:15,-14:15]
step=np.arange(-.4375,.5,.125)
oy,ox=np.meshgrid(step,step)
def stamps(img,x,y):
    i=np.rint(x).astype(int)
    j=np.rint(y).astype(int)
    ix=i[:,None,None]+xx
    iy=j[:,None,None]+yy
    ok=(ix>=0)&(iy>=0)&(ix<img.shape[1])&(iy<img.shape[0])
    z=img[iy.clip(0,img.shape[0]-1),ix.clip(0,img.shape[1]-1)].astype(float)
    z[~ok]=np.nan
    dx=ix-x[:,None,None]
    dy=iy-y[:,None,None]
    r2=dx**2+dy**2
    ring=np.where((r2>=8**2)&(r2<13**2),z,np.nan)
    for _ in range(4):
        med=np.nanmedian(ring,axis=(1,2),keepdims=True)
        sig=1.4826*np.nanmedian(abs(ring-med),axis=(1,2),keepdims=True)
        ring[abs(ring-med)>2.7*np.maximum(1,sig)]=np.nan
    sky=np.nanmedian(ring,axis=(1,2),keepdims=True)
    signal=z-sky
    w=np.where(r2<=3**2,np.maximum(0,signal),0.)
    sx=np.sum(w*dx,axis=(1,2))/np.sum(w,axis=(1,2))
    sy=np.sum(w*dy,axis=(1,2))/np.sum(w,axis=(1,2))
    return signal,dx,dy,sx,sy,sky.ravel()

def flux(z,dx,dy,r):
    rr=np.hypot(dx,dy)
    w=(rr<=r-.71).astype(float)
    edge=abs(rr-r)<.71
    w[edge]=np.mean((dx[edge,None]+ox.ravel())**2+(dy[edge,None]+oy.ravel())**2<r*r,axis=1)
    return np.sum(np.where(w>0,z*w,0.),axis=(1,2))

def measure(f,stars,meta):
    img,h=fits.getdata(f,header=True)
    assert h['OBSID']==f.stem and h['FILTER']==f.stem[-1]
    tm=float(h['MJD-OBS'])
    assert abs(tm-meta.mjd)<.0004 and abs(h['EXPTIME']-meta.seconds)<.1
    # Keep one TPV solution, using the CD matrix.
    for k in list(h):
        if k.startswith(('A_','B_','AP_','BP_','PC1_','PC2_')):del h[k]
    with warnings.catch_warnings():
        warnings.simplefilter("ignore",FITSFixedWarning)
        warnings.simplefilter("ignore",RuntimeWarning)
        dt=(Time(tm,format='mjd').jyear-2017.5)/3.6e6
        ra=stars.ra+dt*stars.pmra.fillna(0)/np.cos(np.deg2rad(stars.dec))
        dec=stars.dec+dt*stars.pmdec.fillna(0)
        x,y=WCS(h).all_world2pix(ra,dec,0)
        for i in range(4):
            z,dx,dy,sx,sy,sky=stamps(img,x,y)
            if i<3:
                x+=np.nanmedian(sx[1:-1])
                y+=np.nanmedian(sy[1:-1])
        sat=np.nanmax(np.where(np.hypot(dx,dy)<5,z,0),axis=(1,2))+sky>=h['SATURATE']
        aperture=[]
        for r in [3,4,5]:
            v=flux(z,dx,dy,r)
            v[sat|(v<=0)]=np.nan
            aperture.append(v)
    a=[f.stem,tm,h['EXPTIME'],h['OBJECT'],Path(h['FLATFILE']).name,h['CLOUDRMS'],h['FWHM'],h['AIRMASS'],h['MAGZPT'],
       h['CRPIX1']-x[0]-1,h['CRPIX2']-y[0]-1,sky[0],sx[0],sy[0],np.nanmax(z[0,10:19,10:19])+sky[0],h['SATURATE']]
    return a,aperture

def fetch(row,folder):
    f=folder/(row.image+'.fits')
    if not f.exists():
        uri='https://sbnsurveys.astro.umd.edu/api/images/'+row.product+'?ra=295.12823&dec=2.51176&size=0.16deg&format=fits'
        data=urlopen(uri,timeout=120).read()
        if not data.startswith(b'SIMPLE'):raise ValueError(row.image)
        f.write_bytes(data)
    return f
def reduce(folder,manifest,stars):
    folder.mkdir(exist_ok=True,parents=True)
    phot={r:[] for r in [3,4,5]}
    headers=[]
    for row in manifest.itertuples():
        a,b=measure(fetch(row,folder),stars,row)
        headers.append(a)
        for r,v in zip(phot,b):phot[r].append([row.image,*v])
    h=pd.DataFrame(headers,columns='image start seconds field flat cloud fwhm airmass magzpt col_offset row_offset sky dx dy peak saturation'.split())
    h.to_csv(folder/'frames.csv',index=False,float_format='%.10f')
    for r,v in phot.items():
        pd.DataFrame(v,columns=['image',*stars.name]).to_csv(folder/f'counts{r}.csv',index=False,float_format='%.3f')
if __name__=='__main__':
    import sys
    reduce(Path(sys.argv[1]),pd.read_csv(D/'manifest.csv'),pd.read_csv(D/'stars.csv'))
