"""Same fit on real stars with known answers: 23 hot-Jupiter hosts (K about 0.02-0.14 km/s) and 4 stars with very small stellar companions (Zhou et al. 2014)"""
from joint import *
from multiprocessing import Pool
def one(a):
    n,s,P,T0,Kt,bl=a;b=None
    for t in TP:
        for w in bl:
            z=S(s,t,w);r=fit(z,P,T0)
            if b is None or r['gain']>b[0]['gain']:b=(r,t,w,z)
    r,t,w,z=b;return n,Kt,r,t,w,len(z.T)
def jobs():
    d=pd.read_csv('nea.csv');J=[]
    for _,q in d.iterrows():J.append((q.pl_name,q.gaia_dr3_id.split()[-1],q.pl_orbper,q.pl_tranmid-2457000,0 if np.isnan(q.pl_rvamp) else q.pl_rvamp/1000,(0,8)))
    for n,s,P,T0,K in(('HATS550-016','4893936842328126848',2.051811,2455104.286,17.7),('HATS551-019','2915251318936591488',4.68681,2455474.179,18.4),('HATS551-021','2908949468042142208',3.63637,2455087.426,16.3),('HATS553-001','2937994579521767552',3.80405,2455093.563,20.9)):J.append((n,s,P,T0-2457000,K,(0,10,20,30)))
    for n,(s,P,T0) in TG.items():J.append(('TIC '+n,s,P,T0,np.nan,(0,8)))
    return J
if __name__=='__main__':
    with Pool(8) as p:R=p.map(one,jobs(),1)
    X=[]
    for n,K,r,t,w,N in R:
        x=(r['mu']-K)/r['sd'];X.append((n,K,r['mu'],r['sd'],x,r['gain']));print('%-18s true K %6.2f  found %6.1f +- %4.1f  (off by %5.1f sigma)  best %5.1f gamma %4.0f strength %.2f gain %4.0f visits %d  %s blur %d'%(n,K,r['mu'],r['sd'],x,r['K'],r['gam'],r['S'],r['gain'],N,t,w))
    x=np.array([q[4] for q in X if q[1]<1]);print('planet hosts: %d, rms of (found-true)/error %.2f, largest %.1f, median error %.1f'%(len(x),(x**2).mean()**.5,abs(x).max(),np.median([q[3] for q in X if q[1]<1])))
