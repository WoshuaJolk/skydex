"""Star 2: both orbits against all raw spectra at once (one smooth rest spectrum, levels tuned to each orbit in turn)."""
import numpy as np
from sptest import *
import star2 as s2
q1=np.load('q124.npy')
if __name__=='__main__':
    t,v,ev,ok,lam,F,E=loads('g');x,F,E=prep(lam,F,E);tt=(2010+t/365.25-2017.5)*365.25;H={'124 d':-s2.shape(tuple(q1),tt),'published 369 d':h_of('g',t)};Ks=np.arange(16,61,4.)
    for lab,k in(('valid visits',ok),('all visits',abs(v)<300)):
        S=setup(x,F[k],E[k],'g',240.);r={}
        for nm,h in H.items():
            C=conts(S,36*h[k]);c=scan(S,h[k],Ks,None,C);a,e=par(Ks,c);c0=cost(S,0*h[k],cont=conts(S,0*h[k]));r[nm]=c.min();print(lab,k.sum(),nm,'K %.1f, chi2 against constant speed %+.1f'%(a,c.min()-c0))
        print('   124 d better by %.1f'%(r['published 369 d']-r['124 d']))
