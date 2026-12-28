"""Refit the leading orbits with the published 1999-2017 eclipse times added. usage: tag pickles first step"""
import multiprocessing as mp,sys
from tri import *
import tri
O=pd.read_csv('tj/eclipse_times.csv');O=O[~O.source.str.contains('TESS')];ot=O.mjd.values-Z;om=(O.eclipse=='main').values;oe=np.hypot(O.error_days.values*1440,.7)
_s=tri.sim;C={}
def res2(p,soft=1.):
    k=p.tobytes()
    try:ec=_s(p,-5500.,4420.,.03)
    except Exception:return np.full(2*len(T)+NG+len(am)+3+len(O),30.)
    ec=ec[np.argsort(ec[:,0])];tri.sim=lambda q,**kw:ec
    r=res(p,soft,True);tri.sim=_s
    m=ec[ec[:,3]==1];s=ec[ec[:,3]==0]
    if len(m)<2000 or len(s)<2000:return np.full(len(r)+len(O),30.)
    b=lambda q,B:np.interp(q[:,1]/AOV,B[::-1],TT[::-1]);tm=m[:,0]-np.interp(b(m,BM),TT,OM);ts=s[:,0]-np.interp(b(s,BS),TT,OS)
    d=np.where(om,tm[near(ot,tm)]-ot,ts[near(ot,ts)]-ot)*1440/oe;return np.r_[r,d/soft]
def go(a):
    v,p,s,seed=a;g=np.random.default_rng(seed);t=time.time();best=(1e9,p);q=p.copy()
    while time.time()-t<70:
        try:
            r=least_squares(res2,np.clip(q,lo+1e-9,hi-1e-9),bounds=(lo,hi),x_scale='jac',loss='soft_l1',f_scale=5,max_nfev=12,diff_step=1e-7);v=np.sum(res2(r.x)**2)
            if v<best[0]:best=(v,r.x)
        except Exception:pass
        q=best[1]+SC*g.normal(size=13)*g.choice([0,.3,1])
    return best[0],best[1],s
if __name__=='__main__':
    t=time.time();R=sum([pickle.load(open(f,'rb')) for f in glob.glob(sys.argv[2])],[]);res2(R[0][1]);print('one call %.2fs'%(time.time()-t));R.sort(key=lambda a:a[0]);u=[]
    for a in R:
        if all(abs(np.log(a[1][7]/b[1][7]))>.004 or abs(a[1][11]-b[1][11])>.15 for b in u):u.append(a)
    J=[(a[0],a[1],a[2],i) for i,a in enumerate(u)][int(sys.argv[3]):]
    with mp.Pool(10) as P_:Q=P_.map(go,J[:10],chunksize=1)
    Q.sort(key=lambda a:a[0]);pickle.dump(Q,open(f'q_{sys.argv[1]}.pkl','wb'));n=len(T)
    for c,p,s in Q:
        r=res2(p);x=r[-len(O):];print('%.0f P2 %.1f mC %.2f e2 %.2f kap %.1f i2 %.1f dOm %.0f | time %.0f tilt %.0f asas %.0f old %.0f:'%(c,p[7],p[6],np.hypot(p[8],p[9]),p[5],*np.degrees(p[11:13]),(r[:n]**2).sum(),(r[n:2*n+NG]**2).sum(),(r[2*n+NG:-3-len(O)]**2).sum(),(x**2).sum()),' '.join('%.0f'%v for v in x*oe))
