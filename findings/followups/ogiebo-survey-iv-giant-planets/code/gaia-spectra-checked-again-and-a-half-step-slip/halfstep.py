"""The survey's recipe for K (rvbatch.py: likelihood on a grid, running sum, value where the sum reaches one half) on a perfect bell curve with a known centre"""
import numpy as np
for dK in(2.,3.,5.):
    K=np.arange(-120,120.1,dK)
    for sd in(1.5,3.,6.,10.):
        d=[]
        for K0 in np.linspace(-5,5,41):
            p=np.exp(-.5*((K-K0)/sd)**2);p/=p.sum();c=np.cumsum(p);d.append([np.interp(x,c,K)-K0-s*sd for x,s in((.5,0),(.16,-.9945),(.84,.9945),(.9985,2.968))])
        d=np.array(d).mean(0);print('step %.0f km/s, true error %4.1f: median off by %.2f, 16%% point %.2f, 84%% point %.2f, 99.85%% point %.2f km/s'%(dK,sd,*d))
