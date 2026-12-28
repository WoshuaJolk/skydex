"""Single eclipse times and depths of TIC 317250623, all 11 TESS sectors"""
from bary import shift
import glob,sys,numpy as np,pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
from multiprocessing import Pool
P,T0,PH=19.6052115,2040.62808,.59401;RA,DE=122.992758,-84.232323
def load(s,rad):
    f=fits.open(glob.glob(f'tc/s{s}/*.fits')[0]);h=f[1].data;x,y=WCS(f[2].header).all_world2pix(RA,DE,0);t=np.array(h['TIME'],float)+shift(f,RA,DE)[0];F=np.array(h['FLUX'],float);g=(h['QUALITY']==0)&np.isfinite(t)&np.isfinite(F).all((1,2));t,F=t[g],F[g];yy,xx=np.indices(F.shape[1:]);r=np.hypot(xx-x,yy-y);m=np.median(F,0);k=(r>3.5)&(m<np.percentile(m[r>3.5],35));return t,((F-np.median(F[:,k],1)[:,None,None])*np.clip(rad+.5-r,0,1)).sum((1,2)),(x,y,m.max())
def sh(d,p,exp):
    z=0
    for u in(np.arange(5)-2)/5*exp:z=z+np.clip((p[1]-abs(d+u))/(p[1]*p[2]),0,1)/5
    return 1-p[0]*z
def one(a):
    s,rad=a;t,l,q=load(s,rad);exp=np.median(np.diff(t))*24;o=[]
    for w,off in((1,0),(2,PH)):
        for n in range(-30,110):
            c=T0+(n+off)*P;d=(t-c)*24;k=abs(d)<9
            if k.sum()*exp<9 or (abs(d)<3).sum()*exp<2:continue
            D,V=d[k],l[k]/np.median(l[k]);H=2.84 if w==1 else 2.43;b=None
            for t0 in(-.6,0,.6):
                f=lambda p:(sh(D-p[3],[p[0],p[1],p[2]],exp)*(p[4]+p[5]*D/10)-V);r=least_squares(f,[.09 if w==1 else .019,H,.4,t0,1,0],x_scale=[.01,.1,.1,.1,.01,.01],bounds=([0,1,.05,-3,.5,-1],[.5,5,1,3,2,1]),loss='soft_l1',f_scale=.002)
                if b is None or r.cost<b.cost:b=r
            p=b.x;u=f(p);sg=1.48*np.median(abs(u));C=np.linalg.pinv(b.jac.T@b.jac)*sg**2*max(1,.02/exp*0+1);both=min(((D-p[3])<-p[1]).sum(),((D-p[3])>p[1]).sum())*exp;ins=(abs(D-p[3])<p[1]).sum()*exp/(2*p[1]);o.append((rad,s,w,n,c+p[3]/24,p[3]*60,C[3,3]**.5*60,p[0],C[0,0]**.5,2*p[1],p[2],sg,both,ins))
    return o
if __name__=='__main__':
    with Pool(8) as p:R=sum(p.map(one,[(s,r) for r in(1.6,2.6) for s in(11,12,13,27,38,39,65,66,67,93,94)],1),[])
    d=pd.DataFrame(R,columns='aperture sector which n t late_min err_min depth ed hours ingress scatter side_h inside'.split());d.to_csv('times.csv',index=False,float_format='%.6g');d.t=d.t.round(4);print(d.to_string(float_format='%.4g'))
