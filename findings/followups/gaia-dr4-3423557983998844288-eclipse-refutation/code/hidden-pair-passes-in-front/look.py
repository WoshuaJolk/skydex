"""TESS pixels: light curves of the target and its bright neighbours, and the image of the light lost in the dip"""
import numpy as np,pandas as pd,glob,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
NB=pd.read_csv('nb.csv');NB['sep']=np.hypot((NB.ra-92.354113)*np.cos(np.radians(22.4)),NB.dec-22.401849)*3600
def load(s,strict=False):
    h=fits.open(glob.glob(f'c{s}/*.fits')[0]);d=h[1].data;F=d['FLUX'].astype(float);q=d['QUALITY'];ok=(d['TIME']>0)&np.isfinite(F).all((1,2))&(F.sum((1,2))!=0)&((q&~(128+4096+32768))==0);F=F[ok];t=d['TIME'][ok].astype(float);w=WCS(h[2].header);x,y=w.all_world2pix(NB.ra,NB.dec,0);med=np.median(F,0);bg=med<np.percentile(med,15);b=np.median(F[:,bg],1);return t,F-b[:,None,None],b,q[ok],x,y,np.c_[d['POS_CORR1'][ok],d['POS_CORR2'][ok]]
if __name__=='__main__':
    for s in(43,44,45,71,72):
        t,F,b,q,x,y,pc=load(s);print(s,'time %.2f-%.2f n %d cad %.1f min'%(t[0],t[-1],len(t),np.median(np.diff(t))*1440),'target pixel',x[NB.sep.argmin()].round(2),y[NB.sep.argmin()].round(2))
    t,F,b,q,x,y,pc=load(44);h=(t-2509.308)*24;i=abs(h)<1;o=(abs(h)>3)&(abs(h)<9);D=F[o].mean(0)-F[i].mean(0);I=F[o].mean(0);np.set_printoptions(linewidth=220,suppress=True,precision=0)
    print('in',i.sum(),'out',o.sum(),'bkg in/out',b[i].mean(),b[o].mean());print('mean image');print(I);print('light lost');print(D)
    B=NB.assign(x=x,y=y)[(NB.g<16.7)&(x>-1)&(x<15)&(y>-1)&(y<15)].sort_values('sep');print(B[['source_id','g','rp','sep','x','y']].round(2).to_string())
    k=np.argsort(-D.ravel())[:5];print('brightest lost pixels (row,col)',[(j//15,j%15,round(D.ravel()[j])) for j in k])
