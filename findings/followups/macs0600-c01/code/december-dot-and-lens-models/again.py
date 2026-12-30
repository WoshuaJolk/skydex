"""again.py: the table of lens models over one range of redshifts (2.4, 2.9, 3.1): images in the two public models; how much nearer to the main galaxy the place would have to lie for a second image in our fitted ones; true misses of the fitted models. Its output is models.txt."""
import json,numpy as np,relics as l,extras as e,rebuilt as r,refit as f,many as m
RA,DE=90.035729,-20.149158
for n in('glafic','lenstool'):
    M=l.load(n)
    for z in(2.0,2.4,2.9,3.1): (x,y,bx,by),I=l.images(M,RA,DE,z); print(n,'z',z,len(I),'images:',' ; '.join('west %.1f north %.1f from the place, times %.1f, %.2f years'%(a-x,b-y,mu,t) for a,b,mu,t in I if abs(mu)>.05),flush=True)
R=sorted(json.load(open('refit.json')),key=lambda q:q['cost'])[0]; turn=tuple(R['turn'])
def spiral(L): return L[[min(np.hypot(q[0]-a,q[1]-b) for a,b in((31.8,-46.2),(-17.6,-59.2),(25.3,-31.8)))>1.5 for q in L]]
from scipy.optimize import least_squares
t=np.radians(turn[0]*-65.6+turn[1]); t2=np.radians(turn[0]*-.7+turn[1]); p0=np.zeros(24); p0[2]=np.log(.232/.7/(1-.232/.7)); p0[3]=t; p0[8]=np.log(.531/.7/(1-.531/.7)); p0[9]=t2
for name,L in(('fitted',None),('with 31 small galaxies',spiral(e.make()))):
    e.NOW[0]=L; p=np.array(R['p']) if L is None else least_squares(f.fun,np.array(R['p']),args=(turn,p0),loss='soft_l1',f_scale=2,max_nfev=60).x; M=f.build(p,turn); A=r.alpha(M,m.GX,m.GY); s=np.array(r.SN); u=-s/np.hypot(*s)
    for z in(2.4,2.9,3.1):
        first=None
        for d in np.arange(0,40,1.):
            b,I=m.images(M,tuple(s+u*d),z,A); k=sum(abs(q[2])>.05 for q in I)
            if k>1: first=(float(d),k,[[round(float(v),1) for v in q[:3]] for q in I[:4]]); break
        J=r.jac(M,np.full(400,s[0]),np.linspace(-10,-50,400),r.ratio(z)); D=J[0]*J[3]-J[1]*J[2]; Y=np.linspace(-10,-50,400); c=Y[1:][D[1:]*D[:-1]<0]; print(name,'z',z,'one image until the place lies',first,'arcsec nearer; critical line straight north at',c.round(1),flush=True)
    miss=[]
    for k,(z,P) in f.F.items():
        fr=r.ratio(z); a=r.alpha(M,P[:,0],P[:,1]); B=(P-fr*np.c_[a]).mean(0)
        # images of the family's middle source
        class Q: pass
        U=m.GX-fr*A[0]-B[0]; V=m.GY-fr*A[1]-B[1]; 
        for x,y in P:   # nearest exact image by Newton from the observed place
            best=None
            for dx in np.arange(-3,3.1,1.):
                for dy in np.arange(-3,3.1,1.):
                    q=np.array([x+dx,y+dy])
                    for _ in range(25):
                        a=r.alpha(M,q[:1],q[1:]); g=np.array([q[0]-fr*a[0][0]-B[0],q[1]-fr*a[1][0]-B[1]]); J=r.jac(M,q[:1],q[1:],fr); JM=np.array([[J[0][0],J[1][0]],[J[2][0],J[3][0]]]); s_=np.linalg.solve(JM,g); s_*=min(1,1.5/max(np.hypot(*s_),1e-9)); q=q-s_
                        if np.hypot(*s_)<1e-4: break
                    else: continue
                    h=np.hypot(q[0]-x,q[1]-y); best=h if best is None else min(best,h)
            miss.append(best if best is not None else 99)
    miss=np.array(miss); print(name,'exact misses: middle %.2f, rms %.2f (of those found), above 3 arcsec: %d of %d, largest %.1f'%(np.median(miss),np.sqrt((miss[miss<50]**2).mean()),(miss>3).sum(),len(miss),miss[miss<50].max()),flush=True)
