"""Keep only what is needed from each SPHEREx cutout: image, noise, flags, star shape and wavelength at the star. Deletes the cutout afterwards"""
import glob,os,sys,time,warnings;warnings.filterwarnings('ignore')
import logging;logging.disable(50)
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
os.makedirs('pk',exist_ok=True)
S=np.loadtxt('cat.txt');K=[]
def one(f):
    h=fits.open(f,memmap=False);H=h[1].header;ny,nx=h[1].data.shape;w=WCS(H);x,y=w.all_world2pix(S[:,0],S[:,1],0);x0,y0=float(x[0]),float(y[0])
    wa=WCS(H,fobj=h,key='W');wa.sip=None;l,b=wa.wcs_pix2world([[x0,y0]],0)[0]
    E=h['EPSF'].data;X=x0-(H['CRPIX1A']-1);Y=y0-(H['CRPIX2A']-1);j=int(np.argmin(np.hypot(E['XCENTER']-X,E['YCENTER']-Y)))
    np.savez_compressed('pk/'+os.path.basename(f)[:-5],im=h[1].data,var=h['VARIANCE'].data,fl=h['FLAGS'].data,zo=h['ZODI'].data,lam=l,bw=b,psf=E['EPSF'][j],pl=E['CWAVE'][j],x=x,y=y,mjd=H['MJD-AVG'],det=int(H['DETECTOR']),X=X,Y=Y)
if __name__=='__main__':
    t0=time.time()
    while time.time()-t0<float(sys.argv[1]):
        F=[f for f in glob.glob('sp/*.fits') if time.time()-os.path.getmtime(f)>5]
        for f in F:
            if os.path.getsize(f)<10:continue
            try:one(f);open(f,'wb').write(b'done')
            except Exception as e:print(f,repr(e)[:120])
        time.sleep(1)
    print(len(glob.glob('pk/*.npz')))
