"""Damped least squares with fixed, sensible derivative steps (scipy's own steps were far too small here)."""
from fit import *
def lm(fun,x,sc,free,n=60,step=3e-3,lam=1e-2):
    free=np.array(free);x=x.copy();r=fun(x);c=r@r;stall=0
    for it in range(n):
        J=np.empty((len(r),len(free)))
        for j,k in enumerate(free):
            a=x.copy();b=x.copy();a[k]+=step*sc[k];b[k]-=step*sc[k];J[:,j]=(fun(a)-fun(b))/2/step
        A=J.T@J;g=J.T@r;ok=False
        for _ in range(8):
            d=np.linalg.solve(A+lam*np.diag(np.diag(A)+1e-9),-g);y=x.copy();y[free]+=d*sc[free];q=fun(y);cc=q@q
            if cc<c:
                stall=stall+1 if c-cc<.02 else 0;x,r,c=y,q,cc;lam=max(lam/5,1e-9);ok=True;break
            lam*=4
        if not ok or stall>3:break
    return c,x,J
FREE=list(range(18))
def start():
    S=[];
    for f in('s_0.txt','g3.txt','g4.txt'):
        a=np.atleast_2d(np.loadtxt(f));S+=[r for r in a if r[0]<1e4]
    return sorted(S,key=lambda r:r[0])
def job(a):
    x,mode=a;x=x.copy()
    if mode:x[0],x[1]=.85,.47
    fr=FREE if not mode else [k for k in FREE if k>1]
    try:
        c,x,_=lm(lambda q:res(q,.08),x,SC,fr,40)
        if mode:c,x,_=lm(lambda q:res(q,.08),x,SC,FREE,25)
    except Exception as e:return 1e9,x
    return c,x
if __name__=='__main__':
    import multiprocessing as mp
    t0=time.time();S=start()[:15];print(len(S));R=[]
    with mp.Pool(10) as po:
        for r in po.imap_unordered(job,[(s[1:],m) for s in S for m in(0,1)]):
            R.append(r)
            if time.time()-t0>90:break
        po.terminate()
    R.sort(key=lambda r:r[0]);print(len(R),[round(r[0],1) for r in R],round(time.time()-t0));np.savetxt('lm.txt',np.array([np.r_[r[0],r[1]] for r in R]))
    for r in R[:3]:
        z=res(r[1]);print(round(r[0],1),round((z[:84]**2).sum(),1),round((z[84:104]**2).sum(),1),dict(zip(N,r[1].round(4).tolist())))
