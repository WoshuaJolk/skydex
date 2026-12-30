# controls on the paper's speeds: (A) indicators reshuffled between observing runs, (B) a real planet as published and no activity in the speeds, (C) activity only
import sys,numpy as np
from latent import *
D=setup(PAP); n=D['n']; t=D['t']; I=load(PAP)[0]; run=np.r_[0,np.cumsum(np.diff(np.sort(t))>20)]; r_=np.empty(n,int); r_[np.argsort(t)]=run
def two(y): 
    q=[fit(D,P,act,y=y)['l'] for P,act in((None,False),(4650.,False),(None,True),(4650.,True))]; return [q[1]-q[0],q[2]-q[0],q[3]-q[2]]
base=fit(D,4650.,False); act=fit(D,None,True)
def job(a):
    k,s=a; rng=np.random.default_rng(s); y=D['y'].copy()
    if k=='A':
        # circular shift in time of the indicators, within each spectrograph family
        for fam in('H','C'):
            m=np.where(np.char.startswith(I,fam))[0]; m=m[np.argsort(t[m])]; j=np.roll(m,rng.integers(3,len(m)-3)); y[n+m]=D['y'][n+j]
            S=D['kind']==2; Ts=D['T'][S]; idx=np.where(S)[0]
            if fam=='H': pos={x:i for i,x in enumerate(t[m])}; v={t[a]:None for a in m}; src={t[a]:t[b] for a,b in zip(m,j)}; val={x:D['y'][i] for x,i in zip(Ts,idx)}; 
            if fam=='H':
                for x,i in zip(Ts,idx): y[i]=val.get(src[x],y[i])
    else:
        if k=='B': p=base['p'].copy(); lin=19.8*np.cos(2*np.pi*(t-(2017.73-2017.5)*365.25)/4650); a=0
        else: p=act['p'].copy(); lin=0; a=1
        p=p.copy(); al=np.where(D['kind']==0,p[3]*a,np.where(D['kind']==1,1,p[4])); r=D['dt']/(500*np.exp(p[1])); K=np.outer(al,al)*(np.exp(2*p[0])*(1+np.sqrt(3)*r)*np.exp(-np.sqrt(3)*r)+np.exp(2*p[2])*D['E10'])+np.exp(2*(p[5] if a else np.log(5)))*D['E10']*D['same']; K[np.diag_indices_from(K)]+=D['e2']+np.exp(2*p[6+D['g']])
        y=np.linalg.cholesky(K+1e-6*np.eye(len(K)))@rng.standard_normal(len(K)); y[:n]+=lin
    return k,two(y)
if __name__=='__main__':
    N=int(sys.argv[2]); print('real: planet alone, activity alone, planet added to activity',np.round(two(D['y']),1))
    with ProcessPoolExecutor(int(sys.argv[1])) as ex: R=list(ex.map(job,[(k,s) for k in 'ABC' for s in range(N)]))
    for k,nm in zip('ABC',('indicators shifted','planet, no activity','activity, no planet')):
        q=np.array([r for a,r in R if a==k]); print(nm,len(q),'| medians %.1f %.1f %.1f'%tuple(np.median(q,0)),'| activity gain >= real: %d'%(q[:,1]>=15.3).sum(),'| activity beats planet by the real margin (6): %d'%((q[:,1]-q[:,0])>=6).sum(),'| planet alone gain >= 9.3: %d'%(q[:,0]>=9.3).sum(),'| planet on top <= 0.7: %d'%(q[:,2]<=.7).sum())
