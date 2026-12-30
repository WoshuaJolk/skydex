# own light curves from the TESS images: aperture, sky and neighbour trends removed with the dips masked, then shape of the dip
import glob,sys,numpy as np,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from scipy.ndimage import median_filter
S={'a':('TIC 125287507',1.75721,2459642.870,2.5),'b':('TIC 288263486',1.99065,2460150.311,2.8)}
def sector(f,P,T0,D,r=2.0):
    h=fits.open(f); d=h[1].data; c=d['FLUX'].astype(float); t=d['TIME'].astype(float)+2457000; ok=np.isfinite(t)&(d['QUALITY']==0)&np.isfinite(c).all((1,2))&(np.nansum(c,(1,2))>0); t,c=t[ok],c[ok]
    if len(t)<200: return None
    b=np.floor(t*144).astype(int) if np.median(np.diff(t))<.006 else np.arange(len(t)); u,i=np.unique(b,return_inverse=True); n=np.bincount(i); t=np.bincount(i,t)/n; C=np.zeros((len(u),)+c.shape[1:]); np.add.at(C,i,c); C/=n[:,None,None]
    y,x=np.mgrid[:13,:13]; q=np.hypot(x-6,y-6); im=np.median(C,0); A=q<=r; sky=(q>4)&(im<np.percentile(im[q>4],35)); bg=np.median(C[:,sky],1); L=(C-bg[:,None,None]); f_=L[:,A].sum(1); ph=(t-T0+P/2)%P-P/2; out=abs(ph)>D/24*.75
    # trends shared by the outer pixels
    O=L[:,(q>4)]; O=O/np.maximum(np.median(O,0),50)-1; O=O[:,np.isfinite(O).all(0)]; O-=O.mean(0); U,s,V=np.linalg.svd(O,full_matrices=False); X=np.c_[np.ones(len(t)),U[:,:4],bg/np.median(bg)-1]; seg=np.r_[0,np.cumsum(np.diff(t)>.5)]; F=np.full(len(t),np.nan)
    for g in range(seg.max()+1):
        m=seg==g
        if m.sum()<80: continue
        w=out&m; k=w.copy()
        for _ in range(4): p=np.linalg.lstsq(X[k],f_[k],rcond=None)[0]; res=f_-X@p; e=1.4826*np.median(abs(res[k]-np.median(res[k]))); k=w&(abs(res)<4*e)
        z=(f_-X@p)/np.median(f_[k]); dt=np.median(np.diff(t[m])); tr=np.interp(t[m],t[w],median_filter(z[w],int(.9/dt)|1,mode='nearest')); F[m]=z[m]-tr; i=np.where(m)[0]; F[i[:4]]=np.nan; F[i[-4:]]=np.nan
    g=np.isfinite(F); t,F=t[g],F[g]; e=1.4826*np.median(abs(F-np.median(F))); g=(F<5*e)&(F>-.06); return t[g],F[g]*1e6,np.full(g.sum(),e*1e6),np.median(np.diff(t)),L[:,:,:],ok
def fold(a,r=2.0):
    n,P,T0,D=S[a]; O=[]
    for f in sorted(glob.glob(f'tc/{a}/*.fits')):
        s=int(f.split('-s')[1][:4]); q=sector(f,P,T0,D,r)
        if q is None: print(s,'empty'); continue
        O.append((s,)+q[:4])
    return O
def dep(t,y,e,P,T0,D):
    x=abs((t-T0+P/2)%P-P/2)*24; m=x<D/2*.8; w=1/e**2; return -(y*w)[m].sum()/w[m].sum(),w[m].sum()**-.5,m.sum()
if __name__=='__main__':
    for a in S:
        n,P,T0,D=S[a]
        for r in(1.5,2.0,3.0):
            O=fold(a,r); print(n,'aperture',r,' '.join('s%d: %.0f+-%.0f (noise %.0f)'%(s,*dep(t,y,e,P,T0,D)[:2],e[0]) for s,t,y,e,dt in O))
