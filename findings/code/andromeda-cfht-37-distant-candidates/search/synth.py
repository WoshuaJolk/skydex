"""synthetic movers anchored on real pointings: synth.py exposures.csv n_per_pointing out.npz seed"""
import sys; sys.path.insert(0,'src'); import numpy as np,pandas as pd; from orbits import *; import orbits
SITES['cfht']=(-155.468876,19.825252,4204.); E=pd.read_csv(sys.argv[1]); n=int(sys.argv[2]); rng=np.random.default_rng(int(sys.argv[4]))
P=E.assign(k=E.target_name.astype(str)+'_'+(E.t_min//200).astype(int).astype(str)).drop_duplicates('k'); P=P.loc[P.index.repeat(n)]; N=len(P)
ra=np.radians(P.s_ra.values+rng.uniform(-.48,.48,N)/np.cos(np.radians(P.s_dec.values))); de=np.radians(P.s_dec.values+rng.uniform(-.48,.48,N)); t=P.tm.values; O=observer_bary(t,'cfht')
R=np.where(rng.random(N)<.65,rng.uniform(30,50,N),rng.uniform(50,100,N)); u_=np.c_[np.cos(de)*np.cos(ra),np.cos(de)*np.sin(ra),np.sin(de)]; b=(O*u_).sum(1); D=-b+np.sqrt(b*b-(O*O).sum(1)+R*R); X=O+D[:,None]*u_
c=X/np.linalg.norm(X,axis=1)[:,None]; pole=np.array([0,-SE,CE]); e=np.cross(pole,c); e/=np.linalg.norm(e,axis=1)[:,None]; nn=np.cross(c,e); az=np.radians(rng.uniform(-35,35,N)); v=np.sqrt(GMB/R)*rng.uniform(.78,1.2,N)
V=(np.cos(az)[:,None]*e+np.sin(az)[:,None]*nn)*v[:,None]+c*(rng.uniform(-.2,.2,N)*v)[:,None]; r=rng.uniform(21.5,25.3,N); H=r-5*np.log10(D*R)
np.savez(sys.argv[3],X=X,V=V,t0=t,H=H,R=R,r=r); print(N,'synthetics',len(P.k.unique()),'pointing-seasons')
