"""Download small TESS image cutouts of V Sagittae (about 60 MB, a minute) and write one light curve per observing run, tess_s14.csv etc.: small aperture minus local sky, t is BJD - 2457000, f is brightness in TESS counts."""
import os,io,glob,zipfile,tempfile,urllib.request,concurrent.futures as cf,numpy as np,pandas as pd
from astropy.io import fits; from astropy.wcs import WCS
H0=os.path.dirname(os.path.abspath(__file__)); RA,DE=305.06124,21.10289; tmp=tempfile.TemporaryDirectory()
def get(s): zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(f'https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={RA}&dec={DE}&y=11&x=11&sector={s}',timeout=150).read())).extractall(f'{tmp.name}/{s}')
with cf.ThreadPoolExecutor(5) as ex: list(ex.map(get,(14,54,55,81,82)))   # sector 41 is left out: the star fell off the imaging area
for f in sorted(glob.glob(tmp.name+'/*/*.fits')):
    h=fits.open(f); d=h[1].data; x,y=WCS(h[2].header).all_world2pix(RA,DE,0); F=d['FLUX'].astype(float); t=d['TIME']
    yy,xx=np.mgrid[:11,:11]; r=np.hypot(xx-x,yy-y); m=np.nanmedian(F,0); sky=np.nanmedian(F[:,(r>3)&(m<np.nanpercentile(m,30))],1); fl=np.nansum(F[:,r<1.6],1)-sky*(r<1.6).sum(); k=(d['QUALITY']==0)&np.isfinite(t)&(fl>.5)
    n=int(f.split('-s')[1][:4]); z=pd.DataFrame(dict(t=t[k].round(4),f=fl[k].round().astype(int))); z.to_csv(f'{H0}/tess_s{n}.csv',index=False); print('run',n,'points',len(z))
