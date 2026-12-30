# speeds to expect at CORALIE's present zero point, no drift against drift (jump as on other stars), and orbit without the old spectra
import numpy as np, fit as T
from astropy.time import Time
S={}
for k,kw in {'no drift':dict(jump=(46,13)),'drift':dict(jump=(46,13),trend=True),'entry':{}}.items(): f=T.F(**kw); b=f.fit(n=8); T.show(k,f,b); S[k]=(f,b)
def pred(f,q,L,t): return L[1]+(L[2]*t/365.25 if len(L)>2 else 0)+T.kamp(q[6],np.arccos(q[5]),np.exp(q[0]),q[1])*T.vshape(np.array([t]),np.exp(q[0]),q[1],q[2],q[3])[0]
def err(f,b,t):
    J=b.jac; cv=np.linalg.pinv(J.T@J); g=[]
    for i in range(7):
        h=1e-3*[1,1,100,1,1,1,1][i]; q=b.x.copy(); q[i]+=h; r=b.x.copy(); r[i]-=h; g.append((pred(f,q,f.parts(q,True)[0],t)-pred(f,r,f.parts(r,True)[0],t))/2/h)
    L,e=f.parts(b.x,True); extra=np.hypot(e[1],e[2]*(t/365.25-1.5) if len(L)>2 else 0); return np.sqrt(np.array(g)@cv@np.array(g)+extra**2)
for d in('2027-02-01','2027-04-01','2027-06-01','2027-08-01','2028-02-01','2028-06-01','2029-03-01'):
    t=Time(d).jd-T.T0; print(d,' '.join('%s %.0f +- %.0f'%(k,pred(f,b.x,f.parts(b.x,True)[0],t)+3330,err(f,b,t)) for k,(f,b) in S.items()))
