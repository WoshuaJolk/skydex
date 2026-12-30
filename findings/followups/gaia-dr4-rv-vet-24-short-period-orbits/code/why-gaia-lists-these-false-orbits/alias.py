# does a slow curve alone, on the real Gaia dates, give back the published short period?
import numpy as np,red,orbit as O
from scan import N,lsq
from multiprocessing import Pool
NM={'4735187463722707968':'HIP 15255','31251045334952960':'HIP 14614','1491634483976350720':'TOI-1416','2586715870164766464':'BD+12 168B','2359289449102200192':'HIP 4801','6610000744953155456':'HIP 113161'}
def one(i):
    d,_=red.load(f'ea/{i}.csv'); y,t,p=d['y'],d['t'],d['psi']; n=len(y); T=np.ptp(t); B=O.base(d); J3=O.base(d,3); P=float(N[i]['period'])/365.25; rng=np.random.default_rng(1)
    j=min(np.r_[0,np.geomspace(.005,.3,40)],key=lambda j:(lambda w:lsq(J3,y,w)-2*np.log(w).sum())(1/np.hypot(d['s'],j))); s=np.hypot(d['s'],j); w=1/s; q=np.linalg.lstsq(J3*w[:,None],y*w,rcond=None)[0]; M=J3@q
    f=np.arange(365.25/200,365.25/5,1/(5*T)); Q=np.linalg.qr(B*w[:,None])[0]; Qs=[]
    for x in f: a=2*np.pi*x*t; c,z=np.cos(a),np.sin(a); u,v=np.sin(p)*w,np.cos(p)*w; X=np.c_[u*c,u*z,v*c,v*z]; X=X-Q@(Q.T@X); Qs.append(np.linalg.qr(X)[0])
    Qs=np.array(Qs)
    def top(Y): Y=Y*w[:,None]; Y=Y-Q@(Q.T@Y); return (np.einsum('kil,is->kls',Qs,Y)**2).sum(1)
    out=[]; near=abs(f-1/P)<1.2/T; exp=near.mean()
    for m in(M,M*0): G=top(m[:,None]+rng.normal(0,1,(n,500))*s[:,None]); b=G.argmax(0); out.append((near[b].mean(),np.median(G[near].max(0)),np.median(G.max(0))))
    nf=top(M[:,None])[:,0]; k=nf.argmax(); C=np.linalg.inv((J3*w[:,None]).T@(J3*w[:,None])); C2=O.base(d,2); q2=np.linalg.lstsq(C2*w[:,None],y*w,rcond=None)[0]; e2=np.sqrt(np.diag(np.linalg.inv((C2*w[:,None]).T@(C2*w[:,None]))))
    ob=top(y[:,None])[:,0]
    return '%s: published %.2f d | curve alone, no noise: best short period %.2f d | with noise: best period is the published one in %.3f of 500 (chance %.4f), without the curve %.3f | gain at published P: star %.0f, curve sims %.0f, plain sims %.0f | acceleration (2x) %.3f+-%.3f %.3f+-%.3f mas/yr2, noise %.3f, plx %.2f'%(NM[i],P*365.25,365.25/f[k],out[0][0],exp,out[1][0],ob[near].max(),out[0][1],out[1][1],2*q2[5],2*e2[5],2*q2[6],2*e2[6],j,q2[2])
if __name__=='__main__':
    with Pool(6) as p:
        for l in p.imap(one,NM): print(l)
