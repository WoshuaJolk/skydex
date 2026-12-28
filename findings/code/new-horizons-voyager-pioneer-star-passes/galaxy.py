# Closest approach of a star and a spacecraft, both moving through a model of the Milky Way (bulge, disc, halo).
# MOD holds two versions of the model, A and B, to see how much the answer depends on it.
import numpy as np
K=1.0227121650537077; R0,Z0=8.122,0.0208; SUN=np.array([12.9,245.6,7.78]); VC=233.4
T=np.array([[-0.0548755604162154,-0.8734370902348850,-0.4838350155487132],[0.4941094278755837,-0.4448296299600112,0.7469822444972189],[-0.8676661490190047,-0.1980763734312015,0.4559837761750669]])
MOD={'A':(.05,.60,.35,3*R0/8,.28*R0/8,16*R0/8),'B':(.10,.45,.45,3.5,.30,20.)}
def acc(x,m):
    fb,fd,fh,a,b,rs=MOD[m]; R2=x[...,0]**2+x[...,1]**2; z=x[...,2]
    def bu(R2,z): q=(R2+z*z+.36)**-1.5; return q,q
    def di(R2,z): s=np.sqrt(z*z+b*b); q=(R2+(a+s)**2)**-1.5; return q,q*(a+s)/s
    def ha(R2,z): r=np.sqrt(R2+z*z); q=(np.log(1+r/rs)-r/(r+rs))/r**3; return q,q
    o=np.zeros_like(x)
    for f,F in((fb,bu),(fd,di),(fh,ha)): n=f*(VC*K)**2/R0/(F(R0*R0,0.)[0]*R0); u,w=F(R2,z); o-=np.stack([n*u*x[...,0],n*u*x[...,1],n*w*z],-1)
    return o
def start(ra,dec,plx,pmra,pmdec,rv):
    ra,dec,plx,pmra,pmdec,rv=np.broadcast_arrays(*[np.asarray(v,float) for v in(np.radians(ra),np.radians(dec),plx,pmra,pmdec,rv)]); ca,sa,cd,sd=np.cos(ra),np.sin(ra),np.cos(dec),np.sin(dec)
    r=np.stack([cd*ca,cd*sa,sd],-1); e=np.stack([-sa,ca,0*ca],-1); n=np.stack([-sd*ca,-sd*sa,cd],-1)
    return np.atleast_2d(r/plx[...,None]),np.atleast_2d(r*rv[...,None]+e*(4.74047*pmra/plx)[...,None]+n*(4.74047*pmdec/plx)[...,None]) # kpc, km/s, ICRS
def meet(ra,dec,plx,pmra,pmdec,rv,w=(0,0,0),r0=(0,0,0),m='A',steps=150,grav=True):
    # w: probe velocity km/s (ICRS), r0: probe position in kpc (ICRS). returns pc, kyr, km/s
    x,v=start(ra,dec,plx,pmra,pmdec,rv); w=np.broadcast_to(np.asarray(w,float),v.shape); r0=np.asarray(r0,float); d=x-r0; u=(v-w)*K; t0=-(d*u).sum(-1)/(u**2).sum(-1)
    if not grav: return np.sqrt(((d+u*t0[:,None])**2).sum(-1))*1000,t0*1e6,np.sqrt((u**2).sum(-1))/K
    x=x@T.T; v=v@T.T*K; w=w@T.T*K; r0=r0@T.T; dt=(1.35*t0/steps)[:,None]; S=np.array([-R0,0,Z0]); xs=S+np.broadcast_to(r0,x.shape); vs=SUN*K+w; x=S+x; v=SUN*K+v
    B=np.full(len(x),1e9); W=np.zeros(len(x)); V=np.zeros(len(x)); a,b=acc(x,m),acc(xs,m)
    for i in range(steps):
        dr,dv,h=x-xs,v-vs,dt[:,0]; t=np.clip(-(dr*dv).sum(-1)/(dv**2).sum(-1),np.minimum(0,h),np.maximum(0,h)); D=np.sqrt(((dr+dv*t[:,None])**2).sum(-1)); g=D<B
        B=np.where(g,D,B); W=np.where(g,i*h+t,W); V=np.where(g,np.sqrt((dv**2).sum(-1))/K,V)
        v=v+a*dt/2; vs=vs+b*dt/2; x=x+v*dt; xs=xs+vs*dt; a,b=acc(x,m),acc(xs,m); v=v+a*dt/2; vs=vs+b*dt/2
    return B*1000,W*1e6,V
