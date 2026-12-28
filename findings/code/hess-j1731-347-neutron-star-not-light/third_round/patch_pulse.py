# pred.py: pulse of one patch or two opposite patches on a slow star. exact Schwarzschild bending; carbon beaming of Suleimanov et al. 2017 Fig 3
import numpy as np
from scipy.special import eval_legendre
_Z=np.load('work/pulse/fig/fig3.npz'); EF=_Z['E']; LI=_Z['logI'].copy(); MU4=_Z['mu']   # 2 T x 4 mu x E, keV at the surface
RAT=LI-LI[:,:1]                                  # log10 I(mu)/I(.9306)
for b in range(2):
    for k in range(4):
        v=RAT[b,k]; ok=np.isfinite(v)&(EF<(6. if b==0 else 7.5)); RAT[b,k]=np.interp(np.log(EF),np.log(EF[ok]),v[ok])
VAN=np.linalg.inv(np.vander(MU4,4,increasing=True))
def beam(mu,E,T,mode='C'):
    """I(mu) up to a factor, for surface energies E (array) and temperature T in MK: len(E) x len(mu)"""
    if mode=='iso': return np.ones((len(E),len(mu)))
    w=np.clip(np.log(T/2)/np.log(2),np.log(.7)/np.log(2),1.); r=np.array([np.interp(np.log(E),np.log(EF),RAT[0,k]*(1-w)+RAT[1,k]*w) for k in range(4)])
    I=10**r; c=VAN@I; f=np.clip((c.T@np.vander(mu,4,increasing=True).T),1e-3,None)
    return f**2 if mode=='C2' else f
def bend(M,R,n=400):
    """alpha grid and psi(alpha), exact"""
    u=2*1.476625*M/R; a=np.linspace(0,np.pi/2,n); s=np.sin(a)/np.sqrt(1-u); t,wt=np.polynomial.legendre.leggauss(200); t=.5*(t+1); wt=.5*wt; x=1-t**2
    q=np.maximum(1-(1-u*x)[None]*x[None]**2*s[:,None]**2,1e-15)
    # sin(alpha)=1 is the turning point: sqrt goes to 0 as t, cancelled by dx=2t dt
    return a,s*(2*t*wt/np.sqrt(q)).sum(1),u
LM=90; PG=np.linspace(0,np.pi,181); RHO=np.radians(np.r_[1.,2,3,4,5,6,7,8,9,10,np.arange(12,91,3)])
PLG=np.array([eval_legendre(l,np.cos(PG)) for l in range(LM+1)])
def Cl(rho): 
    c=np.cos(rho); o=np.zeros((LM+1,len(rho))); o[0]=2*np.pi*(1-c)
    for l in range(1,LM+1): o[l]=2*np.pi*(eval_legendre(l-1,c)-eval_legendre(l+1,c))/(2*l+1)
    return o
CL=Cl(RHO)
def kernel(M,R,E,wt,T,mode):
    """band-summed kernel in Legendre terms; wt = counts of the full star per energy (band x E); normalised so the whole sphere gives sum(wt)"""
    a,ps,u=bend(M,R); z=1/np.sqrt(1-u)-1; pm=ps[-1]; am=.5*(a[1:]+a[:-1]); pc=.5*(ps[1:]+ps[:-1]); dp=np.diff(ps); mu=np.cos(am)
    I=beam(mu,E*(1+z),T,mode); f=I*(mu*np.sin(am)*np.diff(a))[None]   # light from the ring dpsi (all azimuths)
    f/=f.sum(1)[:,None]; fb=wt@f                                      # band x ring, counts
    P=np.array([eval_legendre(l,np.cos(pc)) for l in range(LM+1)]); return fb@P.T, np.degrees(pm), z
def cap(Kl): # Kl band x l -> g[band, psi0, rho] counts from a cap
    l=np.arange(LM+1); return np.einsum('bl,l,lp,lr->bpr',Kl,(2*l+1)/(4*np.pi),PLG,CL)
def grid(npatch,n=60,nph=48):
    ci=(np.arange(n)+.5)/n; ct=(np.arange(n)+.5)/n if npatch==2 else (np.arange(2*n)+.5)/n-1; i,t=np.arccos(ci),np.arccos(ct); ph=(np.arange(nph)+.5)/nph*np.pi
    c=np.cos(i)[:,None,None]*np.cos(t)[None,:,None]+np.sin(i)[:,None,None]*np.sin(t)[None,:,None]*np.cos(ph); return np.arccos(np.clip(c,-1,1)).reshape(-1,nph),ph,(i,t)
_G={}
def amps(M,R,E,wh,wc,T1,T2,fr,npatch,mode='C',modec=None,halo=0.,bfit=3):
    """wh, wc: counts of a full star at T1, T2 (band x E, last row = band used to set the patch size). fr = area share of the fit.
    returns A1,A2 (band x orientation), radius in degrees, ok flag, hot share per band"""
    if npatch not in _G: _G[npatch]=grid(npatch)
    ps0,ph,_=_G[npatch]; kh,pm,z=kernel(M,R,E,wh,T1,mode); kc,_,_=kernel(M,R,E,wc,T2,modec or mode); gh,gc=cap(kh),cap(kc)
    if npatch==2: gh=gh+gh[:,::-1]; gc=gc+gc[:,::-1]
    x=ps0/np.pi*180; j=np.clip(x.astype(int),0,179); w=x-j; nr=len(RHO) ; nb=len(wh)
    # phase mean of the fitting band for all radii
    m=(gh[bfit][j]*(1-w)[...,None]+gh[bfit][j+1]*w[...,None]).mean(1); tgt=fr*wh[bfit].sum(); ok=m[:,-1]>=tgt; k=np.clip((m<tgt).sum(1),1,nr-1); q=np.arange(len(m)); v=np.where(m[q,k]>m[q,k-1],(tgt-m[q,k-1])/np.maximum(m[q,k]-m[q,k-1],1e-30),1.); v=np.clip(v,0 if tgt>m[q,0].max() else -5,1.)
    small=tgt<m[:,0]; A1=np.zeros((nb,len(m))); A2=A1.copy(); hs=np.zeros((nb,len(m)))
    rho=RHO[k-1]*(1-np.clip(v,0,1))+RHO[k]*np.clip(v,0,1); sc=np.where(small,tgt/np.maximum(m[:,0],1e-30),1.); rho=np.where(small,RHO[0]*np.sqrt(sc),rho); v=np.where(small,0,v)
    for b in range(nb):
        f=[]
        for g in (gh[b],gc[b]):
            y=[g[j,(k-1+d)[:,None]]*(1-w)+g[j+1,(k-1+d)[:,None]]*w for d in (0,1)]; f.append((y[0]*(1-v)[:,None]+y[1]*v[:,None])*sc[:,None])
        L=f[0]+wc[b].sum()-f[1]; F0=L.mean(1); hs[b]=f[0].mean(1)/F0
        A1[b]=np.abs(2*(L*np.cos(ph)).mean(1)/F0)*(1-halo if np.isscalar(halo) else 1-halo[b]); A2[b]=np.abs(2*(L*np.cos(2*ph)).mean(1)/F0)*(1-halo if np.isscalar(halo) else 1-halo[b])
    return dict(A1=A1,A2=A2,rho=np.degrees(rho),ok=ok,hot=hs,pm=pm,z=z)
def share(r,lim,bands=(0,1,2),two=True):
    """share of orientations with all listed bands below the limits; orientations that cannot make the spectrum count as not hidden"""
    h=np.ones(len(r['ok']),bool)
    for b,l in zip(bands,lim): h&=(r['A1'][b]<l)&(r['A2'][b]<l if two else True)
    return float((h&r['ok']).mean()),float((h&r['ok']).sum()/max(r['ok'].sum(),1)),float(r['ok'].mean())
