import numpy as np
from scipy.interpolate import BSpline
P=58.9; KN=np.arange(-6,68,0.9); K3=3
_t=np.r_[[KN[0]]*3,KN,[KN[-1]]*3]; NB=len(_t)-4
def B(x): return BSpline.design_matrix(np.clip(x,KN[0]+1e-6,KN[-1]-1e-6),_t,K3).toarray()
def spl(c,x): return BSpline(_t,c,K3,extrapolate=False)(np.clip(x,KN[0]+1e-6,KN[-1]-1e-6))
def clean(o,sel=None):
    """drop visits without data, and samples hit by cosmic rays are handled later by clipping"""
    k=np.isfinite(o['X']).all(1)&np.isfinite(o['th'])
    n=np.nanmedian(np.where((o['X']>14)&(o['X']<44),o['F'],np.nan),1); k&=n>0.5*np.nanmedian(n)
    return {a:v[k] for a,v in o.items()}
def template(o,it=6,mask=None,deg=2,sys=0.004,lo=3,hi=56):
    """T spline, per-visit scale, low-order tilt, shift d (from samples outside mask), clip weights"""
    X,F,E=o['X'],o['F'],o['E']; n=len(X); a=np.nanmedian(np.where((X>14)&(X<44),F,np.nan),1); d=np.zeros(n); G=np.ones_like(X)
    Y=F/a[:,None]; S=np.hypot(E/a[:,None],sys*np.abs(Y)+1e-4); W=np.isfinite(Y)&np.isfinite(S)&(X>lo)&(X<hi)
    med=None; R=1e-3*np.eye(NB)
    for k in range(it):
        x=(X-d[:,None]); b=B(x[W]); g=G[W]; w=1/S[W]
        A=(b*g[:,None])*w[:,None]; c=np.linalg.solve(A.T@A+R,A.T@(Y[W]*w))
        dc=BSpline(_t,c,3).derivative()
        r=(Y-G*spl(c,X-d[:,None]))/S; ok=np.isfinite(Y)&(X>lo)&(X<hi); rms=1.4826*np.nanmedian(np.abs(r[ok]))
        bad=np.abs(r)>6*max(rms,1); bad[:,1:]|=bad[:,:-1]&(np.abs(r[:,1:])>3*rms); bad[:,:-1]|=bad[:,1:]&(np.abs(r[:,:-1])>3*rms); W=ok&~bad
        for v in range(n):
            xs=X[v]-d[v]; m=W[v].copy()
            if mask is not None: m&=~((xs>mask[0])&(xs<mask[1]))
            u=(xs-30)/20; T=spl(c,xs); D=dc(np.clip(xs,KN[0],KN[-1])); q=np.stack([T*u**j for j in range(deg+1)]+[-D],1)[m]/S[v][m][:,None]
            if m.sum()<20: continue
            sol=np.linalg.lstsq(q,Y[v][m]/S[v][m],rcond=None)[0]; G[v]=np.polyval(sol[:deg+1][::-1],(X[v]-d[v]-30)/20); d[v]+=np.clip(sol[-1]/sol[0],-.7,.7)
        d-=np.median(d)
    return dict(c=c,d=d,G=G,a=a,Y=Y,S=S,W=W,rms=rms)
def Lg(x,x0=15.85,s=1.15): return np.exp(-.5*((x-x0)/s)**2)
def dipole(o,R,x0=15.85,s=1.15,half=4.,loc=1):
    """per visit: residual around x0 = dE*L + D*(-L') + local poly*T ; returns D (sample x fraction of local flux), dE and errors"""
    X=o['X']; n=len(X); out=np.full((n,4),np.nan); xs=X-R['d'][:,None]; T=spl(R['c'],xs); r=R['Y']/R['G']-T; S=R['S']/np.abs(R['G']); T0=spl(R['c'],np.array([x0]))[0]
    for v in range(n):
        m=R['W'][v]&(np.abs(xs[v]-x0)<half)
        if m.sum()<2*half-1.5: continue
        x=xs[v][m]; L=Lg(x,x0,s); A=np.stack([L,(x-x0)/s**2*L]+[(x-x0)**j for j in range(loc)],1)*T0/S[v][m][:,None]
        cov=np.linalg.inv(A.T@A); p=cov@(A.T@(r[v][m]/S[v][m])); out[v]=p[1],np.sqrt(cov[1,1]),p[0],np.sqrt(cov[0,0])
    return out   # D>0 : line light at larger sample number than average
def robfit(A,y,e,it=8):
    s2=0; w=np.ones(len(y),bool)
    for k in range(it):
        W=1/(e**2+s2); C=np.linalg.inv((A[w]*W[w][:,None]).T@A[w]); p=C@((A[w]*W[w][:,None]).T@y[w]); r=y-A@p
        s2=max(0,s2+(np.sum(r[w]**2*W[w])/max(1,w.sum()-A.shape[1])-1)*np.median(e[w]**2+s2)*.7); w=np.abs(r)<4*np.sqrt(e**2+s2)
    return p,C,w,np.sqrt(s2)
def disent(o,R,off,iters=4,ridge=1e-3,free_d=True):
    """two free spectra: A at shift d, B at shift d+off (samples, per visit). returns chi2, cA, cB. off=None: one spectrum"""
    X=o["X"]; Y,S,W,G,d=R["Y"],R["S"],R["W"].copy(),R["G"].copy(),R["d"].copy(); n=len(X); ns=2 if off is not None else 1
    for k in range(iters):
        xa=X-d[:,None]; M=[B(xa[W])]+([B((xa-off[:,None])[W])] if ns==2 else []); g=(G[W]/S[W])[:,None]; A=np.hstack(M)*g; c=np.linalg.solve(A.T@A+ridge*np.eye(A.shape[1]),A.T@(Y[W]/S[W])); cs=np.split(c,ns)
        m=spl(cs[0],xa)+(spl(cs[1],xa-off[:,None]) if ns==2 else 0); r=(Y-G*m)/S
        dm=np.gradient(m,axis=1)
        for v in range(n):
            w=W[v]; u=(X[v]-30)/20; q=np.stack([m[v],m[v]*u,m[v]*u*u]+([-dm[v]] if free_d else []),1)[w]/S[v][w][:,None]
            if w.sum()<20: continue
            p=np.linalg.lstsq(q,Y[v][w]/S[v][w],rcond=None)[0]; G[v]=p[0]+p[1]*u+p[2]*u*u
            if free_d: d[v]+=np.clip(p[3]/p[0],-.5,.5)
        d-=np.median(d)-np.median(R["d"])
    m=spl(cs[0],X-d[:,None])+(spl(cs[1],X-d[:,None]-off[:,None]) if ns==2 else 0); r=(Y-G*m)/S
    return (r[W]**2).sum(),cs,W.sum(),d
