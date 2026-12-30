"""Fit of a FIXED rest spectrum to faint Gaia spectra: chi2 of each visit at each speed (table), then of all visits together for each mean speed and swing K (grid)."""
import sys,numpy as np
from hk import *
TP=None
EDGE=260.
def table(X,F,E,Vg,dep):      # chi2 of each visit at each speed, for each line depth
    k_=(X>X[0]+EDGE/CK)&(X<X[-1]-EDGE/CK);X,F,E=X[k_],F[:,k_],E[:,k_]      # only pixels that stay inside the template at every trial speed
    lo,hi,dk,c=TP;z=(X-X.mean())/(X[-1]-X[0])*2;T=[W2.basis(X-v/CK,lo,hi,dk)@c for v in Vg];nT=np.median(T[0]);o=np.zeros((len(dep),len(F),len(Vg)))
    for a,s in enumerate(dep):
        for j,t in enumerate(T):
            m=1+s*(t/nT-1);B=np.array([m,m*z,m*z*z,m*z**3])
            for i in range(len(F)):
                w=1/E[i]**2;N=(B*w)@B.T;y=F[i];b=B@(w*y);o[a,i,j]=(w*y*y).sum()-b@np.linalg.solve(N,b)
    return o
def grid(tab,h,Vg,Gs,Ks,idx=None):
    idx=range(tab.shape[0]) if idx is None else idx;Q=np.zeros((len(Ks),len(Gs)))
    for i in idx:V=Gs[None,:]+Ks[:,None]*h[i];Q+=np.interp(V,Vg,tab[i])
    return Q
def bestK(Q,Ks):c=Q.min(1);return par(Ks,c)
