"""Gaia visit spectra of a faint star fitted along a known astrometric orbit. The sky orbit fixes the speed curve apart from its sign
(astrometry cannot tell approach from recession), so K runs over both signs. Prediction for a dark companion: K = +Kp or -Kp."""
import numpy as np,pandas as pd,sys
from joint import S,KG
def kep(T,P,e,tp,w):
    M=2*np.pi*((T-936.875-tp)/P%1);E=M+e*np.sin(M)
    for _ in range(40):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    n=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));w=np.radians(w);return np.cos(n+w)+e*np.cos(w)
def fit(z,ph,use=None):
    use=np.flatnonzero(z.good) if use is None else use;b=np.arange(-200,200.1,2.);K=KG[::2]   # coarse search over both signs and all speeds
    a,_=z.gain(ph,K,b,use);j=np.unravel_index(a.argmax(),a.shape);g=np.arange(b[j[1]]-45,b[j[1]]+45.1,1.);a,s=z.gain(ph,KG,g,use);m=a.max();w=np.exp((a-m)/2);p=w.sum(1);p/=p.sum();mu=(p*KG).sum();i=np.unravel_index(a.argmax(),a.shape)
    pr=a.max(1);return dict(K=KG[i[0]],mu=mu,sd=((p*(KG-mu)**2).sum())**.5,gam=g[i[1]],S=s[i],gain=m,gain0=pr[len(KG)//2],prof=pr-m,n=len(use))
def at(prof,k):return float(np.interp(k,KG,prof))
