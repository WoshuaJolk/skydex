"""Two moving copies of a known line pattern (from solved, bright binaries) against the 51 raw spectra of TIC 154424475.
p = K1 K2 e w gamma light2 strength1 strength2 blur1 blur2; per visit: free level and slope"""
import sys,numpy as np
from scipy.optimize import least_squares
from scipy.ndimage import gaussian_filter1d as gf
import spec2
from spec2 import x,gx,C,P
_q=np.loadtxt('templ.npz.txt');TP=dict(g=_q[:,1],d=_q[:,2],e=_q[:,3]);Tm=spec2.T.copy();NV=len(Tm);OK=spec2.OK;W=np.sqrt(spec2.W);Y=spec2.Y;dv=(gx[1]-gx[0])*C
X1=(x-x.mean())/(x[-1]-x.mean())
def mod(p,s,T=None):
    spec2.T=Tm if T is None else T;v1,v2=spec2.vel(np.r_[p[:5],0]);a=gf(s,np.hypot(p[8],1e-3)/dv)*p[6];b=gf(s,np.hypot(p[9],1e-3)/dv)*p[7]
    return np.array([(1-p[5])*np.interp(x-np.log1p(u/C),gx,a)+p[5]*np.interp(x-np.log1p(w/C),gx,b) for u,w in zip(v1,v2)])
def resid(p,s,y=None,use=None):
    y=Y if y is None else y;M=mod(p,s);o=[]
    for k in(range(NV) if use is None else use):
        w=W[k];r=(y[k]-M[k])*w;A=np.c_[(1+M[k])*w,X1*w];c=np.linalg.lstsq(A,r,rcond=None)[0];o.append(r-A@c)
    return np.concatenate(o)
LO=np.array([15,-120,.3,1.2,-30,0,.4,.4,0,0.]);HI=np.array([70,140,.85,2.8,0,.5,1.8,1.8,40,40]);XS=np.array([1,3,.01,.03,.5,.03,.05,.1,5,5.])
def fit(s,z,y=None,use=None,fix={},nf=25):
    z=np.array(z,float);fr=[i for i in range(10) if i not in fix]
    for i,v in fix.items():z[i]=v
    def full(q):p=z.copy();p[fr]=q;return p
    r=least_squares(lambda q:resid(full(q),s,y,use),np.clip(z[fr],LO[fr]+1e-6,HI[fr]-1e-6),bounds=(LO[fr],HI[fr]),x_scale=XS[fr],diff_step=1e-4,max_nfev=nf);return 2*r.cost,full(r.x),r
def mass(p):s=1.0361e-7*(1-p[2]**2)**1.5*(p[0]+p[1])**2*P;return s*p[1],s*p[0]
Z0=[42,50,.62,2.,-15,.28,1.,1.,8,8]
def job(a):
    nm,k2,h=a;use=None if h=='all' else [k for k in range(NV) if k%2==(h=='odd')];z=list(Z0)
    if k2==0:c,p,r=fit(TP[nm],z,use=use,fix={1:50,5:0.,7:1.,9:8.})
    else:z[1]=k2;c,p,r=fit(TP[nm],z,use=use)
    return a,c,p
if __name__=='__main__':
    import time;from multiprocessing import Pool
    t=time.time();resid(np.array(Z0),TP['g']);print('one call %.3f s'%(time.time()-t))
    J=[(n,k,h) for n in('g','d','e') for h in('all','even','odd') for k in(0,35,60)]
    with Pool(8) as q:
        for a,c,p in q.imap(job,J):print(*a,'chi2 %.1f'%c,'K %.2f %.2f e %.4f w %.1f gam %.2f light %.3f strength %.2f %.2f blur %.0f %.0f'%(*p[:3],np.degrees(p[3]),*p[4:]),'masses %.3f %.3f'%mass(p),flush=True)
