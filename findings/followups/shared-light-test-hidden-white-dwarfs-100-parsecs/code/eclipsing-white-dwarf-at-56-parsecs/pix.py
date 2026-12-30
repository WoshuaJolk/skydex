# where on the image the light goes missing: difference image per sector, against the place of the star and of its neighbours
import json,csv,warnings,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
warnings.filterwarnings('ignore')
F=json.load(open('fit.json')); P,T0,w=F['P'],F['T0'],F['w']
for s in(28,68,92,95):
    h=fits.open(f'tc/{s}.fits'); d=h[1].data; c=d['FLUX'].astype(float); t=d['TIME'].astype(float); g=np.isfinite(t)&(d['QUALITY']==0)&np.isfinite(c).all((1,2)); t,c=t[g],c[g]; im=np.median(c,0); y,x=np.mgrid[:13,:13]; sky=im<np.percentile(im,25); c=c-np.median(c[:,sky],1)[:,None,None]; im=np.median(c,0); W=WCS(h[2].header); X0,Y0=W.all_world2pix([[319.189064-0*1,-25.787227]],0)[0]
    n=np.round((t-T0)/P); u=t-T0-n*P; M=[]
    for j in np.unique(n):
        i=(n==j)&(abs(u)<w*.42); o=(n==j)&(abs(u)>w*.6)&(abs(u)<w*1.6)
        if i.sum()<2 or (o&(u<0)).sum()<2 or (o&(u>0)).sum()<2: continue
        M.append((c[o&(u<0)].mean(0)+c[o&(u>0)].mean(0))/2-c[i].mean(0))
    M=np.array(M); D=np.mean(M,0); q=np.hypot(x-X0,y-Y0); box=q<2.6; rng=np.random.default_rng(1)
    def cen(I): z=np.where(box,I,0); f=z.sum(); return (z*x).sum()/f,(z*y).sum()/f,f
    a=cen(D); b=cen(im); B=np.array([cen(M[rng.integers(0,len(M),len(M))].mean(0)) for _ in range(500)]); near=lambda R:np.percentile(np.hypot(*(B[:,:2]-np.array(b[:2])).T),R)*21
    print('sector %d: %d eclipses, light lost %.1f+-%.1f e/s = %.2f%% of the star image; centre of the missing light minus centre of the star: x %+.1f+-%.1f, y %+.1f+-%.1f arcsec'%(s,len(M),a[2],B[:,2].std(),100*a[2]/b[2],21*(a[0]-b[0]),21*B[:,0].std(),21*(a[1]-b[1]),21*B[:,1].std()),'| neighbours x,y arcsec:',[(round(21*(p[0]-X0),0),round(21*(p[1]-Y0),0),r['phot_rp_mean_mag'][:4]) for r in csv.DictReader(open('nb.csv')) if 1<float(r['sep'])<35 for p in[W.all_world2pix([[float(r['ra']),float(r['dec'])]],0)[0]]])
