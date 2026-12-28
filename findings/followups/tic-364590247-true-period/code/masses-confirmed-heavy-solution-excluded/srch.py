from orb import *
import multiprocessing as mp,time,pickle
from scipy.optimize import minimize
def f(z):
    K1,K2,a,b,g,l=z;e=np.hypot(a,b)
    if e>.93 or not(5<K1<120 and 5<K2<120 and .2<l<.8):return 1e6+1e5*e
    return like([K1,K2,e,np.arctan2(b,a),g,l])
def go(s):
    g=np.random.default_rng(s);B=None;t=time.time()
    c=[]
    for _ in range(80):
        e=g.uniform(.3,.88);w=g.uniform(-np.pi,np.pi);K=g.uniform(25,70);z=np.array([K,K*g.normal(1,.05),e*np.cos(w),e*np.sin(w),23,.5]);c.append((f(z),z))
    for v,z in sorted(c,key=lambda a:a[0])[:2]:
        r=minimize(f,z,method='Nelder-Mead',options=dict(maxfev=330,xatol=1e-3,fatol=.05,initial_simplex=np.vstack([z]+[z+np.eye(6)[i]*[4,4,.05,.05,1,.03][i] for i in range(6)])))
        if B is None or r.fun<B[0]:B=(r.fun,r.x)
    return B
if __name__=='__main__':
    t=time.time();print([like([42,43,.79,.5,23,.5]) for _ in range(10)][0],(time.time()-t)/10,N,DV,flush=True);t=time.time()
    with mp.Pool(10) as q:R=q.map(go,range(10),chunksize=1)
    R.sort(key=lambda a:a[0]);pickle.dump(R,open('srch.pkl','wb'))
    for v,z in R[:12]:print('%.1f K %.1f %.1f e %.3f w %.1f g %.2f l %.3f'%(v,z[0],z[1],np.hypot(z[2],z[3]),np.degrees(np.arctan2(z[3],z[2])),z[4],z[5]))
    print(np.round(like([R[0][1][0],R[0][1][1],np.hypot(*R[0][1][2:4]),np.arctan2(R[0][1][3],R[0][1][2]),*R[0][1][4:]],out=True)[2],2),time.time()-t)
