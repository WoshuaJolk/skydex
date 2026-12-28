"""Why formal errors are too small: is the noise of neighbouring wavelength points shared?"""
from joint import *
for n,(s,P,T0) in TG.items():
    z=S(s,'HD189733',0);r=np.where(z.ok,(z.F-z.lev[:,None])/(np.where(z.ok,z.E,1)*z.sc[:,None]),0);a=[np.mean(r[:,:-k]*r[:,k:])/np.mean(r*r) for k in range(1,7)];print(n,'noise shared with neighbour 1..6:',np.round(a,2),'error factor for wide features %.2f'%(1+2*sum(a[:3]))**.5)
