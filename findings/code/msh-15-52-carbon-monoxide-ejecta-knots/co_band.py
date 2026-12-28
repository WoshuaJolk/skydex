"""Test T3: carbon monoxide (v=1-0 to 6-5, one temperature, optical depth) plus two sharp lines against rival spectra, fitted to
single SPHEREx exposures from 4.2 to 5.0 microns. BIC difference > 0 means the rival is worse. Needs numpy and scipy.
    python3 co_band.py            about 15 seconds; reads knot_exposures.csv
"""
import os,sys; import numpy as np; from scipy.optimize import nnls; from itertools import product
c=299792.458; kB=0.6950348; h_=6.62607e-27; cc=2.99792458e10
we,wx,wy,Be,al,De=2169.81358,13.28831,0.010511,1.93128087,0.01750441,6.12147e-6
Ev=lambda v:we*(v+.5)-wx*(v+.5)**2+wy*(v+.5)**3
E=lambda v,J:Ev(v)+(Be-al*(v+.5))*J*(J+1)-De*(J*(J+1))**2
A10=34.0
J=np.arange(0,100); nu=[];Au=[];gu=[];gl=[];Eu=[];El=[]
for v in range(0,6):
    for s in (1,-1): # R: Jl->Jl+1 ; P: Jl->Jl-1
        Jl=J if s==1 else J[1:]; Ju=Jl+s; S=np.maximum(Jl,Ju); n=E(v+1,Ju)-E(v,Jl); nu+=list(n); Au+=list(A10*(v+1)*S/(2*Ju+1.)*(n/2143.)**3); gu+=list(2*Ju+1); gl+=list(2*Jl+1); Eu+=list(E(v+1,Ju)); El+=list(E(v,Jl))
nu,Au,gu,gl,Eu,El=map(np.array,(nu,Au,gu,gl,Eu,El)); E0=E(0,0)
G=np.exp(np.linspace(np.log(4.05),np.log(5.45),3400)); GN=1e4/G; dlnl=np.log(G[1]/G[0])
def tau1(T,b=130.): # optical depth on grid for N=1e17 cm-2, b km/s Gaussian sigma
    vs=np.arange(12); Z=sum(np.exp(-(E(v,J)-E0)/(kB*T))@(2*J+1) for v in vs)
    k=1/(8*np.pi*cc*nu**2)*Au*gu/Z*np.exp(-(El-E0)/(kB*T))*(1-np.exp(-1.43878*nu/T))  # cm^2 * cm^-1 /molecule
    sg=nu*b/c; t=np.zeros_like(GN); m=k*1e17>1e-6
    for K,N,S in zip(k[m],nu[m],sg[m]):
        d=(GN-N)/S; q=abs(d)<6; t[q]+=K*1e17/(S*2.5066)*np.exp(-d[q]**2/2)
    return t
def Bnu(T): return 2*h_*(cc*GN)**3/cc**2/(np.exp(1.43878*GN/T)-1)*1e23  # Jy/sr
Ts=np.array([400,600,800,1000,1200,1400,1700,2000,2500,3000,4000.]); Ns=np.arange(15.,20.1,.5)
TAU={T:tau1(T) for T in Ts}
SP={(T,N):Bnu(T)*(1-np.exp(-TAU[T]*10**(N-17))) for T in Ts for N in Ns}
def smooth(lam,R,spec): # average of spec under a Gaussian of FWHM lam/R at each exposure; speed applied by caller
    s=1/R/2.355; d=(np.log(G)[None]-np.log(lam)[:,None])/s[:,None]; W=np.exp(-d**2/2); W/=W.sum(1)[:,None]; return W@spec
LN={"[Mg IV]":4.4871,"[Ar VI]":4.5295,"[K III]":4.618,"Pfb":4.6538,"[Fe II] a":4.6725,"H2 S9":4.6946,"[Fe II] b":4.8891,"[Ca V]":4.1585,"Bra":4.0523}
line=lambda w,R,l,v:np.exp(-((w-l*(1+v/c))/(l/R/2.355))**2/2)
def load(k,lo=4.2,hi=5.01):
    s=np.array([[float(x) for x in l.split(',')[1:]] for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'knot_exposures.csv')) if l.split(',')[0]==k])
    return s[(s[:,2]<900)&(s[:,0]>lo)&(s[:,0]<hi)]
def lsq(cols,f,e): # nonneg except the constant (last col, given twice with signs)
    A=np.stack(cols+[np.ones_like(f),-np.ones_like(f)],1)/e[:,None]; q,r=nnls(A,f/e); return r*r,q
if __name__=='__main__':
    V=np.arange(-6000,6001,250.); 
    for k in sys.argv[1:] or '123456ABC':
        s=load(k); w,f,e0=s[:,0],s[:,1],s[:,2]; R=np.clip(w/s[:,5],60,200); pk=np.nanpercentile(f,97); e=np.hypot(e0,.07*pk); res={}
        W={}; 
        pre={v:None for v in V}; lnG=np.log(G); sg=1/R/2.355
        M=np.array(list(SP.values())).T; keys=list(SP); best=(1e99,); prof={}
        for v in V:
            d=(lnG[None]-(np.log(w)-np.log(1+v/c))[:,None])/sg[:,None]; Wt=np.exp(-d**2/2); Wt/=Wt.sum(1)[:,None]; B=Wt@M; L=[line(w,R,LN[q],v) for q in ("[Mg IV]","[Ar VI]")]
            for i,(T,N) in enumerate(keys):
                b=B[:,i]; x,q=lsq([b/b.max()]+L,f,e); prof[(v,T,N)]=x
                if x<best[0]: best=(x,v,T,N,q,b.max())
            x,q=lsq([line(w,R,l,v) for l in LN.values()],f,e); res['nine lines, one speed']=min(res.get('nine lines, one speed',(1e99,0)),(x,11))
        x9=1e99  # individual speeds: coordinate descent from several starts
        for v0 in (-3000,0,1500,3000):
            vv={l:v0 for l in LN}; 
            for it in range(4):
                for l in LN:
                    X=[]
                    for v in V: t=dict(vv); t[l]=v; X.append(lsq([line(w,R,LN[a],t[a]) for a in LN],f,e)[0])
                    vv[l]=V[int(np.argmin(X))]
                x9=min(x9,min(X))
        res['nine lines, free speeds']=(x9,19)
        xg=1e99
        for a,b in product(np.arange(4.42,4.72,.02),np.arange(4.68,4.98,.02)):
            if b<=a+.04: continue
            for s1,s2 in product((.012,.03,.05,.08,.12),repeat=2):
                g=lambda m,sd:np.exp(-(w-m)**2/2/(sd**2+(m/R/2.355)**2)); xg=min(xg,lsq([g(a,s1),g(b,s2)],f,e)[0])
        res['two humps']=(xg,7); res['smooth curve']=(((f/e-np.stack([w**0,w-4.6,(w-4.6)**2],1)/e[:,None]@np.linalg.lstsq(np.stack([w**0,w-4.6,(w-4.6)**2],1)/e[:,None],f/e,rcond=None)[0])**2).sum(),3); res['CO']=(best[0],7)
        n=len(w); sc=min(x/(n-p) for x,p in res.values()); bic={a:x/sc+p*np.log(n) for a,(x,p) in res.items()}
        ok=[q for q,x in prof.items() if x/sc<best[0]/sc+3.5]; r=lambda i:(min(q[i] for q in ok),max(q[i] for q in ok))
        q=best[4]; ujy=q[0]/best[5]*1e-6; mass=ujy*(5.2*3.0857e21)**2*10**best[3]*28*1.6605e-24/1.989e33
        print(f'knot {k}: n {n} scale {sc:.2f} | dBIC vs CO: '+', '.join(f'{a} {bic[a]-bic["CO"]:+.0f}' for a in bic if a!='CO')+f' | v {best[1]:.0f} {r(0)} T {best[2]:.0f} {r(1)} logN {best[3]} {r(2)} MgIV {q[1]:.0f} ArVI {q[2]:.0f} uJy peak CO {q[0]:.0f}, CO mass {mass:.1e} Msun',flush=True)
