import numpy as np,time
from model import *
from scipy.integrate import solve_ivp
print(ms.shape,star(.78),lost(.1,0),lost(1,0),lost(.5,1.2))
p=[.8,.55,.4,17.07,.2,.2,1.,np.pi/2,220.75,.3,-.1,1.,1.45,.3,20,1,1,0,0]
t=time.time();e,V,s=sim(p);print('seconds',time.time()-t,len(e))
e2,V2,_=sim(p,h=.05);print(len(e2));print(abs(e-e2).max(0) if len(e)==len(e2) else 'differ',abs(V-V2).max())
m=np.array(p[:3])
def f(t,y):
    X=y[:9].reshape(3,3);a=np.zeros((3,3))
    for i in range(3):
        for j in range(3):
            if i!=j:d=X[j]-X[i];a[i]+=G*m[j]*d/(d@d)**1.5
    return np.r_[y[9:],a.ravel()]
q=solve_ivp(f,(T0,389.),state(p),method='DOP853',rtol=1e-11,atol=1e-13);print('vs DOP853',abs(q.y[:,-1]-s).max())
