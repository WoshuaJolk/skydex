"""Is the turn real? One gap per sector: shuffled dates, resampled sectors, sectors left out, first and second half of the eclipse pairs"""
from apsid import *
from math import erf
g=np.random.default_rng(3)
def gaps(d):
    o=[]
    for s,q in d.groupby('sector'):
        a,b=q[q.which==1],q[q.which==2]
        if len(a) and len(b):
            f=lambda z:(np.average(z.late_min,weights=z.err_min**-2),(z.err_min**-2).sum()**-.5);x,y=f(a),f(b);o.append((s,(q.t.mean()-2700)/365.25,y[0]-x[0],np.hypot(x[1],y[1])))
    return np.array(o)
def sl(t,y,e):w=e**-2;tm=(w*t).sum()/w.sum();k=(w*(t-tm)**2).sum();return (w*(t-tm)*y).sum()/k,k**-.5
for ap in(2.6,1.6):
    d=D[(D.err_min<3)&(D.aperture==ap)];_,t,y,e=gaps(d).T;b,s=sl(t,y,e);w=e**-2;r=y-b*t;r-=(w*r).sum()/w.sum();y0=y-(w*y).sum()/w.sum();n=len(t)
    N=np.array([(lambda p:sl(t,y[p],e[p])[0])(g.permutation(n)) for _ in range(20000)]);B=np.array([(lambda p:sl(t[p],y[p],e[p])[0])(g.integers(0,n,n)) for _ in range(5000)]);L=[sl(np.delete(t,i),np.delete(y,i),np.delete(e,i))[0] for i in range(n)]
    print('aperture %.1f: %d sector gaps, slope %+.3f+-%.3f min/yr, chi2 %.1f with slope, %.1f without; shuffled dates as steep: %d of 20000; resampled +-%.3f; one sector left out %.3f to %.3f'%(ap,n,b,s,((r/e)**2).sum(),((y0/e)**2).sum(),(abs(N)>=abs(b)).sum(),B.std(),min(L),max(L)))
    for lab,k in(('even pairs',d.n%2==0),('odd pairs',d.n%2!=0)):_,t2,y2,e2=gaps(d[k]).T;print('   %s: %d sectors %+.3f+-%.3f'%(lab,len(t2),*sl(t2,y2,e2)))
