"""Own photometry of the PTF images of August and September 2011"""
import numpy as np,pandas as pd,warnings,os;warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
RA,DE=351.810471,30.738785
p=pd.read_csv('ps1_field.csv');p=p[(p.psfFlux>0)&(p.psfQfPerfect>.85)].copy();p['m']=8.9-2.5*np.log10(p.psfFlux);M=p.pivot_table(index='objID',columns='filterID',values='m',aggfunc='median');C=p.groupby('objID')[['ra','dec']].median();S=M.join(C).dropna(subset=[1,2]);S=S[(S[1]<19)&(S[2]>14.3)];S['c']=S[1]-S[2];me=(np.hypot((S.ra-RA)*np.cos(np.radians(DE)),S.dec-DE)*3600<1.5).values
def ap(d,x,y,r=4.,a=9,b=15):
    X,Y=int(round(x)),int(round(y));h=b+2
    if X<h or Y<h or X>=d.shape[1]-h or Y>=d.shape[0]-h:return np.nan,np.nan,np.nan,np.nan
    c=d[Y-h:Y+h+1,X-h:X+h+1].astype(float);yy,xx=np.mgrid[Y-h:Y+h+1,X-h:X+h+1];cx,cy=x,y
    for _ in range(4):
        q=np.hypot(xx-cx,yy-cy);s=np.median(c[(q>a)&(q<b)]);w=np.clip(c-s,0,None)*(q<4);
        if w.sum()<=0:break
        cx,cy=(w*xx).sum()/w.sum(),(w*yy).sum()/w.sum()
    q=np.hypot(xx-cx,yy-cy);s=np.median(c[(q>a)&(q<b)]);f=((c-s)*np.clip(r+.5-q,0,1)).sum();return f,cx-x,cy-y,(c-s)[q<3].max()
if __name__=='__main__':
    for l in open('ptf_images.txt'):
        n,t,f=l.split();t=float(t);b=int(f)
        try:h=fits.open('im/'+os.path.basename(n));d=h[0].data;H=h[0].header
        except Exception as E:print(n[-60:],'bad',repr(E)[:50]);continue
        x,y=WCS(H).all_world2pix(S.ra.values,S.dec.values,0);R=np.array([ap(d,i,j) for i,j in zip(x,y)]);m=-2.5*np.log10(np.where(R[:,0]>0,R[:,0],np.nan));k=np.isfinite(m)&~me&(np.hypot(R[:,1],R[:,2])<2.5);z=m-S[b].values
        A=np.c_[np.ones(len(z)),S.c.values-.75]
        if k.sum()<6:print('%.3f f%d only %d stars'%(t,b,k.sum()));continue
        w=k.copy()
        for _ in range(6):c=np.linalg.lstsq(A[w],z[w],rcond=None)[0];r=z-A@c;s=1.48*np.median(abs(r[w]));w=k&(abs(r)<3.5*max(s,.01))
        print('%.4f %s star %.3f  comparison scatter %.3f (%d stars)  shift of the star %.2f %.2f pix, peak %.0f, others shift %.2f %.2f  size %s'%(t,' gr'[b],m[me][0]-c[0],s,w.sum(),R[me][0,1],R[me][0,2],R[me][0,3],np.median(R[k,1]),np.median(R[k,2]),d.shape))
