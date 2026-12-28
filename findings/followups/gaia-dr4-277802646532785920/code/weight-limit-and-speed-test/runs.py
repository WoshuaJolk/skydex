"""Which assumptions move the limit? Speed forecast by weight. False alarm rate of the 'heavy' answer. Old position."""
from fit import *
SM=np.array([1.2,1.5,1.75,2.1,2.5,3.,3.6,4.5,6.,8.5,12,18,28])
def pf_(po,m1,C,ns=2,ms=SM):
    r=po.map(one,[(m1,m,s_,C) for m in ms for s_ in range(ns)],chunksize=1);return [min((x for x in r if x[1]==m),key=lambda x:x[2]) for m in ms]
def lim(r,d):
    m=np.log([x[1] for x in r]);c=np.array([x[2] for x in r]);c=c-c.min();g=np.linspace(m[0],m[-1],3000);f=np.interp(g,m,c);return np.exp(g[f<d][0])
def warm(a):   # refit from given starts
    m2,X,C,extra=a;b=(1e9,None)
    for x in X:
        def f(q):
            o=resid(q,2.,m2,C)
            if extra is None:return o
            if abs(q[4])>1 or np.hypot(q[1],q[2])>.96:return np.r_[o,1e2]
            _,_,z2=resid(q,2.,m2,C,True) if o[0]!=1e2 else (0,0,[0,0]);return np.r_[o,(star(q,2.,m2,np.array([2027.]))[2][0]+z2[0]-extra)/.05]
        try:r=least_squares(f,x,x_scale=[.1,.05,.05,.5,.1,.1,.03],diff_step=1e-5,max_nfev=50)
        except Exception:continue
        if 2*r.cost<b[0]:b=(2*r.cost,r.x)
    return m2,extra,b[0],b[1]
def sim(a):
    import fit
    q,m2,S,seed=a;g=np.random.default_rng(seed);o,z,z2=resid(q,2.,m2,CFG,True);E,N,_=star(q,2.,m2,ta);y0,r0=fit.ya.copy(),fit.yr.copy()
    er=np.where(sv=='GAIA',R.rv_err_kms,np.hypot(R.rv_err_kms,CFG['rj']))
    fit.ya=q[6]*(E*s+N*c)+(q[6]+ZP)*pf+np.c_[s,c,s*(ta-TR),c*(ta-TR)]@z+g.normal(size=len(ta))*ea;fit.yr=star(q,2.,m2,tr)[2]+z2[0]+z2[1]*(sv=='GAIA')+g.normal(size=len(tr))*er
    c0=[warm((m,[S[m],q] if m!=m2 else [q],CFG,None))[2] for m in(m2,3.6,6.,12.,28.)];fit.ya,fit.yr=y0,r0;return c0
if __name__=='__main__':
    t0=time.time();k=sys.argv[1]
    P2=sys.argv[2] if len(sys.argv)>2 else ''
    with mp.Pool(5) as po:
        if k=='var':
            for nm,m1,C in(('star 2.0 Msun',2.,{}),('star 1.2',1.2,{}),('star 1.6',1.6,{}),('star 2.4',2.4,{}),('extra error 0.02 mas',2.,dict(aj=.02)),('speed offsets free',2.,dict(gz=50.)),('no APOGEE at all',2.,dict(drop=('APOG',),gz=50.)),('no LAMOST',2.,dict(drop=('LAMO',))),('giant jitter 0.3',2.,dict(rj=.3)))[slice(0,5) if P2=='a' else slice(5,9)]:
                r=pf_(po,m1,{**CFG,**C});c0=np.array([x[2] for x in r]);d=dict(zip(SM.tolist(),(c0-c0.min()).round(1).tolist()));print(f'{nm:22s} best chi2 {c0.min():.1f}; at least {lim(r,3.84):.1f} (95%), {lim(r,8.8):.1f} (99.7%); extra chi2 {d}',round(time.time()-t0),flush=True)
        if k=='speed':
            r=pf_(po,2.,CFG,2);S={x[1]:x[3] for x in r};c0=min(x[2] for x in r);print('scan',round(time.time()-t0),flush=True);X=[S[m] for m in(1.75,3.,6.,12.)]
            V=np.arange(-31,-23.9,1.);ms=(1.75,3.,6.,12.);J=po.map(warm,[(m,[S[m],X[2]],CFG,v) for m in ms for v in V],chunksize=1)
            for m in ms:q=[x for x in J if x[0]==m];print('m2',m,'extra chi2 by speed in 2027.0:',{float(x[1]):round(x[2]-c0,1) for x in q},flush=True)
            json.dump([[x[0],float(x[1]),x[2]-c0] for x in J],open('speed.json','w'));json.dump({str(m):v.tolist() for m,v in S.items()},open('best.json','w'))
            u=pd.read_csv('uc4.csv').iloc[0]
            for m in(1.75,3.,6.,12.):
                q=S[m];o,z,z2=resid(q,2.,m,CFG,True);t=np.array([1999.28,1992.61,2017.5]);E,N,_=star(q,2.,m,t);cd=np.cos(np.radians(57.715));x=(q[6]*(E[0]-E[2])+z[2]*(1999.28-TR));y=(q[6]*(N[1]-N[2])+z[3]*(1992.61-TR))
                print('old position (UCAC4): m2',m,'east %.0f north %.0f mas (forecast) against %.0f +- 18, %.0f +- 26'%(x,y,(u.ra-72.50579267711679)*cd*3.6e6-3.7*(-.72),(u.dec-57.71496431408055)*3.6e6+.5*-7.39))
        if k=='sim':
            r=pf_(po,2.,CFG,3);S={x[1]:x[3] for x in r}
            for m in(float(sys.argv[3]),):
                o=np.array(po.map(sim,[(S[m],m,S,i) for i in range(int(sys.argv[2]))],chunksize=1));d=o[:,0]-o.min(1);rl=next(x[2] for x in r if x[1]==m)-min(x[2] for x in r if x[1] in(m,3.6,6.,12.,28.));print('true weight %.2f: extra chi2 of the truth, median %.1f, 84%% %.1f, 95%% %.1f, max %.1f of %d; real data %.1f; share as large %.2f'%(m,*np.percentile(d,[50,84,95]),d.max(),len(d),rl,(d>=rl).mean()),round(time.time()-t0),flush=True)
