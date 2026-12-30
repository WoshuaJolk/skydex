"""Best fit (dark companion) at each fixed period, from raw passes and speeds."""
from two import *
def at(a):
    k,P,d,x=a;b=None;pr=HO[k];l,h=LO.copy(),HI.copy();l[0]=-9;l[0]=np.log(P/365.25)-1e-5;h[0]=l[0]+2e-5;r=np.random.default_rng(int(P*10));S=[np.r_[np.log(P/365.25),x[1:]]]+[np.r_[np.log(P/365.25),r.uniform(.05,.7),r.uniform(-.5,.5)*P/365.25,r.uniform(0,6.28),r.uniform(0,6.28),r.uniform(-.8,.8),1.5,pr[0]] for _ in range(14)]
    for s in S:
        q=least_squares(res,np.clip(s,l+1e-7,h-1e-7),bounds=(l,h),x_scale=[.05,.05,.2,.2,.1,.05,.1,.1],args=(d,'dark',pr),max_nfev=40)
        if b is None or 2*q.cost<b[0]:b=(2*q.cost,q.x)
    return P,b[0],b[1][1],b[1][6]
if __name__=='__main__':
    PP={'ben':[60,100,150,182.6,200,240,270,290,296,299,301.4,304,307,313,340,365.25,450,600,900,1500],'tyc2':[300,600,900,1200,1500,1800,1900,2000,2100,2150,2200,2250,2300,2400,2500,2700,3000,3500]}
    with Pool(9) as p:
        for k in PP:
            d,x=get(k,ZM[k],HO[k]);print(k,'time covered by passes %.0f d, by speeds %.0f d'%(np.ptp(d['t'])*365.25,np.ptp(d['tv'])*365.25));R=p.map(at,[(k,P,d,x) for P in PP[k]],chunksize=1);m=min(r[1] for r in R)
            for r in R:print('   P %.1f chi2 %+.1f e %.2f companion %.2f'%(r[0],r[1]-m,*r[2:]))
            w=[r for r in R if r[1]-m<2000];open(f'pts_{k}.csv','w').write('P,dchi2\n'+'\n'.join('%.1f,%.1f'%(r[0],r[1]-m) for r in w)+'\n')
