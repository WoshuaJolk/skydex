"""many.py: every image place of the explosion's source in a cluster model, not only the critical line. A place outside the critical line can still have a second image on the far side."""
import numpy as np,sys,json,rebuilt as r
S=.25; GX,GY=np.meshgrid(np.arange(-130,130+S,S),np.arange(-110,150+S,S))
AS=np.pi/180/3600
def psi_diff(M,a,b,n=2001):
    t=np.linspace(0,1,n); x=a[0]+t*(b[0]-a[0]); y=a[1]+t*(b[1]-a[1]); ax,ay=r.alpha(M,x,y); v=ax*(b[0]-a[0])+ay*(b[1]-a[1]); return float(((v[1:]+v[:-1])/2).mean())
def images(M,p,z,grid=None):
    f=r.ratio(z); A=grid if grid is not None else r.alpha(M,GX,GY); a=r.alpha(M,np.array([p[0]]),np.array([p[1]])); b=(p[0]-f*float(a[0][0]),p[1]-f*float(a[1][0])); U=GX-f*A[0]-b[0]; V=GY-f*A[1]-b[1]; out=[]
    c=lambda p,q:p[0]*q[1]-p[1]*q[0]; w=lambda s,t:(U[s,t],V[s,t]); lo,hi=slice(None,-1),slice(1,None)
    for T in ((w(lo,lo),w(lo,hi),w(hi,lo)),(w(hi,hi),w(hi,lo),w(lo,hi))):
        s=[c(T[0],T[1]),c(T[1],T[2]),c(T[2],T[0])]; ok=((s[0]>=0)&(s[1]>=0)&(s[2]>=0))|((s[0]<=0)&(s[1]<=0)&(s[2]<=0))
        for j,i in zip(*np.nonzero(ok)): out.append((GX[j,i]+S/2,GY[j,i]+S/2))
    R=[]
    for q in out:   # sharpen with Newton steps
        x,y=q
        for _ in range(30):
            a=r.alpha(M,np.array([x]),np.array([y])); J=r.jac(M,np.array([x]),np.array([y]),f,.01); d=J[0]*J[3]-J[1]*J[2]; u=x-f*a[0]-b[0]; v=y-f*a[1]-b[1]; dx=float(((J[3]*u-J[1]*v)/d)[0]); dy=float(((-J[2]*u+J[0]*v)/d)[0]); m=max(1,np.hypot(dx,dy)/.3); x-=dx/m; y-=dy/m
        J=r.jac(M,np.array([x]),np.array([y]),f,.01); mu=float(1/(J[0]*J[3]-J[1]*J[2])[0])
        if np.hypot(x-q[0],y-q[1])<2 and not any(np.hypot(x-k[0],y-k[1])<.1 for k in R): R.append([x,y,mu])
    Dd=float(r.C.angular_diameter_distance(r.ZL).to('m').value); fer=lambda x,y:.5*((x-b[0])**2+(y-b[1])**2)
    for k in R: k.append(((fer(k[0],k[1])-fer(*p))-f*psi_diff(M,p,(k[0],k[1])))*AS**2*(1+r.ZL)*Dd/f/2.99792458e8/3.15576e7)
    return b,sorted(R,key=lambda k:-abs(k[2]))
if __name__=='__main__':
    # check of the solver: a round isothermal lens of 30 arcsec, place at 45: images at 45 (magnification 3) and -15 (magnification -1)
    s=np.sqrt(30/r.G4/r.ratio(2.9)); T=[dict(x=0.,y=0.,s=s,rc=1e-3,rt=0,e=0,t=0)]; b,q=images(T,(0.,-45.),2.9); print('check: source at',np.round(b,2),'images',np.round(q,2).tolist())
    for sign in(1,-1):
        for turn in(0,90):
            M=r.default(turn,sign); A=r.alpha(M,GX,GY)
            for z in(2.4,2.9,3.1): b,q=images(M,r.SN,z,A); print('rebuilt, angle sign',sign,'turn',turn,'z',z,'|',' ; '.join('west %.1f north %.1f times %.2f delay %.1f years'%tuple(k) for k in q),flush=True)
