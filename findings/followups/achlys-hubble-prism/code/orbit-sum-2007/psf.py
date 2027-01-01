"""Hubble PSF from a fitted pupil model; joint fit over frames; everything linear in a faint moon is done with the fit Jacobian."""
import numpy as np
from math import factorial as F
from scipy.ndimage import median_filter
AS=206264.806; D=2.4
def zern(nmax,x,y):
    r=np.hypot(x,y); t=np.arctan2(y,x); out=[]
    for n in range(2,nmax+1):
        for m in range(-n,n+1,2):
            R=sum((-1)**k*F(n-k)/(F(k)*F((n+abs(m))//2-k)*F((n-abs(m))//2-k))*r**(n-2*k) for k in range((n-abs(m))//2+1))
            out.append(R*(np.cos(m*t) if m>=0 else np.sin(-m*t))*np.sqrt((n+1)*(1 if m==0 else 2)))
    return np.array(out)                                            # unit rms on the full disc; index 1 is defocus
class Cam:
    """CD: 2x2 matrix pixel->(E,N) arcsec. Pupil axes follow the detector; the fitted Zernikes absorb their orientation."""
    def __init__(s,scale,lam,wl,n,sky=None,N=72,obsc=.36,spid=.045,pad=True,os=3,diff=.75,nmax=8,disc=.0115):
        s.scale,s.n,s.os,s.diff=scale,n,os,diff; g=(np.arange(N)+.5)/N*2-1
        sub=(np.arange(5)-2)/5*2/N; P=0
        for a in sub:
            for b in sub:
                x,y=np.meshgrid(g+a,g+b); r=np.hypot(x,y); q=(r<1)&(r>obsc)&(np.abs(x)>spid/2)&(np.abs(y)>spid/2)
                if pad:
                    for px,py in((.892,0),(-.4615,.7555),(-.4564,-.7606)): q&=np.hypot(x-px,y-py)>.065
                P=P+q/25.
        s.g=g; s.P=P; x,y=np.meshgrid(g,g); s.Z=zern(nmax,x,y); s.xy=(x,y)
        c=(np.arange(n*os)-(n*os-1)/2)/os*scale/AS; s.c=c; s.lam=np.array(lam)*1e-9; s.wl=np.array(wl)/np.sum(wl)
        s.M=[np.exp(-1j*np.pi*D/l*np.outer(c,g)) for l in s.lam]; s.norm=[(D/(N*l))**2*(scale/os/AS)**2/P.sum()*1.0 for l in s.lam]
        s.norm=[(D/l*scale/os/AS/N)**2/ (P**2).sum() for l in s.lam]
        f=np.fft.fftfreq(n*os,scale/os); fx,fy=np.meshgrid(f,f); s.f2=fx**2+fy**2; s.disc=np.exp(-2*np.pi**2*s.f2*(disc/2)**2)
    def image(s,opd,dx,dy,jit=.006):
        """unit-flux pixel image, source at (dx,dy) pixels from the stamp centre; opd in nm (pupil map)"""
        I=0
        for l,w,M,k in zip(s.lam,s.wl,s.M,s.norm):
            tx=np.exp(1j*np.pi*D/l*dx*s.scale/AS*s.g); ty=np.exp(1j*np.pi*D/l*dy*s.scale/AS*s.g)
            U=M@((s.P*np.exp(2j*np.pi*opd*1e-9/l))*ty[:,None]*tx[None,:])@M.T; I=I+w*k*(U.real**2+U.imag**2)
        I=np.fft.ifft2(np.fft.fft2(I)*s.disc*np.exp(-2*np.pi**2*s.f2*jit**2)).real
        I=I.reshape(s.n,s.os,s.n,s.os).sum((1,3))
        d=s.diff; J=np.pad(I,1,mode="edge"); return d*I+(1-d)*((J[:-2,1:-1]+J[2:,1:-1]+J[1:-1,:-2]+J[1:-1,2:])*.2+(J[:-2,:-2]+J[2:,2:]+J[:-2,2:]+J[2:,:-2])*.05)
def fit(cam,frames,var0,mask,its=12,sys=.02,prior=20.,jit=.006,verbose=False):
    """frames [f,n,n] electrons. Shared Zernikes + per frame (x,y,flux,bg,defocus change, jitter^2). Returns model, sigma, parameters, whitened Jacobian."""
    nf,n,_=frames.shape; nz=len(cam.Z); z=np.zeros(nz); q=np.zeros((nf,6))
    yy,xx=np.mgrid[:n,:n]-(n-1)/2
    rr=np.hypot(xx,yy); ring=np.clip(rr.round().astype(int),0,n)
    for f in range(nf):                                             # start values that one cosmic ray cannot spoil
        b=np.median(frames[f][mask[f]&(rr>n*.4)]); F0=sum(np.median(frames[f][(ring==k)&mask[f]]-b)*(ring==k).sum() for k in range(8) if ((ring==k)&mask[f]).any())
        im=median_filter(np.where(mask[f],frames[f],b)-b,3); w=np.clip(im,0,None)*(rr<3.5); q[f]=[(w*xx).sum()/w.sum(),(w*yy).sum()/w.sum(),F0,b,0,jit]
    def unit(f,z,q): return cam.image(np.tensordot(z,cam.Z,1)+q[4]*cam.Z[1],q[0],q[1],abs(q[5]))
    def chi(z,q):
        m=np.array([q[f,2]*(u:=unit(f,z,q[f]))+q[f,3] for f in range(nf)]); return m
    lamb=1e-2; m=chi(z,q); st=np.array([.02,.02,0,0,2.,.001])
    pz=np.full(nz,1/prior); pq=np.array([0,0,0,0,1/8.,1/.004])      # priors: 20 nm per Zernike, 8 nm focus change, 4 mas jitter change
    last=None
    for it in range(its):
        sig=np.sqrt(var0+np.clip(m-q[:,3][:,None,None],0,None)+(sys*np.clip(m-q[:,3][:,None,None],0,None))**2); W=mask/sig/np.sqrt(1+((frames-m)/(12*sig))**2)  # bright hits count little
        cost=lambda mm,z,q:(((frames-mm)*W)**2).sum()+((z*pz)**2).sum()+(((q-[0,0,0,0,0,jit])*pq)**2).sum()
        A=np.zeros((nz+6*nf,nz+6*nf)); B=np.zeros(nz+6*nf); Js=[]
        for f in range(nf):
            u=unit(f,z,q[f]); J=[q[f,2]*(unit(f,z+2.*np.eye(nz)[i],q[f])-u)/2. for i in range(nz)]
            for k in range(6):
                if k==2: J.append(u)
                elif k==3: J.append(np.ones_like(u))
                else: d=q[f].copy(); d[k]+=st[k]; J.append(q[f,2]*(unit(f,z,d)-u)/st[k])
            J=np.array(J).reshape(nz+6,-1)*W[f].ravel(); Js.append(J); r=((frames[f]-m[f])*W[f]).ravel(); ix=np.r_[:nz,nz+6*f:nz+6*f+6]
            A[np.ix_(ix,ix)]+=J@J.T; B[ix]+=J@r
        p=np.r_[pz,np.tile(pq,nf)]**2; A[np.diag_indices_from(A)]+=p; B-=np.r_[z*pz**2,((q-[0,0,0,0,0,jit])*pq**2).ravel()]
        c0=cost(m,z,q); ok=False
        for _ in range(7):
            dl=np.linalg.solve(A+np.diag(np.diag(A)*lamb),B); z1=z+dl[:nz]; q1=q+dl[nz:].reshape(nf,6); m1=chi(z1,q1); c1=cost(m1,z1,q1)
            if c1<c0: ok=True; break
            lamb*=8
        if not ok: break
        z,q,m=z1,q1,m1; lamb=max(lamb/8,1e-7)
        if verbose: print(it,round(c0),round(c1),flush=True)
        if c0-c1<1e-3*c0 and it>3: break
    return dict(model=m,z=z,q=q,W=W,J=Js,Ainv=np.linalg.inv(A),chi2=(((frames-m)*W)**2).sum()/mask.sum())
def absorb(ft,d):
    """what is left of a small extra signal d[f,n,n] after the fit has adjusted to it (linear)"""
    nf=len(d); nz=ft["J"][0].shape[0]-6; B=np.zeros(nz+6*nf); W=ft["W"]
    for f in range(nf): B[np.r_[:nz,nz+6*f:nz+6*f+6]]+=ft["J"][f]@(d[f]*W[f]).ravel()
    x=ft["Ainv"]@B; out=d.copy()
    for f in range(nf): out[f]-=np.where(W[f]>0,(x[np.r_[:nz,nz+6*f:nz+6*f+6]]@ft["J"][f]).reshape(d[f].shape)/np.where(W[f]>0,W[f],1),0)
    return out
if __name__=="__main__":
    c=Cam(.0455,[520,560,600,640,680],[1,1,1,1,1],29); a=c.image(0*c.P,0,0); b=c.image(0*c.P,.3,-.2)
    yy,xx=np.mgrid[:29,:29]-14.; r=np.hypot(xx,yy)*.0455
    print("sum",a.sum(),b.sum(),"peak",a.max(),"EE .1 .2 .3 .5",[round(a[r<x].sum(),3) for x in(.1,.2,.3,.5)],"surface/px at .22:",np.median(a[(r>.19)&(r<.25)]))
    g=(b*xx).sum()/b.sum(),(b*yy).sum()/b.sum(); print("centroid",g); assert abs(g[0]-.3)<.05 and .9<a.sum()<1.01
    import time; t=time.time(); [c.image(0*c.P,0,0) for _ in range(50)]; print("ms",(time.time()-t)*20)
