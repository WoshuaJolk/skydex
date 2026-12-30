"""Separate the pair and the star 12.94 arcsec south on cyan frames."""
import numpy as np,pandas as pd
from pathlib import Path
import warnings
from astropy.io import fits
from astropy.wcs import WCS,FITSFixedWarning
from astropy.time import Time
from scipy.ndimage import map_coordinates
from extract import stamps
D=Path(__file__).resolve().parent
grid=np.mgrid[-7:8,-7:8]
def deblend(file,stars):
    img,h=fits.getdata(file,header=True)
    for k in list(h):
        if k.startswith(('A_','B_','AP_','BP_','PC1_','PC2_')):del h[k]
    with warnings.catch_warnings():
        warnings.simplefilter("ignore",FITSFixedWarning)
        w=WCS(h)
    dt=(Time(h['MJD-OBS'],format='mjd').jyear-2017.5)/3.6e6
    x,y=w.all_world2pix(stars.ra+dt*stars.pmra.fillna(0)/np.cos(np.deg2rad(stars.dec)),stars.dec+dt*stars.pmdec.fillna(0),0)
    for _ in range(3):
        _,_,_,sx,sy,_=stamps(img,x,y)
        x+=np.nanmedian(sx[1:-1])
        y+=np.nanmedian(sy[1:-1])
    # Extract subpixel-aligned stamps. Estimate the image profile from field
    # stars only and fit both sources with a common background.
    def patches(x,y):
        coords=grid[:,None,:,:]+np.array([y,x])[:,:,None,None]
        return map_coordinates(img.astype(float),coords,order=3,mode='constant',cval=np.nan)
    z=patches(x[1:-1],y[1:-1])
    r=np.hypot(*grid)
    z-=np.nanmedian(z[:,r>5],axis=1)[:,None,None]
    norms=z[:,r<4].sum(1)
    templates=z/norms[:,None,None]
    pr=np.nanmedian(templates,axis=0)
    masks=r<=4
    def solve(a,b):
        return np.linalg.lstsq(a,b,rcond=None)[0]
    comp=solve(np.column_stack([pr[masks],np.ones(masks.sum())]),np.nan_to_num(z[:,masks].T))[0]
    comp[~np.isfinite(norms)]=np.nan
    # Fit on the original detector grid, using both 4-pixel neighborhoods.
    j,i=np.indices(img.shape)
    region=(np.hypot(i-x[0],j-y[0])<=4)|(np.hypot(i-x[-1],j-y[-1])<=4)
    def model(k):
        return map_coordinates(pr,[j[region]-y[k]+7,i[region]-x[k]+7],order=3)
    a,b,sky=solve(np.column_stack([model(0),model(-1),np.ones(region.sum())]),img[region])
    return [file.stem,a,*comp,b]
def run(directory):
    st=pd.read_csv(D/'stars.csv')
    rows=[]
    for name in pd.read_csv(D/'manifest.csv').image:
        if name.endswith('c'):
            with warnings.catch_warnings():
                warnings.simplefilter('ignore',RuntimeWarning)
                rows.append(deblend(directory/(name+'.fits'),st))
    pd.DataFrame(rows,columns=['image',*st.name]).to_csv(directory/'profile_fit.csv',index=False,float_format='%.3f')
if __name__=='__main__':
    import sys
    run(Path(sys.argv[1]))
