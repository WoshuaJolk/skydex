"""Single eclipse times, TESS full-frame images, all five sectors: star 1 and 2 eclipses kept apart"""
from bary import shift
import glob,numpy as np,pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
P,T0=4.4267628,1953.23695;RA,DE=206.160777,54.180885;R=[]
def load(s,rad):
    f=fits.open(glob.glob(f'tc/s{s}/*.fits')[0]);h=f[1].data;x,y=WCS(f[2].header).all_world2pix(RA,DE,0);t=np.array(h['TIME'],float)+shift(f,RA,DE)[0];F=np.array(h['FLUX'],float);g=(h['QUALITY']==0)&np.isfinite(t)&np.isfinite(F).all((1,2));t,F=t[g],F[g];yy,xx=np.indices(F.shape[1:]);r=np.hypot(xx-x,yy-y);m=np.median(F,0);k=(r>3.5)&(m<np.percentile(m[r>3.5],35));return t,((F-np.median(F[:,k],1)[:,None,None])*np.clip(rad+.5-r,0,1)).sum((1,2))
def cut(t,l,exp):
    o=[]
    for n2 in range(-300,700):
        c=T0+n2*P/2;d=(t-c)*24;a=abs(d)<5
        if a.sum()<14*(.5/max(exp,.1))*.5:continue
        q=a&(abs(d)>1.9)
        if min((q&(d<0)).sum(),(q&(d>0)).sum())<3 or (abs(d)<1.6).sum()*exp<2.2:continue
        w=np.polyfit(d[q],l[q],1);o.append((n2,d[a],l[a]/np.polyval(w,d[a])))
    return o
def sh(d,p,exp):   # trapezoid averaged over the exposure
    z=0
    for u in(np.arange(5)-2)/5*exp:z=z+np.clip((p[1]-abs(d+u))/(p[1]*p[2]),0,1)/5
    return 1-p[0]*z
if __name__=='__main__':
    for rad in(1.6,2.6):
        for s in(16,22,23,49):
            t,l=load(s,rad);exp=np.median(np.diff(t))*24;c=cut(t,l,exp);
            for k in(0,1):
                q=[z for z in c if z[0]%2==k]
                if not q:continue
                D=np.concatenate([z[1] for z in q]);V=np.concatenate([z[2] for z in q]);N=np.concatenate([np.full(len(z[1]),i) for i,z in enumerate(q)]);o=abs(D)>1.9;sg=1.48*np.median(abs(V[o]-1))
                f=lambda p:(V-sh(D-p[3+N],p,exp)*(1+p[3+len(q)+N]))/sg;r=least_squares(f,np.r_[.075,1.52,.4,np.zeros(len(q)),np.zeros(len(q))],loss='soft_l1');C=np.linalg.pinv(r.jac.T@r.jac);e=np.sqrt(np.diag(C)*max(1,(r.fun**2).mean()))
                for i,z in enumerate(q):R.append((rad,s,k+1,z[0],T0+z[0]*P/2+r.x[3+i]/24,r.x[3+i]*60,e[3+i]*60,r.x[0],r.x[1]*2))
    d=pd.DataFrame(R,columns='aperture sector star n_half t late_min err_min depth hours'.split());d.to_csv('times.csv',index=False,float_format='%.6f');print(d.groupby(['aperture','sector','star']).agg(n=('t','size'),t=('t','mean'),late=('late_min','mean'),scatter=('late_min','std'),err=('err_min','mean'),depth=('depth','first'),hours=('hours','first')).round(3))
