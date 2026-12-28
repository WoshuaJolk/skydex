"""TESS full-frame cutouts, 13 x 13 pixels, averaged to 30 minutes; the download is deleted after each sector"""
import subprocess,zipfile,io,os,sys,numpy as np,warnings;warnings.filterwarnings('ignore')
from concurrent.futures import ThreadPoolExecutor as T
from astropy.io import fits
from astropy.wcs import WCS
os.makedirs('tc',exist_ok=True);RA,DE=92.5951059,-60.6686551
S=[int(s) for s in '1 2 4 5 6 7 8 9 10 11 12 13 27 28 29 30 31 32 33 34 35 36 37 38 39 61 62 63 64 65 66 67 68 69 87 88 89 90 93 95 96 97 98'.split()]
def g(s):
    if os.path.exists(f'tc/{s}.npz'):return 1
    f=f'tc/{s}.zip'
    for _ in range(2):
        subprocess.run(['curl','-sL','-m','200',f'https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={RA}&dec={DE}&y=13&x=13&units=px&sector={s}','-o',f])
        try:
            z=zipfile.ZipFile(f);h=fits.open(io.BytesIO(z.read([n for n in z.namelist() if n.endswith('fits')][0])));d=h[1].data;q=d['QUALITY']==0;t=d['TIME'][q].astype(float)+56999.5;x=d['FLUX'][q].astype(float);ok=np.isfinite(t)&np.isfinite(x.sum((1,2)))&(abs(x).sum((1,2))>0);t,x=t[ok],x[ok];k=np.floor(t*48);u=np.unique(k);a,b=WCS(h[2].header).all_world2pix(RA,DE,0)
            np.savez_compressed(f'tc/{s}.npz',t=np.array([t[k==i].mean() for i in u]),n=np.array([(k==i).sum() for i in u]),x=np.array([x[k==i].mean(0) for i in u]).astype('f4'),px=float(a),py=float(b));os.remove(f);print(s,len(u),flush=True);return 1
        except Exception as e:print(s,repr(e)[:80],flush=True)
    return 0
print(sum(T(3).map(g,S)),'sectors')
