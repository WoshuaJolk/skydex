"""Frozen encounter search. encounters(stars, clusters, direction) -> best cluster per star under the PREREG cuts."""
import numpy as np, trace as T
TMAX,TMIN,DHIT,DT=15.,.5,15.,.1
def cluster_arrays(cl,drv=None,scale=1.0):
    g=lambda k: np.array([c[k] for c in cl]); rv=g('rv')+(0 if drv is None else drv)
    x,v=T.to_gal(g('ra'),g('dec'),1/g('d'),g('pmra'),g('pmdec'),rv); return x,v,np.minimum(g('age'),TMAX),g('rt')
def rotate(x,v,phi):
    c,s=np.cos(phi),np.sin(phi); M=np.array([[c,-s,0],[s,c,0],[0,0,1]]); return x@M.T,v@M.T
def encounters(xs,vs,xc,vc,tlim,rt,sign,scale=1.0,chunk=4000):
    """returns dict of per-star arrays for the best (smallest d_min) eligible pair at any speed>=3 km/s, plus list of all eligible pairs"""
    Xc,Vc=T.orbit(xc,vc,sign*TMAX,DT,scale); P=[]
    for a in range(0,len(xs),chunk):
        Xs,Vs=T.orbit(xs[a:a+chunk],vs[a:a+chunk],sign*TMAX,DT,scale)
        for c in range(len(xc)):
            n=int(round(tlim[c]/DT))+1
            now=np.sqrt(((Xs[0]-Xc[0,c])**2).sum(-1))*1e3
            ok=np.where((now>=max(30.,3*rt[c]))&(now<15*80))[0]
            if not len(ok): continue
            # coarse 1-Myr pass: piecewise-linear minimum with a 10 pc margin; only survivors get the full-resolution pass
            D=(Xs[:n:10,ok]-Xc[:n:10,c][:,None])*1e3; U=(Vs[:n:10,ok]-Vc[:n:10,c][:,None])*1e3*np.sign(sign)
            sm=np.clip(-(D*U).sum(-1)/(U*U).sum(-1),-.1,1.); ok=ok[(((D+U*sm[...,None])**2).sum(-1).min(0)<(DHIT+10)**2)]
            if not len(ok): continue
            d,t,u=T.closest(Xs[:n,ok],Vs[:n,ok],Xc[:n,c],Vc[:n,c],sign*DT)
            k=(d<=DHIT)&(np.abs(t)>=TMIN)&(u>=3)
            P+=[(a+i,c,dd,tt,uu,nn) for i,dd,tt,uu,nn in zip(ok[k],d[k],t[k],u[k],now[ok][k])]
    return np.array(P,dtype=[('s',int),('c',int),('d',float),('t',float),('v',float),('now',float)])
def best(P,vlo,vhi=1e9):
    """one pair per star: smallest d_min among pairs in the speed bin"""
    q=P[(P['v']>=vlo)&(P['v']<vhi)]; q=q[np.argsort(q['d'],kind='stable')]; return q[np.unique(q['s'],return_index=True)[1]]
