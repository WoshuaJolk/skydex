"""Score the preregistered predictions against translated orbits.
Run from south. Scientific inputs are public DECam calibrated images.
"""
from matching import *
from astropy.io import fits
import json,hashlib,shutil,contextlib
dest=Path('products')
hold=dest/'force'
hold.mkdir(exist_ok=True,parents=True)
imgdir=Path('cache')
def path(r):return imgdir/(r.key+'-'+str(r.hdu)+'.fits')
grid=np.arange(-18,19,dtype=float)*2.55
xi,yi=np.meshgrid(grid,grid);qc=np.hypot(xi,yi)>4.
shifts=np.r_[[[0.,0.]],np.stack([xi[qc],yi[qc]],1)]
def fixed(r,ref='c4d_250506_064522',save=hold,fpath=None,extra=0.):
    if r.key==ref:ref='c4d_250425_090531'
    temp=imgdir/(ref+'-'+str(r.hdu)+'.fits')
    if fpath is not None:temp=Path(fpath)
    with contextlib.ExitStack() as cc:
        f=cc.enter_context(fitsio.FITS(str(temp),'r') if temp.exists() else openimg(ref))
        g=cc.enter_context(fitsio.FITS(str(path(r)),'r'))
        n=1 if temp.exists() else int(r.hdu)
        d,s,tpl,w,p,m=diff(f,g,n,idx=1)
        m.update(hdu=int(r.hdu),key=r.key,test=r.test,ref=ref,date=r.date,mjd=r.mjd,pra=r.pra,pde=r.pde)
        ssigma=mad(s[::4,::4]);rsigma=mad(tpl[::4,::4]);m['sci_sig']=ssigma;m['ref_sig']=rsigma
        xy=w.all_world2pix(shifts/np.array([np.cos(np.deg2rad(r.pde))*3600.,3600.])+[r.pra,r.pde],0)
        X,Y=xy.T;a,b=xy[0]
        safe=(X>=15)&(Y>=15)&(X<d.shape[1]-15)&(Y<d.shape[0]-15)
        # Define controls by field coverage. Infer dead template pixels from zero support.
        jx=np.rint(X).astype(int);jy=np.rint(Y).astype(int)
        safe[safe]&=(tpl[jy[safe],jx[safe]]!=0)
        sy,sx=np.mgrid[-6:7,-6:7]
        c=np.stack([y[:,None,None]+v for y,v in [(Y,sy),(X,sx)]])
        samp=ndi.map_coordinates(d,c,order=1,cval=np.nan)
        amp=samp[:,6,6]
        ker=p[5:18,5:18];k=ker-np.mean(ker)
        matched=(samp*k).sum((1,2))/(k*k).sum()
        aper=(samp*((sx**2+sy**2)<=16)).sum((1,2))
        baseline=np.nanmedian(amp[safe]);sigma=mad(amp[safe]);out=(amp-baseline)/sigma
        alt=(matched-np.nanmedian(matched[safe]))/mad(matched[safe]);out[~safe]=np.nan;alt[~safe]=np.nan
        z,sig=amp[0]/m['sigma'],m['sigma']
        m.update(s=float(out[0]),alt=float(alt[0]),peak=float(z),sd=float(sigma),med=float(baseline),x=float(a),y=float(b),n=int(safe.sum()),mag=float(m['magzero']-2.5*np.log10(max(.01,amp[0]/m['peak']))),max=float(np.nanmax(out[1:])))
        # Small reproducibility stamps kept for subpixel astrometry and viewing.
        ry,rx=np.mgrid[-46:47,-46:47];stack=np.stack([ndi.map_coordinates(u,np.array([ry+b,rx+a]),order=1) for u in [d,s,tpl]])
        print(r.test,r.date,r.key,'s %.2f alt %.2f peak %.2f mag %.2f N %d'%(m['s'],m['alt'],z,m['mag'],safe.sum()),flush=True)
        name=r.key+'-'+str(r.hdu)
        np.savez_compressed(save/(name+'.npz'),sc=out,alt=alt,xy=xy,stamps=stack,kernel=p)
        (save/(name+'.json')).write_text(json.dumps(m,default=float))
        return m
