# leftovers: pooled correlation, slightly eccentric orbits against the early speeds, locked planet wave with activity in all speeds
import numpy as np
import fit as F
from fit import load,PAP,ALL,H,C,design,best
from latent import setup,like,fit as lfit,P0
I,t,v,e,fw,S=load(PAP); m=np.isfinite(fw)
r=v.copy(); 
for i in set(I): r[I==i]-=0
G=dict(H03=8.95,H15=-13.16+0,COR07TER=14.29,COR14TER=-5.42,COR14DRS=17.6)
vv=v.copy()
print('pooled width-speed correlation, raw speeds %.2f; speeds with each set\'s mean removed %.2f'%(np.corrcoef(fw,v)[0,1],np.corrcoef(fw,v-np.array([v[I==i].mean() for i in I]))[0,1]))
for i in sorted(set(I)): k=I==i; print(i,k.sum(),'r %.2f'%np.corrcoef(fw[k],v[k])[0,1],'width range %.0f'%np.ptp(fw[k]))
# eccentric orbits fitted to the paper speeds, then early speeds
def kep(t,P,e,w,Tp):
    M=2*np.pi*(((t-Tp)/P)%1); E=M+e*np.sin(M)
    for _ in range(20): E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    n=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); return np.cos(n+w)+e*np.cos(w)
ins=[i for i in ALL if i in set(I)]; I2,t2,v2,e2,_,_=load(('C98',)); one=np.ones((len(t2),1)); Ln=best(I2,t2,v2-23150,e2,one,['C98'],tie=False)[0]
from concurrent.futures import ProcessPoolExecutor
def job(a):
    P,ec,w,tp=a; x=design(I,t,[kep(t,P,ec,w,tp*P)],ins); L,b,cv,_=best(I,t,v-23180,e,x,ins,tie=False)
    if b[-1]<=0: return None
    return L,a,b[-1],best(I2,t2,v2-23150-b[-1]*kep(t2,P,ec,w,tp*P),e2,one,['C98'],tie=False)[0]-Ln
J=[(P,ec,w,tp) for P in(3700,4000,4300,4650,5000,5500,6500) for ec in(0,.08,.2,.35) for w in np.arange(0,2*np.pi,np.pi/4) for tp in np.arange(0,1,1/12) if ec or w==0]
with ProcessPoolExecutor(8) as ex: R=[r for r in ex.map(job,J,chunksize=8) if r]
top=max(r[0] for r in R); print('orbits tried',len(J),'best',max(R,key=lambda r:r[0])[1:])
for d in(3,): 
    q=[r for r in R if r[0]>top-d]; b=max(q,key=lambda r:r[3]); print('orbits within %d of the best fit to the paper speeds: %d; early speeds, orbit minus flat: from %.1f to %.1f'%(d,len(q),min(r[3] for r in q),b[3]),'least bad',b[1],'K %.1f'%b[2])
b=max(R,key=lambda r:r[0]+r[3]); print('best on both together',b)
x0=best(I,t,v-23180,e,design(I,t,[],ins),ins,tie=False)[0]; print('gain on the paper speeds over no planet: best of all %.1f, best circular %.1f, orbit best on both %.1f'%(top-x0,max(r[0] for r in R if r[1][1]==0)-x0,b[0]-x0))
# locked wave plus activity, all speeds
for nm,sel in(('paper',PAP),('all',ALL)):
    D=setup(sel); w=np.cos(2*np.pi*(D['T']-(2017.73-2017.5)*365.25)/4650)*(D['kind']==0); X=np.c_[D['B'].T,w]; f=lfit(D,None,True); from scipy.optimize import minimize
    o=minimize(lambda p:-like(p,D,X),f['p'],method='L-BFGS-B',options=dict(maxiter=60)); l,bb,cv=like(o.x,D,X,True,True); print(nm,'locked wave with activity: K %.1f+-%.1f (published 19.8), dlnL %.1f'%(bb[-1],cv[-1,-1]**.5,l-f['l']))
    if nm=='all':
        for act in(False,True):
            a=lfit(D,None,act); b_=lfit(D,4650.,act); print('all speeds, activity',act,'no planet %.1f'%a['l'],'free-phase 4650 d %.1f K %.1f+-%.1f peak %.1f'%(b_['l'],b_['K'],b_['eK'],b_['peak']))
