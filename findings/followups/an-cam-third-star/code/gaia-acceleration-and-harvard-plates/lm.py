"""Damped least squares with fixed derivative steps."""
import numpy as np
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
