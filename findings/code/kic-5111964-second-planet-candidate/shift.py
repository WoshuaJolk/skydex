"""Is the ~0.5 arcsec offset real? Measure the same offset for the ordinary star images: all Gaia stars in the window, one common shift per quarter."""
import glob,warnings,numpy as np,pandas as pd
from concurrent.futures import ProcessPoolExecutor
from pix import one,psf,fit,RA,DEC,S
warnings.filterwarnings("ignore")
def work(f):
    A=pd.read_csv("data/gaia_field.csv"); A=A[np.hypot((A.ra-RA)*.763,A.dec-DEC)*3600<42]
    q,r,_=one(f)
    if r is None: return None
    x0,y0,M,out,wc,xa,ya=r; g=np.arange(-2.5,2.51,.25); Z=np.full((len(g),len(g)),np.nan); ok=np.isfinite(M); err=np.sqrt(np.clip(M,50,None))*.05+3
    D={n:np.full((len(g),len(g)),np.nan) for n in out}
    for j,dn in enumerate(g):
        for i,de in enumerate(g):
            P=[psf(M.shape,*(np.array(wc.wcs_world2pix(a+de/3600/.763,d+dn/3600,0))-[xa,ya])) for a,d in zip(A.ra,A.dec)]; X=np.array([p[ok] for p in P if p.sum()>.05]+[np.ones(ok.sum())]).T; w=1/err[ok]; b=np.linalg.lstsq(X*w[:,None],M[ok]*w,rcond=None)[0]; Z[j,i]=(((M[ok]-X@b)*w)**2).sum()
            x,y=wc.wcs_world2pix(RA+de/3600/.763,DEC+dn/3600,0)
            for n,(d0,e0,_) in out.items(): a,s,c=fit(d0,e0,x-xa,y-ya); D[n][j,i]=c
    j,i=np.unravel_index(np.nanargmin(Z),Z.shape); return q,g[i],g[j],{n:v for n,v in D.items()}
if __name__=="__main__":
    with ProcessPoolExecutor(4) as p: R=sorted([r for r in p.map(work,sorted(glob.glob("../pixels/*.fits.gz"))) if r],key=lambda r:r[0])
    e,n=np.array([r[1] for r in R]),np.array([r[2] for r in R]); print("star images, best shift per quarter (east, north) arcsec:",[(int(r[0]),float(r[1]),float(r[2])) for r in R]); print("mean shift of the ordinary images: east %+.2f +- %.2f, north %+.2f +- %.2f"%(e.mean(),e.std()/len(e)**.5,n.mean(),n.std()/len(n)**.5)); g=np.arange(-2.5,2.51,.25)
    for k in S:
        T=sum(r[3][k] for r in R); j,i=np.unravel_index(T.argmin(),T.shape); w=np.exp(-.5*(T-T.min())); w/=w.sum(); E,N=(w.sum(0)*g).sum(),(w.sum(1)*g).sum(); sE,sN=((w.sum(0)*(g-E)**2).sum())**.5,((w.sum(1)*(g-N)**2).sum())**.5
        # referred to the images themselves: shift each quarter's map by that quarter's own image offset
        Q=np.zeros_like(T)
        for r in R:
            a,b=int(round(r[1]/.25)),int(round(r[2]/.25)); Q+=np.roll(np.roll(r[3][k]-r[3][k].min(),-a,1),-b,0)
        m=slice(4,-4); q=Q[m,m]; gg=g[m]; v=np.exp(-.5*(q-q.min())); v/=v.sum(); E2,N2=(v.sum(0)*gg).sum(),(v.sum(1)*gg).sum(); print("%s: against the map: east %+.2f +- %.2f, north %+.2f +- %.2f | against the star images: east %+.2f, north %+.2f, chi2 of zero offset %.1f"%(k,E,sE,N,sN,E2,N2,q[len(gg)//2,len(gg)//2]-q.min()))
