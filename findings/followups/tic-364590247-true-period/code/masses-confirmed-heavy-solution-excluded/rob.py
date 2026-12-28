"""Does the orbit survive? leave out visits, other choices, and fake spectra with known answers"""
from orb import *
import multiprocessing as mp,time,sys
from scipy.optimize import minimize
Z0=np.array([40.8,42.6,.557,.551,.477])
def job(a):
    nm,use,two,st,seed=a;import orb
    if seed is not None:
        tr,sd=seed;g=np.random.default_rng(sd);K1,K2,e,w,l=tr;p=[K1,K2,e,w,23.,l];orb.Y=FAKE(p,g)
    def f(z):
        e=np.hypot(z[2],z[3])
        if e>.95 or not(5<z[0]<200 and 5<z[1]<200 and .15<z[4]<.85):return 1e6+1e5*e
        return like([z[0],z[1],e,np.arctan2(z[3],z[2]),23.,z[4]],use=use,two=two)
    z=np.array(st);t=time.time()
    r=minimize(f,z,method='Nelder-Mead',options=dict(maxfev=60 if two else 230,xatol=1e-3,fatol=.05,initial_simplex=np.vstack([z]+[z+np.eye(5)[i]*[3,3,.03,.03,.03][i] for i in range(5)])));z=r.x;e=np.hypot(z[2],z[3]);q=1.0361e-7*(1-e*e)**1.5*(z[0]+z[1])**2*P
    return nm,r.fun,z[0],z[1],e,np.degrees(np.arctan2(z[3],z[2])),z[4],q*z[1],q*z[0]
_t=like([40.8,42.6,.7835,np.radians(44.7),23.,.477],out=True)[1]
def FAKE(p,g):
    v1,v2=vels(p);Yf=np.zeros_like(Y)
    for k in range(len(T)):
        i1,f1=lin(v1[k]);i2,f2=lin(v2[k]);o=OK[k];h=lambda i,f:_t[i[o]]*(1-f[o])+_t[i[o]+1]*f[o];Yf[k][o]=(1-p[5])*h(i1,f1)+p[5]*h(i2,f2)+g.normal(size=o.sum())*E0[k][o]*.84
    return Yf
if __name__=='__main__':
    ph=((T-T0)/P+.5)%1-.5;c=np.floor((T-T0)/P+.5).astype(int);al=np.arange(len(T));near=[al[abs(T-t)<3] for t in(90.4,218.4,372.6,496.25,785.3,908.8,1067.6,1354.4,1632)]
    J=[('all',al,False,Z0,None)]+[('without %.0f'%T[q[0]],np.setdiff1d(al,q),False,Z0,None) for q in near]
    J+=[('odd visits',al[::2],False,Z0,None),('even visits',al[1::2],False,Z0,None),('two templates',al,True,Z0,None)]
    J+=[('start heavy',al,False,[53,54,.557,.551,.48],None),('start e=.9',al,False,[60,60,.65,.62,.48],None)]
    tru=[40.8,42.6,.7835,np.radians(44.7),.477];hv=[53.,55.,.80,np.radians(44.7),.477]
    J+=[('fake %d'%s,al,False,Z0,(tru,s)) for s in range(12)]+[('fake heavy %d'%s,al,False,Z0,(hv,s)) for s in range(3)]
    with mp.Pool(9) as q:
        for r in q.imap(job,J,chunksize=1):print('%-16s %.1f  K %.1f %.1f e %.3f w %.1f light2 %.3f  masses %.3f %.3f'%r,flush=True)
