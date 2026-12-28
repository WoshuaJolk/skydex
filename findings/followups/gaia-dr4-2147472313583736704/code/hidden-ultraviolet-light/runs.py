"""Limits under other assumptions (var 0, var 1) and a simulation of a true pair of 1.8 Suns (sim)"""
from fit import *
import fit
def tab(po,m1,C,ns=1):
    ms=(1.,1.2,1.3,1.4,1.55,1.8,1.95,2.1,2.41,2.8,3.3)
    r=po.map(one,[(m1,m,s_,C) for m in ms for s_ in range(ns)],chunksize=1);return [min((x for x in r if x[1]==m),key=lambda x:x[2]) for m in ms]
def refit(m,X):
    b=1e9
    for x in X:b=min(b,2*least_squares(resid,x,args=(1.07,m,CFG),x_scale=[.1,.05,.05,.5,.1,.1,.03],diff_step=1e-5,max_nfev=60).cost)
    return b
def sim(a):
    q,m,S,seed,sc=a;g=np.random.default_rng(seed);o,z,z2=resid(q,1.07,m,CFG,True);E,N,_=star(q,1.07,m,fit.ta);y0,r0=ya.copy(),yr.copy()
    fit.ya=q[6]*(E*s+N*c)+(q[6]+ZP)*pf+np.c_[s,c,s*(ta-TR),c*(ta-TR)]@z+g.normal(size=len(ta))*ea*sc;fit.yr=star(q,1.07,m,tr)[2]+z2[0]+g.normal(size=len(tr))*R.rv_err_kms.values
    o=[refit(k,[S[k],q] if k!=m else [q]) for k in(m,1.4,1.55,2.1,2.41,2.8)];fit.ya,fit.yr=y0,r0;return o[0]-min(o)
if __name__=='__main__':
    t0=time.time()
    with mp.Pool(5) as po:
        if sys.argv[1]=='var':
            for nm,m1,C in(('giant 1.07',1.07,{}),('giant 1.04',1.04,{}),('giant 1.20',1.2,{}),('giant 1.34',1.34,{}),('extra error 0.02 mas per pass',1.07,dict(aj=.02)),('extra error 0.04 mas per pass',1.07,dict(aj=.04)),('parallax of DR3 with its offset',1.07,dict(plx=(.5587+.035,.0135))),('without speeds',1.07,dict(drop=('GAIA',))))[int(sys.argv[2])*4:int(sys.argv[2])*4+4]:
                r=tab(po,m1,{**CFG,**C},2);c0=min(x[2] for x in r);print('%-34s best chi2 %.1f, 95%% %.2f to %.2f, 99.7%% %.2f to %.2f, extra chi2'%(nm,c0,*lim(r,3.84),*lim(r,8.8)),{x[1]:round(float(x[2]-c0),1) for x in r},round(time.time()-t0),flush=True)
        else:
            r=tab(po,1.07,CFG,2);S={x[1]:x[3] for x in r};c0=min(x[2] for x in r);sc=1.1
            for m in(1.8,2.41):
                d=np.array(po.map(sim,[(S[m],m,S,i,sc) for i in range(150)],chunksize=4));rl=[x[2] for x in r if x[1]==m][0]-c0;print('true %.2f: extra chi2 of the truth: median %.1f, 84%% %.1f, 95%% %.1f; real data %.1f; share as large %.2f of %d'%(m,*np.percentile(d,[50,84,95]),rl,(d>=rl).mean(),len(d)),round(time.time()-t0),flush=True)
