# Gaia epochs with the phase of the speed orbit: likelihood of the published orbit (0.23 mas, i 55 or 127) for every node angle, against no orbit
import numpy as np
from red import load
from orbit import base
d,n=load(); t=d['t']; X=base(d,1); sp,cp=np.sin(d['psi']),np.cos(d['psi'])
def lnL(y,X,s):
    from scipy.optimize import minimize_scalar
    def f(lj): w=1/(d['s']**2+np.exp(2*lj)); W=np.sqrt(w); b=np.linalg.lstsq(X*W[:,None],y*W,rcond=None)[0]; return .5*((y-X@b)**2*w).sum()-.5*np.log(w).sum()
    o=minimize_scalar(f,bounds=(-6,0),method='bounded',options=dict(xatol=.02)); return -o.fun
def orb(P,e,Tpk,w,inc,Om,a):
    # Tpk: time (yr after 2017.5) of greatest recession for a circular orbit; star orbit; position angle Om; returns east, north
    u=2*np.pi*(t-Tpk)/P  # argument of latitude, zero at the ascending (receding) node
    x,y=a*np.cos(u),a*np.sin(u)*np.cos(inc); return x*np.sin(Om)+y*np.cos(Om),x*np.cos(Om)-y*np.sin(Om)
def along(*q): E,N=orb(*q); return E*sp+N*cp
if __name__=='__main__':
    y=d['y']; L0=lnL(y,X,0); print('visits',len(y),'measurements',n)
    for P,pk in((4650,2017.73),(4400,2017.57),(4860,2017.92)):
        for inc in(55,127):
            L=np.array([lnL(y-along(P/365.25,0,pk-2017.5,0,np.radians(inc),O,.23),X,0) for O in np.radians(np.arange(0,360,5))])-L0; k=L.argmax()
            print('P %d i %d: lnL(orbit)-lnL(none) best %.1f at node %d deg, mean over nodes %.1f, share of nodes above -3: %.2f'%(P,inc,L[k],5*k,np.log(np.exp(L).mean()),(L>-3).mean()))
    # any phase
    M=[(pk,inc,O) for pk in np.arange(0,12.73,.5) for inc in(55,127) for O in range(0,360,15)]
    L=np.array([lnL(y-along(4650/365.25,0,pk,0,np.radians(inc),np.radians(O),.23),X,0) for pk,inc,O in M])-L0; print('any phase: best %.1f'%L.max(),M[L.argmax()],'average %.1f'%np.log(np.exp(L).mean()))
    rng=np.random.default_rng(2); r=[]
    for i in range(60):
        O,inc=rng.uniform(0,2*np.pi),np.radians(rng.choice([55,127])); q=(4650/365.25,0,.23,0,inc,O,.23); yy=along(*q)+rng.normal(0,np.hypot(d['s'],.05)); r.append(lnL(yy-along(*q),X,0)-lnL(yy,X,0))
    print('planted published orbit: lnL gain 5/50/95%%: %.1f %.1f %.1f'%tuple(np.percentile(r,[5,50,95])))
