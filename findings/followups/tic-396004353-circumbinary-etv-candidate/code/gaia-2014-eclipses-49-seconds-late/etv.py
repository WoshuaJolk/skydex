"""Eclipse times of TIC 396004353 from the 2-minute TESS data, one shift per sector for primary and secondary eclipses. Own code: average light curve of all sectors (splines in phase, after aligning), then a shift, scale and slope per sector."""
import glob,numpy as np,csv,sys
from astropy.io import fits
from scipy.interpolate import LSQUnivariateSpline
P,T0=.131531246,1601.385451
def load(f,col='PDCSAP_FLUX'):
    h=fits.open(f);d=h[1].data;k=(d['QUALITY']==0)&np.isfinite(d['TIME'])&np.isfinite(d[col])&(d[col]>0);t=np.array(d['TIME'][k],float);y=np.array(d[col][k],float);y/=np.median(y);return h[0].header['SECTOR'],t,y
def phase(t,P=P,T0=T0):return ((t-T0)/P+.25)%1-.25
def norm(t,y,P=P):    # divide by a running level: mean over 8 whole orbits
    o=np.argsort(t);t,y=t[o],y[o];b=np.floor((t-t[0])/(4*P)).astype(int);u=np.unique(b);m=np.array([[t[b==k].mean(),y[b==k].mean(),(b==k).sum()] for k in u]);m=m[m[:,2]>.8*np.median(m[:,2])];return t,y/np.interp(t,m[:,0],m[:,1])
def templ(p,y,w=None):    # periodic spline
    x=np.r_[p-1,p,p+1];z=np.r_[y,y,y];o=np.argsort(x);x,z=x[o],z[o];x=x+np.arange(len(x))*1e-12
    kn=np.r_[np.arange(-.9,-.07,.02),np.arange(-.07,.07,.0035),np.arange(.07,.43,.02),np.arange(.43,.57,.005),np.arange(.57,.93,.02),np.arange(.93,1.07,.0035),np.arange(1.07,1.43,.02),np.arange(1.43,1.57,.005),np.arange(1.57,1.7,.02)]
    kn=np.sort(kn);kn=kn[np.r_[True,np.diff(kn)>.001]];s=LSQUnivariateSpline(x,z,kn,k=3)
    for _ in range(2):r=z-s(x);k=abs(r)<4*1.48*np.median(abs(r));s=LSQUnivariateSpline(x[k],z[k],kn,k=3)
    return s
def shift(p,y,s,lo,hi):    # phase shift in seconds with error
    k=(p>lo)&(p<hi);x,z=p[k],y[k];d=0.
    for _ in range(6):
        g=s.derivative()(x-d);A=np.c_[s(x-d),np.ones(k.sum()),x-(lo+hi)/2,-g];c=np.linalg.lstsq(A,z,rcond=None)[0];r=z-A@c;d+=c[3]/c[0]
    q=abs(r)<4*1.48*np.median(abs(r));A,z=A[q],z[q];c=np.linalg.lstsq(A,z,rcond=None)[0];r=z-A@c;e=np.sqrt(np.linalg.inv(A.T@A)[3,3]*r.var());return (d+c[3]/c[0])*P*86400,e/c[0]*P*86400
def run(col='PDCSAP_FLUX'):
    L=[];
    for f in sorted(glob.glob('lc/*396004353*_lc.fits')):n,t,y=load(f,col);t,y=norm(t,y);L.append((n,t,y))
    S=np.zeros(len(L))
    for _ in range(4):
        s=templ(np.concatenate([phase(t-a/86400) for (n,t,y),a in zip(L,S)]),np.concatenate([y for n,t,y in L]));S=np.array([shift(phase(t),y,s,-.09,.09)[0] for n,t,y in L])
    out=[]
    for (n,t,y) in L:a,b=shift(phase(t),y,s,-.09,.09),shift(phase(t),y,s,.41,.59);w=shift(phase(t),y,s,.12,.40);out.append((n,t.mean(),*a,*b))
    return L,s,np.array(out)
if __name__=='__main__':
    for c in('PDCSAP_FLUX','SAP_FLUX'):
        L,s,o=run(c);print(c)
        for r in o:print('  S%d BTJD %.2f primary %.2f +- %.2f secondary %.2f +- %.2f s'%tuple(r))
        if c[0]=='P':np.savetxt('etv.txt',o,fmt='%.4f',header='sector btjd primary err secondary err (s)')
