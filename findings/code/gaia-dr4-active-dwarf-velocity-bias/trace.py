"""6D tracer. Galactocentric, kpc / (km/s) / Myr. Disc + bulge + NFW potential (Bovy 2014-like shape, vc(R0)=232.8)."""
import numpy as np
K=1.0227121650537077e-3            # km/s -> kpc/Myr
R0,Z0,VSUN=8.178,0.0208,np.array([12.9,245.6,7.78])
A_G=np.array([[-0.0548755604162154,-0.8734370902348850,-0.4838350155487132],[0.4941094278755837,-0.4448296299600112,0.7469822444972189],[-0.8676661490190047,-0.1980763734312015,0.4559837761750669]])
VC=232.8
def _mn(R2,z,a,b):
    s=np.sqrt(z*z+b*b); d=(R2+(a+s)**2)**1.5
    return 1/d,(a+s)/(s*d)
def _nfw(r,a): return (np.log1p(r/a)-r/(a+r))/r**3
def _blg(r,rc=1.9,al=1.8):
    from scipy.special import gammainc
    return gammainc((3-al)/2,(r/rc)**2)/r**3
_r=np.linspace(.01,40,8000); _btab=_blg(_r)
_n=[.60/(R0**2*_mn(R0**2,0.,3.,.28)[0]),.35/(R0**2*_nfw(R0,16.)),.05/(R0**2*_blg(R0))]
def acc(x,scale=1.0):
    R2=x[...,0]**2+x[...,1]**2; z=x[...,2]; r=np.sqrt(R2+z*z)
    fr,fz=_mn(R2,z,3.,.28); s=_n[1]*_nfw(r,16.)+_n[2]*np.interp(r,_r,_btab)
    c=-(VC*scale)**2*K*K
    gr=c*(_n[0]*fr+s); gz=c*(_n[0]*fz+s)
    return np.stack([gr*x[...,0],gr*x[...,1],gz*z],-1)
def to_gal(ra,dec,plx,pmra,pmdec,rv):
    ra,dec=np.radians(ra),np.radians(dec); d=1/plx
    sa,ca,sd,cd=np.sin(ra),np.cos(ra),np.sin(dec),np.cos(dec); o=np.zeros_like(sa)
    p=np.stack([cd*ca,cd*sa,sd],-1); e=np.stack([-sa,ca,o],-1); n=np.stack([-sd*ca,-sd*sa,cd],-1)
    k=4.740470463533349
    v=rv[...,None]*p+(k*d*pmra)[...,None]*e+(k*d*pmdec)[...,None]*n
    x=(d[...,None]*p)@A_G.T+np.array([-R0,0,Z0]); return x,(v@A_G.T+VSUN)*K
def orbit(x,v,T,dt=.1,scale=1.0):
    """positions, velocities at 0,±dt..±T. sign(T)=direction. leapfrog."""
    h=np.sign(T)*dt; n=int(round(abs(T)/dt)); X=[x];V=[v]; a=acc(x,scale)
    for _ in range(n):
        v=v+a*h/2; x=x+v*h; a=acc(x,scale); v=v+a*h/2; X.append(x);V.append(v)
    return np.stack(X),np.stack(V)
def closest(Xs,Vs,Xc,Vc,h):
    """Xs (nt,ns,3) vs one cluster (nt,3): refined min distance (pc), time (Myr), rel. speed km/s, with sub-step linear refinement."""
    D=Xs-Xc[:,None]; U=Vs-Vc[:,None]; d2=(D**2).sum(-1); i=d2.argmin(0); j=np.arange(D.shape[1])
    d,u=D[i,j],U[i,j]; uu=(u*u).sum(-1); s=np.clip(-(d*u).sum(-1)/uu,-abs(h),abs(h))
    t=i*h+s; s=np.where(t*np.sign(h)<0,0,s)
    return np.sqrt(((d+u*s[:,None])**2).sum(-1))*1e3,i*h+s,np.sqrt(uu)/K
