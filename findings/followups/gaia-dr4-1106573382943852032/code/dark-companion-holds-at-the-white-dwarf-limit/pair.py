"""Planted companions that shine, visible star kept at 0.88 suns: does the fit prefer the light when it is really there?"""
from joint import *
def pl(a):
    kind,W,s,d,x=a;r=res(x,d,kind,PR,W,full=True);g=np.random.default_rng(s);sa,sv=d['s'],np.hypot(d['sv'],d['jv']);e=dict(d);e['y']=d['y']-r[0]*sa+g.normal(0,1,len(sa))*sa;e['v']=d['v']-r[1]*sv+g.normal(0,1,len(sv))*sv
    c=min(fitl(e,[x,np.r_[x[:6],x[6]*.75,x[7]]])[0],1e9);y=fitl(e,[x],kind,None,W)[0];return y-c,ratio(e,x)[0]
if __name__=='__main__':
    d=getd();d['jv']=2.38;d['plx']=2.913;x=np.load('x.npy')
    with Pool(9) as p:
        for n,k,W in(('two equal normal stars','pair',0),('three equal normal stars','three',0),('normal star + white dwarf .8','wdms',.8),('normal star + white dwarf 1.0','wdms',1.)):
            b=np.array(p.map(pl,[(k,W,s,d,x) for s in range(72)],chunksize=2));print('planted %-30s total %.2f, true ratio %.2f: ratio found %.2f +- %.2f; its own model against dark %+.1f (%+.1f to %+.1f), better than dark in %.0f%%'%(n,x[6],res(x,d,k,PR,W,full=True)[5],b[:,1].mean(),b[:,1].std(),*np.percentile(b[:,0],[50,16,84]),100*np.mean(b[:,0]<0)),flush=True)
