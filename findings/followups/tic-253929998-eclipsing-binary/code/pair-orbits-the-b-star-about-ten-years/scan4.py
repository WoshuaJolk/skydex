import numpy as np, joint as J, json, sys
J.sH=J.sH*3
from runs import mb
from scipy.optimize import least_squares
from multiprocessing import Pool
def one(a):
    P,use,seed=a; r=np.random.default_rng(seed); best=(1e9,)
    lo=np.array([0,-np.inf,-np.inf,-np.inf,-np.inf,np.log(.3),np.log(.3)]); hi=np.array([.97,np.inf,np.inf,np.inf,np.inf,4.1,4.1]); L=np.log(P)
    f=lambda q:np.r_[J.solve(np.r_[L,q],use),(np.log(mb(np.r_[L,q])[0])-np.log(4))/.15]
    for _ in range(14):
        q=[r.uniform(.05,.93),r.uniform(0,1),*r.uniform(0,2*np.pi,2),np.arccos(r.uniform(-1,1)),*np.log(r.uniform(2,.8*P**.667*1.3+2,2))]
        try:b=least_squares(f,q,bounds=(lo,hi),x_scale=[.1,.05,.2,.2,.2,.2,.2],max_nfev=80)
        except Exception: continue
        if 2*b.cost<best[0]: x=np.r_[L,b.x]; best=(2*b.cost,P,b.x[0],np.degrees(np.arccos(abs(np.cos(b.x[4])))),mb(x)[1],J.solve(x,use,True)[1][4],list(x))
    return use,best
if __name__=='__main__':
    U=sys.argv[1]
    G=[8,9,9.6,10,10.4,10.8,11.2,12,12.8,14,16,18,21,30]
    with Pool(9) as p: o=p.map(one,[(P,U,s) for P in G for s in range(5)],chunksize=1)
    B={}
    for u,b in o:
        if b[0]<B.get(b[1] if len(b)>1 else 0,(1e9,))[0]: B[b[1]]=b
    for P in sorted(B): b=B[P]; print('P %.1f chi2 %.1f e %.2f tilt %.0f Mpair %.1f plx %.2f'%(P,b[0],b[2],b[3],b[4],b[5]))
    json.dump([B[P] for P in sorted(B)],open('scanH3_'+U+'.json','w'),default=float)
