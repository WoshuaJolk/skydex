# noise test and rival models for each flagged star -> cause.csv
import csv,sys,json,numpy as np,orbit as O,red
from scan import N,S,lsq,tib
from multiprocessing import Pool
def one(i):
    d,nc=red.load(f'ea/{i}.csv'); y,t,p=d['y'],d['t'],d['psi']; n=len(y); r=N[i]; P=float(r['period'])/365.25; e=float(r['eccentricity'] or 0); tp=float(r['t_periastron'] or 0)/365.25; B=O.base(d); T=np.ptp(t); rng=np.random.default_rng(int(i)%2**32)
    f=np.arange(1/20.,365.25/1.2,1/(5*T)); fs=f>365.25/200 # short = below 200 days, as in the entry
    ang=np.c_[np.sin(2*p),np.cos(2*p),np.sin(3*p),np.cos(3*p)]; O_=tib(d,P,e,(tp/P)%1)
    # one noise term per star, fitted with the best of all models, so that no rival is favoured
    def L(M,j): w=1/np.hypot(d['s'],j); return lsq(M,y,w)-2*np.log(w).sum()
    J=np.r_[0,np.geomspace(.005,.3,40)]; ml=lambda M:min(L(M,j) for j in J)
    a=2*np.pi*f[:,None]*t
    def sc(w,Y): # best circular orbit for columns of Y at each frequency
        Q=np.linalg.qr(B*w[:,None])[0]; Z=Y*w[:,None]; Z=Z-Q@(Q.T@Z); out=[]
        for k in range(0,len(f),256):
            c,s=np.cos(a[k:k+256]),np.sin(a[k:k+256]); u,v=np.sin(p)*w,np.cos(p)*w; M=np.stack([u*c,u*s,v*c,v*s],2); M=M-np.einsum('ij,kjl->kil',Q@Q.T,M); q,_=np.linalg.qr(M); out.append((np.einsum('kil,is->kls',q,Z)**2).sum(1))
        return np.concatenate(out) # gain[f, sim]
    m={'line':ml(B),'orbit':ml(np.c_[B,O_]),'curve':ml(O.base(d,2)),'jerk':ml(O.base(d,3)),'angle':ml(np.c_[B,ang]),'curve+angle':ml(np.c_[O.base(d,2),ang])}; j0=min(J,key=lambda j:L(B,j)); jb=min(J,key=lambda j:min(L(np.c_[B,O_],j),L(O.base(d,3),j),L(np.c_[B,ang],j)))
    w=1/np.hypot(d['s'],j0); g=sc(w,y[:,None])[:,0]; 
    # long orbits: best circular one above 500 days
    lo=f<365.25/500; wb=1/np.hypot(d['s'],jb); gb=sc(wb,y[:,None])[:,0]
    sims=rng.normal(0,1,(n,400))*np.hypot(d['s'],j0)[:,None]; G=sc(w,sims)[fs].max(0); near=abs(f-1/P)<1.5/T
    # does the published orbit still help once the curve (and jerk) is in?
    J3=O.base(d,3); after=ml(J3)-ml(np.c_[J3,O_]); after_a=ml(np.c_[B,ang])-ml(np.c_[B,ang,O_])
    k={'line':5,'orbit':12,'curve':7,'jerk':9,'angle':9,'curve+angle':11}; bic={a_:m[a_]+k[a_]*np.log(n) for a_ in m}; mn=min(bic.values())
    return i,dict(n=n,P=P*365.25,type=r['solution_type'],j0=j0,gain=g[near].max(),best_short=g[fs].max(),bestP=365.25/f[fs][g[fs].argmax()],p_noise=float((G>=g[near].max()).mean()),sim_med=float(np.median(G)),gain_long=gb[lo].max(),gain_here=gb[near].max(),after_jerk=after,after_angle=after_a,**{'bic_'+a_:bic[a_]-bic['line'] for a_ in bic})
if __name__=='__main__':
    with Pool(9) as q: R=q.map(one,open('ids.txt').read().split(),chunksize=1)
    K=['id']+list(R[0][1]); open('cause.csv','w').write(','.join(K)+'\n'+''.join(','.join([i]+[(f'{r[k]:.3f}' if isinstance(r[k],float) else str(r[k])) for k in K[1:]])+'\n' for i,r in R))
    for i,r in R: print(i,r['type'][:12],'n%d P %.2f noise %.3f | gain at P %.0f, best short %.0f at %.2f d; single stars reach %.0f, share >= gain at P %.3f | BIC minus line: orbit %.0f curve %.0f jerk %.0f angle %.0f both %.0f | orbit gain after jerk %.0f after angle %.0f'%(r['n'],r['P'],r['j0'],r['gain'],r['best_short'],r['bestP'],r['sim_med'],r['p_noise'],r['bic_orbit'],r['bic_curve'],r['bic_jerk'],r['bic_angle'],r['bic_curve+angle'],r['after_jerk'],r['after_angle']))
