"""Planted orbits (dark, star + .8 white dwarf, two normal stars) in fresh noise at the real times, and the companion mass range if it is dark."""
from test import *
N=60
def setupk(k):
    d,c,x=prep(k);o={}
    for kind in('dark','wdms','pair'):
        y=x if kind=='dark' else alts(d,x,kind,MH[k],.8)[1];o[kind]=(y,res(y,d,kind,MH[k],.8,full=True))
    return k,d,x,o
def one(a):
    k,d,x,o,kind,seed=a;y,r=o[kind];g=np.random.default_rng(seed);sa,sv=np.hypot(d['s'],d['ja']),np.hypot(d['sv'],d['jv']);e=dict(d);e['y']=d['y']-r[0]*sa+g.normal(0,1,len(sa))*sa;e['v']=d['v']-r[1]*sv+g.normal(0,1,len(sv))*sv;return cmp(e,y,MH[k],(.8,))
def mass(a):
    k,pr,lab=a;d,c,x=prep(k,pr);M=np.arange(1.,2.31,.05);C=[]
    for m in M:
        l,h=LO.copy(),HI.copy();l[6]=m-1e-4;h[6]=m+1e-4;z=np.clip(np.r_[x[:6],m,x[7]],l+1e-6,h-1e-6);C.append(2*least_squares(res,z,bounds=(l,h),x_scale=[.05,.05,.2,.2,.1,.05,.1,.1],args=(d,'dark',pr),max_nfev=60).cost)
    f=np.linspace(1,2.3,1301);p=np.exp(-.5*(np.interp(f,M,C)-min(C)));p/=p.sum();q=np.cumsum(p);return f"{k} host {pr[0]}+-{pr[1]} ({lab}): dark companion {f[q.searchsorted(.5)]:.2f} (68% {f[q.searchsorted(.16)]:.2f}-{f[q.searchsorted(.84)]:.2f}, 95% {f[q.searchsorted(.025)]:.2f}-{f[q.searchsorted(.975)]:.2f}), chance below 1.38: {p[f<1.38].sum():.2f}, below 1.44: {p[f<1.44].sum():.2f}"
if __name__=='__main__':
    with Pool(9) as p:
        for o in p.map(mass,[(k,q[k],l) for k in ID for l,q in(('Gaia colours',MH),('entry',ME))]):print(o,flush=True)
        S=p.map(setupk,list(ID))
        for k,d,x,o in S:
            for kind in o:
                D=np.array(p.map(one,[(k,d,x,o,kind,s) for s in range(N)],chunksize=2));print('planted',k,kind,'true ratio %.3f found %.3f scatter %.3f | dark costs >=6.4 in %d/%d | star+white dwarf beats dark by >=6 in %d | median cost of two normal stars %+.1f, of star+white dwarf %+.1f'%(o[kind][1][5],D[:,0].mean(),D[:,0].std(),(D[:,2]>=6.4).sum(),N,(D[:,3]<=-6).sum(),np.median(D[:,4]),np.median(D[:,3])),flush=True)
