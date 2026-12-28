"""TESS light curves on one time scale, one shared dip shape, delay per half sector"""
import glob
from tyc import *
import bary
from astropy.io import fits
def flat(t,f,w=1.7):   # slow trend: running quadratic over 1.7 d (3 orbits)
    o=np.full(len(t),np.nan)
    for i in np.arange(0,len(t),max(1,len(t)//600)):
        k=abs(t-t[i])<w/2
        if k.sum()<30 or t[k].max()-t[i]<.4 or t[i]-t[k].min()<.4:continue
        x=t[k]-t[i];P=.5726115;A=np.c_[np.ones(k.sum()),x,x*x,H(x/P,4)[:,1:]];c=np.linalg.lstsq(A,f[k],rcond=None)[0];o[i]=c[0]+H(np.zeros(1),4)[0,1:]@c[3:]*0
    g=np.isfinite(o);return f/np.interp(t,t[g],o[g],left=np.nan,right=np.nan)
def load(s,kind='main'):
    if s==18:
        h=fits.open(glob.glob('t/tess-s0018*astrocut.fits')[0]);d=h[1].data;c=d['FLUX'].astype(float);sh,_=bary.shift(h,17.109932,52.524450);t=d['TIME']+sh;q=(d['QUALITY']==0)&np.isfinite(t);yy,xx=np.mgrid[:11,:11];r=np.hypot(yy-5,xx-5);b=np.nanmedian(c[:,r>4.2],1);f=c[:,r<2.6].sum(1)-b*(r<2.6).sum()
    else:
        pat={('main',58):'t/tess2022*_lc.fits',('main',85):'t/*tess-spoc*s0085*lc.fits',('alt',58):'t/*qlp*s0058*',('alt',85):'t/*qlp*s0085*',('tars',58):'t/*tars*s0058*',('tars',85):'t/*tars*s0085*'}[kind,s];d=fits.open(glob.glob(pat)[0])[1].data;n=d.columns.names;t=d['TIME'];f=(d['PDCSAP_FLUX'] if 'PDCSAP_FLUX' in n else d['SAP_FLUX'] if 'SAP_FLUX' in n else d['FLUX']).astype(float);q=(d['QUALITY']==0) if 'QUALITY' in n else np.ones(len(d),bool)
    q=q&np.isfinite(f)&np.isfinite(t);t,f=t[q].astype(float),f[q];b=.0208 if s==18 else .00695
    if s!=18:
        i=np.floor(t/b);u,j=np.unique(i,return_inverse=True);m=np.bincount(j);t,f=np.bincount(j,t)/m,np.bincount(j,f)/m
    f=flat(t,f/np.median(f));k=np.isfinite(f);t,f=t[k],f[k];return t,f,b
P0=.5726115
def shape(t,f,n=14,b=.00695):
    ph=(t-2900)/P0;k=np.ones(len(t),bool)
    for _ in range(4):
        A=H(ph,n);c=np.linalg.lstsq(A[k],f[k],rcond=None)[0];r=f-A@c;k=abs(r)<4*1.4826*np.median(abs(r[k]))
    m=np.arange(1,n+1);s=np.sinc(m*b/P0);c[1:n+1]/=s;c[n+1:]/=s;return c,k
def when(t,f,c,b,n=14):    # delay (min) of data against the shape and the clock P0 through 2900
    m=np.arange(1,n+1);s=np.sinc(m*b/P0);cc=c.copy();cc[1:n+1]*=s;cc[n+1:]*=s;D=np.arange(-60,60.1,.5);x=[]
    for d in D:
        q=H((t-d/1440-2900)/P0,n)@cc-1;A=np.c_[np.ones(len(t)),t-t.mean(),q];p=np.linalg.lstsq(A,f,rcond=None)[0];x.append(((f-A@p)**2).sum())
    x=np.array(x);j=x.argmin();l,h=max(0,j-4),j+5;s2=x[j]/(len(t)-5);q=np.polyfit(D[l:h]-D[j],x[l:h]/s2,2);return D[j]-q[1]/2/q[0],1/np.sqrt(q[0]),len(t)
def times(kind='main'):
    t,f,b=load(58,kind);c,k=shape(t,f);R=[]
    for s in(58,85):
        t,f,b=load(s,kind);d,e,n=when(t,f,c,b);r=f-1;L=[(t.min()+(t.max()-t.min())*i/6,t.min()+(t.max()-t.min())*(i+1)/6) for i in range(6)];q=[]
        for a,z in L:
            m=(t>=a)&(t<=z)
            if m.sum()>60:x=when(t[m],f[m],c,b);q.append((t[m].mean(),x[0],x[1]))
        q=np.array(q);sc=q[:,1]-np.polyval(np.polyfit(q[:,0],q[:,1],1),q[:,0]);R+=[(s,*x) for x in q];print(kind,s,'delay %.2f +- %.2f'%(d,e),'quarters',q[:,1].round(2),'+-',q[:,2].round(2),'depth',np.round(1-np.quantile(f,.01),4),flush=True)
    return c,pd.DataFrame(R,columns='sector t oc err'.split())
if __name__=='__main__':
    for kind in('main','alt'):c,d=times(kind);d.to_csv(f'tess_{kind}.csv',index=False)
