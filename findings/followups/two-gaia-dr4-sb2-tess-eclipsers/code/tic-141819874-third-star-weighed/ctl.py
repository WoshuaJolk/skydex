"""Controls for the eclipse times"""
from delay import *
from multiprocessing import Pool
import sys
def froz(i1,m3=.753,GP_=GP,dO=0.,tt=None):
    T_=t if tt is None else tt;best=None
    for s in((0,0),(0,1),(0,-1),(1,0),(-1,0)):
        mk=lambda z:np.r_[P+z[0]*1e-5,z[1]*1e-3,z[2]*1e-3,z[3]/1440,i1,dO,m3,GP_]
        r=least_squares(lambda z:np.clip((T_-pred(mk(z))[0])*1440/e,-1e3,1e3),[0,s[0],s[1],0],diff_step=1e-2,x_scale=1.,max_nfev=25)
        if best is None or r.cost<best[0]:best=(r.cost,mk(r.x),r.fun)
    return 2*best[0],best[1],best[2]
def job(a):
    k,x=a;g=GP.copy();m=.753;i=np.radians(96.1)
    if k=='m3':m=x
    if k=='shift':g[3]+=x*g[0]
    if k=='flip':g[2]+=np.pi
    if k=='tilt':i=np.radians(x)
    if k=='period':g[0]*=x
    return a,froz(i,m,g)[0]
def fine(a):
    s,dO,er=a;b=None
    for st in((0,0),(0,1.3)):
        def mk(z):return np.r_[P+z[0]*1e-5,z[1]*1e-3,z[2]*1e-3,z[3]/1440,np.radians(83.9 if s>0 else 96.1)+z[4]*.01,np.radians(dO),.753+z[5]*.07,GP+z[6:]*GS]
        def f(z):
            pt,dd=pred(mk(z));return np.clip(np.r_[(t-pt)*1440/e,(DP.depth/np.maximum(dd,1e-5)*max(dd.mean(),1e-5)/DP.depth.mean()-1)/er,(dd.mean()/DP.depth.mean()-1)/.1,z[5:]],-1e3,1e3)
        z=np.zeros(11);z[1:3]=st;r=least_squares(f,z,diff_step=1e-2,x_scale=1.,max_nfev=30)
        if b is None or r.cost<b.cost:b=r;p=mk(r.x)
    return a,2*b.cost,p
if __name__=='__main__':
    if sys.argv[1]=='a':
        J=[('tilt',84.),('tilt',96.),('flip',0)]+[('m3',m) for m in(.01,.4,.5,.6,.7,.753,.8,.9,1.,1.1)]+[('shift',k/12) for k in range(1,12)]+[('period',q) for q in(.9,.95,1.05,1.1)]
        with Pool(5) as p:
            for a,c in p.imap(job,J):print(a,'%.1f'%c,flush=True)
    else:
        J=[(s,b+d,er) for er in(float(sys.argv[2]),) for s,b in((1,0),(-1,0),(1,180),(-1,180)) for d in(-3,-2,-1,-.5,0,.5,1,2,3)]
        with Pool(6) as p:R=p.map(fine,J,1)
        for a,c,x in R:print('depth err %.3f side %2d node %6.1f total %.1f mutual %.1f m3 %.3f tilt %.2f'%(a[2],a[0],a[1],c,mut(x[4],x[5],x[11]),x[6],np.degrees(x[4])))
        import pickle;pickle.dump(R,open('fine%s.pkl'%sys.argv[2]+'','wb'))
