"""Aperture photometry of the galaxy, its neighbour, check stars and blank spots in ATLAS and Catalina cutouts.
usage: CZY_DATA=<folder with web/ps1.csv and cut/> python3 measure_images.py set.zip [...]   -> phot_<set>.csv
Flux in microjansky (AB); each image is calibrated on Pan-STARRS stars. Cutouts come from the public CATCH service."""
import os
import numpy as np,pandas as pd,io,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits;from astropy.wcs import WCS;from astropy.stats import sigma_clipped_stats
D=os.environ.get('CZY_DATA','.')+'/'
RA,DE=185.50471,16.99556; NB=(185.50170,16.99656)
def stars():
    a=pd.read_csv(D+'web/ps1.csv').replace(-999,np.nan);X=a.raMean.values*np.cos(np.radians(DE));Y=a.decMean.values;m=a.rMeanPSFMag.values
    p=a[(a.rMeanPSFMag<19.6)&(a.rMeanPSFMag>13.8)&((a.iMeanPSFMag-a.iMeanKronMag).abs()<.07)&((a.gMeanPSFMag-a.rMeanPSFMag)<1.35)]
    ok=[]                                     # contamination by every neighbour within 11 arcsec below 3 percent in total
    for x,y,r in zip(p.raMean*np.cos(np.radians(DE)),p.decMean,p.rMeanPSFMag):
        q=np.hypot(X-x,Y-y)*3600;n=(q>1)&(q<11)&np.isfinite(m);ok.append((10**(-.4*(m[n]-r))).sum()<.03)
    return p[ok]
def ap(d,x,y,r,rin,rout):
    i0=max(int(y-rout-2),0);j0=max(int(x-rout-2),0);c=d[i0:int(y+rout+3),j0:int(x+rout+3)]
    yy,xx=np.mgrid[i0:i0+c.shape[0],j0:j0+c.shape[1]];R=np.hypot(xx-x,yy-y)
    b=c[(R>rin)&(R<rout)&np.isfinite(c)]
    if len(b)<20:return np.nan,np.nan
    _,m,s=sigma_clipped_stats(b,sigma=2.5);w=np.clip(r+.5-R,0,1)
    if not np.isfinite(c[w>0]).all() or (w>0).sum()<3: return np.nan,np.nan
    return ((c-m)*w).sum(),s*np.sqrt((w**2).sum()*(1+w.sum()/len(b)))

import sys,zipfile
S=stars();g,r,i=[S[b+'MeanPSFMag'].values for b in 'gri'];M={'c':.49*g+.51*r,'o':.55*r+.45*i,'none':.35*g+.35*r+.30*i}
X=S[['raMean','decMean']].values;sep=np.hypot((X[:,0]-RA)*np.cos(np.radians(DE)),X[:,1]-DE)*3600
CK=[k for k in np.argsort(sep) if 16.5<r[k]<19.3][:6]            # check stars: never used for the zero point
rng=np.random.default_rng(7);BL=[]
al=pd.read_csv(D+'web/ps1.csv')
while len(BL)<24:                                                 # fixed blank spots 0.6-4 arcmin away
    a=rng.uniform(0,2*np.pi);q=rng.uniform(.6,4)/60;ra,de=RA+q*np.cos(a)/np.cos(np.radians(DE)),DE+q*np.sin(a)
    if np.min(np.hypot((al.raMean-ra)*.956,al.decMean-de))*3600>11: BL.append((ra,de))
def one(nm,h,R_as=4.5):
    k=[q for q in h if q.data is not None and q.data.ndim==2][0];d=k.data.astype(float);w=WCS(k.header);sc=np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600
    rr=max(R_as/sc,1.6);f=nm[:-5].rsplit('_',2);flt=f[1];m=M.get(flt,M['none']);A=lambda p:np.array([ap(d,x,y,rr,max(12/sc,rr*2.2),max(24/sc,rr*2.2+4)) if -.5<x<d.shape[1]-.5 and -.5<y<d.shape[0]-.5 else (np.nan,)*2 for x,y in w.all_world2pix(np.atleast_2d(p),0)])
    F=A(X);use=np.ones(len(X),bool);use[CK]=False;ok=use&(F[:,0]>10*F[:,1])&np.isfinite(m)&(r>14.2)&(r<18.2)
    if ok.sum()<4: return None
    z=m[ok]+2.5*np.log10(F[ok,0]);Z=np.median(z);zs=1.48*np.median(abs(z-Z));good=abs(z-Z)<max(3*zs,.05);wz=1/((1.0857*F[ok,1]/F[ok,0])**2+.015**2);Z=np.average(z[good],weights=wz[good]);u=10**(-.4*(Z-23.9))
    t=A([(RA,DE)])[0]*u;n=A([NB])[0]*u;b=A(BL)[:,0]*u;c=F[CK]*u;o=dict(src=f[0],filt=flt,mjd=float(f[2]),nref=int(good.sum()),zpscat=zs,scale=sc,f=t[0],e=t[1],nb=n[0],enb=n[1],bmed=np.nanmedian(b),bsc=1.48*np.nanmedian(abs(b-np.nanmedian(b))))
    for j,k in enumerate(CK): o[f'ck{j}']=c[j,0]
    return o
if __name__=='__main__':
    for s in sys.argv[1:]:
        z=zipfile.ZipFile(D+'cut/'+s);R=[];bad=0
        for nm in z.namelist():
            try:
                o=one(nm,fits.open(io.BytesIO(z.read(nm))))
                if o: R.append(o)
                else: bad+=1
            except Exception as ex: bad+=1;print(nm,str(ex)[:90])
        q=pd.DataFrame(R);q.to_csv('phot_'+s[:-4]+'.csv',index=False);print(s,len(q),'measured',bad,'bad')
        q['cam']=q.src.str.split('_').str[0]
        print(q.groupby(['src','filt'])[['f','e','nb','bsc','zpscat','nref','scale','ck0','ck1','ck2']].median().round(2).to_string())
