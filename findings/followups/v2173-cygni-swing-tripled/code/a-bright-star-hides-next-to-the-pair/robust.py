"""How sure is the wide orbit? resampled data; loose guesses; data left out and predicted"""
import wide as W_
from wide import *
YY=np.array([1991.25,2005,2017.5,2027,2030,2035.])
def refit(a):
    s,mode=a;R=np.random.default_rng(1000+s);NS=R.normal(size=27) if mode!='loose0' else np.zeros(27)
    def f(p):
        o,tr,pr=res(p,1);o=o+NS[:10];r=tr+0
        if mode!='loose0':
            z=NS[10:];AA=np.c_[np.ones(17),Y-2017]/eOC[:,None];z=z-AA@np.linalg.lstsq(AA,z,rcond=None)[0];r=r+z
        if mode=='loose':pr=pr*[.5,.4]
        if mode=='nohip':o=np.r_[o[:4],o[8:]]
        if mode=='notimes':r=r*0
        return np.r_[o,r,pr]
    b=None
    for k in range(3):
        x=[np.exp(R.uniform(np.log(25),np.log(90))),R.uniform(0,.7),R.uniform(-.6,.6),R.uniform(0,6.28),R.uniform(0,6.28),R.uniform(-.5,.5),R.uniform(.2,.6),R.uniform(.45,.75),R.uniform(5,13),3,.5]
        try:q=least_squares(f,x,bounds=(lo,hi),x_scale=[20,.2,.3,1,1,.2,.1,.1,2,1,1],max_nfev=80)
        except ValueError:continue
        if b is None or q.cost<b.cost:b=q
    E,N,z=rel(b.x,YY);o,tr,_=res(b.x,1);return np.r_[2*b.cost,b.x,np.hypot(E,N),np.degrees(np.arctan2(E,N))%360,(o[4:8]**2).sum(),(tr**2).sum()]
if __name__=='__main__':
    import sys
    for mode,n in [(sys.argv[1],int(sys.argv[2]))]:
        with Pool(9) as P_:d=np.array(P_.map(refit,[(i,mode) for i in range(n)],chunksize=3))
        d=d[d[:,0]<np.median(d[:,0])*1.6];Q=lambda x:'%.2f (%.2f to %.2f)'%tuple(np.quantile(x,(.5,.025,.975)));x=d[:,1:12];a=(x[:,8]*x[:,0]**2)**(1/3)
        print('==',mode,len(d),'chi2 median %.0f'%np.median(d[:,0]));print('  P',Q(x[:,0]),'e',Q(x[:,1]),'incl',Q(np.degrees(np.arccos(x[:,2]))),'\n  mass share',Q(x[:,6]),'light share',Q(x[:,7]),'M total',Q(x[:,8]),'a au',Q(a),'m3',Q(x[:,6]*x[:,8]))
        for k,y in enumerate(YY):print('  %.0f sep %s PA %s'%(y,Q(d[:,12+k]),Q(d[:,18+k])))
        print('  Hipparcos motion misfit (4 numbers)',Q(d[:,24]),' dip-time misfit (17)',Q(d[:,25]),flush=True)
        if mode=='std':np.savetxt('orbit_draws.csv',d,delimiter=',',fmt='%.4g')
