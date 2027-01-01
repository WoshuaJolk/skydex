import numpy as np,glob
from astropy.io import fits
def ccm(w,Rv):  # CCM89 UV, w in A, A/Av
    x=1e4/np.asarray(w,float); a=np.zeros_like(x); b=np.zeros_like(x)
    o=(x>=1.1)&(x<3.3); y=x[o]-1.82
    a[o]=1+.17699*y-.50447*y**2-.02427*y**3+.72085*y**4+.01979*y**5-.77530*y**6+.32999*y**7
    b[o]=1.41338*y+2.28305*y**2+1.07233*y**3-5.38434*y**4-.62251*y**5+5.30260*y**6-2.09002*y**7
    u=x>=3.3; xx=x[u]; fa=np.where(xx>=5.9,-.04473*(xx-5.9)**2-.009779*(xx-5.9)**3,0); fb=np.where(xx>=5.9,.2130*(xx-5.9)**2+.1207*(xx-5.9)**3,0)
    a[u]=1.752-.316*xx-.104/((xx-4.67)**2+.341)+fa; b[u]=-3.090+1.825*xx+1.206/((xx-4.62)**2+.263)+fb
    return a+b/Rv
def zams(M):
    L=(.39704170*M**5.5+8.52762600*M**11)/(.00025546+M**3+5.43288900*M**5+5.56357900*M**7+.78866060*M**8+.00586685*M**9.5)
    R=(1.71535900*M**2.5+6.59778800*M**6.5+10.08855*M**11+1.01249500*M**19+.07490166*M**19.5)/(.01077422+3.08223400*M**2+17.84778*M**8.5+M**18.5+.00022582*M**19.5)
    return L,R,5772*(L/R**2)**.25
K={}
for f in glob.glob('ck/*.fits'):
    d=fits.open(f)[1].data; K[int(f[-10:-5].strip('_'))]=(d['WAVELENGTH'].astype(float),d['g40'].astype(float))
T=np.array(sorted(K)); W=K[T[0]][0]
def surf(te):
    te=np.clip(te,T[0],T[-1]); j=min(max(np.searchsorted(T,te),1),len(T)-1); t=(te-T[j-1])/(T[j]-T[j-1])
    return np.exp((1-t)*np.log(K[T[j-1]][1]+1e-30)+t*np.log(K[T[j]][1]+1e-30))
BANDS=[(1700,1950),(2400,2600),(2600,3000),(3000,3200)]
def flux(te,R,plx,E,Rv=3.1,bands=BANDS):
    f=surf(te)*(R*6.957e10/(3.0857e21/plx))**2*10**(-.4*ccm(W,Rv)*Rv*E)
    return np.array([np.interp(np.linspace(a,b,60),W,f).mean() for a,b in bands])
def obs(fn,bands):
    o=[]
    for r in fits.open(f'iue/{fn}.mxlo.gz')[1].data:
        n=r['NPOINTS'];w=r['WAVELENGTH']+np.arange(n)*r['DELTAW'];F=r['FLUX'][:n];q=r['QUALITY'][:n]
        for a,b in bands:
            m=(w>=a)&(w<b)&(q>-1000); o.append((F[m].mean(),F[m].std()/np.sqrt(m.sum())) if m.sum()>5 else (np.nan,np.nan))
    return np.array(o)
def m2of(M1,x):
    from scipy.optimize import brentq
    return brentq(lambda m:m**3/(M1+m)**2-x,.01,100)
