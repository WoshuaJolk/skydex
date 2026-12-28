"""TIC 311464712: which mid-transit date fits the TESS images?"""
import numpy as np,glob
from astropy.io import fits
from astropy.wcs import WCS
from bary import shift
P=6.743355
for s in(70,83):
    f=fits.open(glob.glob(f'tc/s{s}/*.fits')[0]);h=f[1].data;b,k=shift(f,343.454696,3.897861);t=np.array(h['TIME'],float)+b;F=np.array(h['FLUX'],float);g=k&(h['QUALITY']==0)&np.isfinite(F).all((1,2));t,F=t[g],F[g];x,y=WCS(f[2].header).all_world2pix(343.454696,3.897861,0);yy,xx=np.indices(F.shape[1:]);r=np.hypot(xx-x,yy-y);a=np.clip(2.-r,0,1);m=np.median(F,0);sk=m<=np.percentile(m,25);y=(F*a).sum((1,2))-np.median(F[:,sk],1)*a.sum();y/=np.median(y)
    def depth(T0):
        n=np.round((t-T0)/P);hr=(t-T0-n*P)*24;D=[]
        for e in np.unique(n):
            i=(n==e)&(abs(hr)<1.);o=(n==e)&(abs(hr)>1.6)&(abs(hr)<5)
            if i.sum()>20 and (o&(hr<0)).sum()>25 and (o&(hr>0)).sum()>25:D.append(np.polyval(np.polyfit(hr[o],y[o],1),0)-y[i].mean())
        return D
    A=depth(3210.0563);B=depth(6210.0563);R=np.random.default_rng(2);Q=[]
    for _ in range(400):
        d=depth(3210.0563+R.uniform(.15,P-.15));Q+=[np.mean(d)] if len(d)>1 else []
    print('S%d'%s,'date 2460210.0563: dips (ppt)',np.round(np.array(A)*1000,1),'mean %.1f'%(1000*np.mean(A)),'| date in the entry 2463210.0563:',np.round(np.array(B)*1000,1),'mean %.1f'%(1000*np.mean(B)),'| scatter of 400 random dates %.1f, share as deep as the first %.1f%%'%(1000*np.std(Q),100*np.mean(np.array(Q)>=np.mean(A))))
