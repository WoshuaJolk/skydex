# best eccentric orbit at short (<200 d) and long (200 d - 30 yr) periods, for the stars that are not plain noise
import numpy as np,red,orbit as O,json
from scan import N,lsq,tib
from multiprocessing import Pool
from scipy.optimize import minimize
IDS='4735187463722707968 31251045334952960 1491634483976350720 2586715870164766464 2359289449102200192 6610000744953155456 1408047170490549888 1630671234001136128 3804464717784239488 6055291188816721024 5619019783959059584'.split()
def job(a):
    i,kind=a; d,_=red.load(f'ea/{i}.csv'); y,t=d['y'],d['t']; T=np.ptp(t); B=O.base(d); r=N[i]
    f=np.arange(365.25/200,365.25/5,1/(6*T)) if kind=='short' else 365.25/np.geomspace(200,11000,90); 
    J=np.r_[0,np.geomspace(.005,.3,30)]
    def ml(M): return min((lambda w:lsq(M,y,w)-2*np.log(w).sum())(1/np.hypot(d['s'],j)) for j in J)
    j=min(J,key=lambda j:(lambda w:lsq(O.base(d,3),y,w)-2*np.log(w).sum())(1/np.hypot(d['s'],j))); w=1/np.hypot(d['s'],j); Q=np.linalg.qr(B*w[:,None])[0]; Y=y*w; Y=Y-Q@(Q.T@Y); s,c=np.sin(d['psi'])*w,np.cos(d['psi'])*w; best=[]
    ph=np.arange(0,1,1/24)
    for x in f:
        for e in((0,.25,.5,.7,.85) if kind=='long' else(0,.3,.6)):
            E=O.kepler(2*np.pi*((t[None]*x-ph[:,None])%1),e); X,Z=np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E); M=np.stack([s*X,s*Z,c*X,c*Z],2); M=M-np.einsum('ij,kjl->kil',Q@Q.T,M); q,_=np.linalg.qr(M); g=(np.einsum('kil,i->kl',q,Y)**2).sum(1); k=g.argmax(); best.append((g[k],1/x,e,ph[k]))
    best.sort(reverse=True); b=None; lo,hi=((5/365.25,200/365.25) if kind=='short' else (200/365.25,30))
    for g,P,e,p in best[:12:2]:
        fn=lambda q:lsq(np.c_[B,tib(d,np.exp(q[0]),q[1],q[2])],y,w) if 0<=q[1]<.95 and lo<=np.exp(q[0])<=hi else 1e9
        z=minimize(fn,[np.log(P),e+.02,p],method='Nelder-Mead',options=dict(xatol=1e-4,fatol=.01,maxiter=400,initial_simplex=np.array([np.log(P),e+.02,p])+np.r_[[[0,0,0]],np.diag([.002 if kind=='short' else .1,.08,.05])])); v=ml(np.c_[B,tib(d,np.exp(z.x[0]),z.x[1],z.x[2])])
        if b is None or v<b[0]: b=(v,np.exp(z.x[0])*365.25,z.x[1])
    o=np.c_[B,tib(d,float(r['period'])/365.25,float(r['eccentricity'] or 0),(float(r['t_periastron'] or 0)/float(r['period']))%1)]; L0=ml(B); n=len(y)
    return i,kind,dict(n=n,gain=L0-b[0],P=b[1],e=b[2],gain_pub=L0-ml(o),gain_curve=L0-ml(O.base(d,2)),gain_jerk=L0-ml(O.base(d,3)),Ppub=float(r['period']))
if __name__=='__main__':
    with Pool(9) as p: R=p.map(job,[(i,k) for i in IDS for k in('short','long')],chunksize=1)
    D={}
    for i,k,r in R: D.setdefault(i,{})[k]=r
    json.dump(D,open('long.json','w'))
    for i,z in D.items(): s,l=z['short'],z['long']; print(i,'n%d published P %.2f gain %.0f | best short %.0f (P %.2f e %.2f) | best long %.0f (P %.0f d e %.2f) | curve %.0f jerk %.0f | long minus short %.0f'%(s['n'],s['Ppub'],s['gain_pub'],s['gain'],s['P'],s['e'],l['gain'],l['P'],l['e'],s['gain_curve'],s['gain_jerk'],l['gain']-s['gain']))
