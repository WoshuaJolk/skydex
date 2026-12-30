"""Gaia DR4 1106573382943852032: joint orbit from the raw Gaia passes and speeds; how big is the sky orbit against the speed orbit; which companions fit; planted orbits"""
from lit import *
from multiprocessing import Pool
import warnings,sys;warnings.filterwarnings('ignore')
ID['s']='1106573382943852032';AG['s']=.0;G['s']=12.97;jf.S['s']=(ID['s'],.87,.1,.2783);PR=(.88,.05)
SC=[.0005,.03,.003,.2,.1,.03,.05,.05]
def fitl(d,st,kind='dark',b=None,W=.6,nf=80,fix=None):
    B=None;l,h=LO.copy(),HI.copy();l[0]=np.log(.05)
    if fix:l[6]=fix-1e-4;h[6]=fix+1e-4
    for q in st:
        q=np.array(q,float)
        if fix:q[6]=fix
        r=least_squares(res,np.clip(q,l+1e-6,h-1e-6),bounds=(l,h),x_scale=SC,args=(d,kind,PR,W,b),max_nfev=nf)
        if B is None or 2*r.cost<B[0]:B=(2*r.cost,r.x)
    return B
def L(a):return fitl(*a[0],**a[1])
def starts(n):r=np.random.default_rng(2);P=101.644/365.25;return [[np.log(P),r.uniform(.6,.8),r.uniform(0,1)*P,r.uniform(0,6.28),r.uniform(0,6.28),r.uniform(-.3,.3),1.35,.87] for _ in range(n)]
def getd(z=.055):
    d=jf.load('s');d['k']='s';d['zp']=z;d['jv']=d['ja']=0.;return d
def noise(d,x):
    for key,i,n in(('ja',0,len(d['y'])-9),('jv',1,len(d['v'])-4)):
        for j in np.r_[0,np.geomspace(.003,8,300)]:
            d[key]=j
            if (res(x,d,'dark',PR,full=True)[i]**2).sum()<=n:break
def ratio(d,x):
    B=np.arange(.8,1.241,.04);Z=[];y=x
    for b in B:c,y=fitl(d,[y],'free',b=b);Z.append(c)
    Z=np.array(Z);j=int(np.clip(Z.argmin(),2,len(B)-3));s=slice(j-2,j+3);p=np.polyfit(B[s]-B[j],Z[s],2);return B[j]-p[1]/2/p[0],p[0]**-.5
KIN=(('one normal star','single',0),('two equal normal stars','pair',0),('three equal normal stars','three',0),('normal star + white dwarf 0.6','wdms',.6),('normal star + white dwarf 0.8','wdms',.8),('normal star + white dwarf 1.0','wdms',1.))
def kinds(d,x,p=None):
    J=[((d,[np.r_[x[:6],m,x[7]]],k,None,W),{}) for _,k,W in KIN for m in(1.1,1.3,1.5,1.8)];Z=p.map(L,J,chunksize=1) if p else [L(j) for j in J];return [min(Z[4*i:4*i+4],key=lambda v:v[0]) for i in range(len(KIN))]
def plant(a):
    kind,W,s,d,x=a;r=res(x,d,kind,PR,W,full=True);g=np.random.default_rng(s);sa,sv=np.hypot(d['s'],d['ja']),np.hypot(d['sv'],d['jv']);e=dict(d);e['y']=d['y']-r[0]*sa+g.normal(0,1,len(sa))*sa;e['v']=d['v']-r[1]*sv+g.normal(0,1,len(sv))*sv
    c,y=fitl(e,[x]);b=ratio(e,y);return y[6],b[0],fitl(e,[x,y],'pair')[0]-c,fitl(e,[np.r_[y[:6],1.4,.87]],'wdms',None,.8)[0]-c
if __name__=='__main__':
    d=getd()
    with Pool(9) as p:
        c,x=min(p.map(L,[((d,[s]),{}) for s in starts(108)],chunksize=2),key=lambda v:v[0]);print('passes %d speeds %d chi2 before extra noise: passes %.1f speeds %.1f'%(len(d['y']),len(d['v']),*[(q**2).sum() for q in res(x,d,'dark',PR,full=True)[:2]]))
        noise(d,x);c,x=fitl(d,[x]);noise(d,x);c,x=fitl(d,[x]);r=res(x,d,'dark',PR,full=True);d['plx']=r[2][4]
        print('extra noise %.3f mas %.2f km/s | P %.4f e %.3f tilt %.1f K %.2f mean speed %.2f parallax %.3f companion %.3f (star %.2f)'%(d['ja'],d['jv'],np.exp(x[0])*365.25,x[1],np.degrees(np.arccos(x[5])),r[4],r[3],r[2][4],x[6],x[7]))
        for z in(0.,.04,.055,.07):
            e=dict(d);e['zp']=z;c_,y=fitl(e,[x]);b=ratio(e,y);M=np.arange(1.1,1.72,.02);C=np.array([v[0] for v in p.map(L,[((e,[y]),dict(fix=m)) for m in M],chunksize=2)]);f=np.linspace(1.1,1.7,1201);w=np.exp(-.5*(np.interp(f,M,C)-C.min()));q=np.cumsum(w)/w.sum()
            print('parallax correction %.3f: companion %.3f, 68%% %.3f-%.3f, 95%% %.3f-%.3f, above 1.38: %.2f%% | sky/speed ratio %.3f +- %.3f'%(z,y[6],*[f[q.searchsorted(v)] for v in(.16,.84,.025,.975)],100*w[f>1.38].sum()/w.sum(),*b))
        K_=kinds(d,x,p)
        for (n,k,W),z in zip(KIN,K_):print('   %-30s chi2 %+.1f companion %.2f star %.2f ratio %.2f'%(n,z[0]-c,z[1][6],z[1][7],res(z[1],d,k,PR,W,full=True)[5]))
        for n,k,W,y in(('dark','dark',0,x),('two normal stars','pair',0,K_[1][1]),('normal star + white dwarf .8','wdms',.8,K_[4][1])):
            B=np.array(p.map(plant,[(k,W,s,d,y) for s in range(72)],chunksize=2));print('planted %-28s: dark fit gives %.3f +- %.3f, ratio %.3f +- %.3f; pair against dark %+.1f (%+.1f to %+.1f); star + white dwarf .8 against dark %+.1f (%+.1f to %+.1f)'%(n,B[:,0].mean(),B[:,0].std(),B[:,1].mean(),B[:,1].std(),*np.percentile(B[:,2],[50,16,84]),*np.percentile(B[:,3],[50,16,84])),flush=True)
    np.save('x.npy',x)
