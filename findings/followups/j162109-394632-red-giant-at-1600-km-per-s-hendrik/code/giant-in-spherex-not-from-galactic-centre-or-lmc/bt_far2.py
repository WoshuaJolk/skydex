"""Motion chi2 and flight time of the best distant galaxies for each distance of the star."""
import sys; sys.argv=['x','none','0']; import numpy as np
exec(open('bt_run.py',encoding='utf8').read().split("part=sys.argv[1]")[0].replace("b.World()","b.World()").replace('np.r_[0,np.arange(20,350,10.)]','np.r_[0.]'))
c=w.cat; k=(c.L>10.7).values; hi=c[k].reset_index(drop=True); ti=np.where((b.TG%100==0)&(b.TG>=100))[0]; t=b.TG[ti]; a=b.A(t); g=b.GROW(t); X=np.stack([b.A(s)*(w.cx[k]+w.cv[k]/(b.H0*b.F0)*(b.GROW(s)-1)) for s in t]); U=np.gradient(X,-t*b.MYR,axis=0); n=w.cx[k]/np.linalg.norm(w.cx[k],axis=1)[:,None]; nn=np.einsum('gk,gl->gkl',n,n); s=(hi.err.values*1e3)[None]*(a*(1+(1-g)/b.F0))[:,None]; vt=150*(a*(1-g)/(b.H0*b.F0)); sg=(s**2)[:,:,None,None]*nn+(vt**2)[:,None,None,None]*(I-nn)
D0=Ds.copy(); J0,S00,V00=J.copy(),S0.copy(),V0.copy()
for i,D in enumerate(D0):
    Ds=np.array([D]); J,S0,V0=J0[:,i:i+1],S00[:,i:i+1],V00[:,i:i+1]; wD=np.ones(1); pr=lambda D:1.
    chi,P,info=score(X,U,sg,ti); q=np.where(chi[0]<6)[0]; q=q[np.argsort(info[q,1])]; print('%4d kpc: %d galaxies with motion chi2<6; earliest arrivals: '%(D,len(q))+'; '.join('%s %.0f Myr %.0f km/s chi2 %.1f'%(hi.name[j],info[j,1],info[j,2],chi[0,j]) for j in q[:5]))
