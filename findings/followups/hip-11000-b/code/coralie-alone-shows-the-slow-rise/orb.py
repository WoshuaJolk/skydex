# the entry's own likelihood (58 Gaia visits, Hipparcos-Gaia motion, 49 speeds), CORALIE zero points free or tied. best fits and BIC; then sampling
import sys,math,json,time,numpy as np; sys.path.insert(0,'e')
import model as M, slope as SL
from scipy.optimize import minimize
S=M.data(); t,y,e,ins,_=SL.table(); assert np.allclose((t-2017.5)*365.25,S['tv'],atol=.2)
SI=[np.where(ins==k)[0] for k in SL.I]; ROW=np.array([SL.I.index(k) for k in ins])
def rvL(vr,lrv,tied,sz=SL.SZ,extra=None):
    v=e**2+math.exp(2*lrv); w=1/v; r=y-vr; W=np.bincount(ROW,w,5); m=np.bincount(ROW,w*r,5)/W; L=-.5*(w*(r-m[ROW])**2+np.log(2*np.pi*v)).sum()
    if tied:   # the three fitted offsets against the usual ones, free common level
        d=m[2:]-SL.Z; V=1/W[2:]+sz**2; u=1/V; c=(u*d).sum()/u.sum(); L+=-.5*(u*(d-c)**2).sum()-.5*(np.log(V*W[2:]).sum())
    return L
G=S['m'].sum()
def lnL(q,tied,sz=SL.SZ):
    L1,L2,_,_=M.lnL(q,S,parts=True); return L1+L2+rvL(M.signal(q[:7],S)[2],q[8],tied,sz)
def pri(q): return .4<=q[0]<=3 and 0<=q[1]<=3 and 0<=q[2]<=.95 and abs(q[4])<=1 and math.log(1e-3)<q[7]<0 and math.log(.03)<q[8]<math.log(90)
def best(tied,n=24,seed=0,fix=None):
    h=np.random.default_rng(seed); b=None; pk=np.array(json.load(open('e/posterior.json'))['transit_peak'])
    f=lambda q:1e6 if not pri(q) else -lnL(q,tied)
    for k in range(n):
        q=pk.copy()
        if k: q=np.r_[h.uniform(.9,2.2),h.uniform(.2,1.2),h.uniform(0,.6),h.uniform(0,6.28),h.uniform(-.9,.9),h.uniform(0,6.28),h.uniform(0,6.28),pk[7:]]
        for _ in range(3): r=minimize(f,q,method='Nelder-Mead',options=dict(maxiter=1500,adaptive=True,xatol=1e-4,fatol=1e-3)); q=r.x
        if b is None or r.fun<b.fun: b=r
    return -b.fun,b.x
def line(tied,deg,acc=2):   # sky: straight path (acc=1), acceleration (2), jerk (3); speeds: polynomial
    X=S['X'][:,0,:]; dt=S['dt']; A=np.column_stack([X]+[X[:,:2]*dt[:,None]**k for k in range(2,acc+1)])
    ast=M.gls(A,S['y'].ravel(),S['e'].ravel())-.5*S['ldC']
    tt=(t-2012)/10; P=np.column_stack([tt**k for k in range(1,deg+1)])
    g=lambda p:-rvL(P@p[1:],p[0],tied); r=min((minimize(g,np.r_[2.3,np.zeros(deg)+s],method='Nelder-Mead',options=dict(maxiter=6000,xatol=1e-5,fatol=1e-7)) for s in(0,20)),key=lambda r:r.fun); return ast-r.fun
if __name__=='__main__':
    q=np.array(json.load(open('e/posterior.json'))['transit_peak']); t0=time.time(); [lnL(q,True) for _ in range(200)]; print('ms per call %.2f'%((time.time()-t0)*5)); print('free, entry peak: ours %.4f entry %.4f'%(lnL(q,False),M.lnL(q,S)))
    from multiprocessing import Pool
    n=math.log(58+49+2)
    with Pool(8) as p: R=p.starmap(best,[(tied,6,s) for tied in(False,True) for s in range(8)])
    for j,tied in enumerate((False,True)):
        L,q=max(R[8*j:8*j+8],key=lambda r:r[0]); print('tied' if tied else 'free','orbit lnL %.2f P %.1f yr M %.2f e %.2f jitter %.1f'%(L,10**q[0],10**q[1],q[2],math.exp(q[8])))
        for lab,deg,acc,k in(('line + acceleration',1,2,5),('bent line + acceleration',2,2,6),('cubic + acceleration',3,2,7),('bent line + jerk',2,3,8)): l=line(tied,deg,acc); print('   %-26s lnL %.2f BIC(this)-BIC(orbit) %+.2f'%(lab,l,2*(L-l)+(k-7)*n))
        z=q.copy(); z[1]=-20; f=lambda p:-lnL(np.r_[z[:7],p],tied); r=minimize(f,z[7:],method='Nelder-Mead'); print('   steady: %+.2f'%(2*(L+r.fun)-7*n))
        json.dump(q.tolist(),open('best_%d.json'%tied,'w'))
