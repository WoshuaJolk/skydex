"""Light share in H that an ordinary dwarf of a given mass would have beside TYC 616-898-1. Mass - M_K from Mann et al. 2019; H-K = 0.2 for dwarfs below 0.6, 0.12 above"""
import numpy as np
from scipy.optimize import brentq
a=[-.642,-.208,-8.43e-4,7.87e-3,1.42e-4,-2.13e-4];m=lambda k:10**sum(c*(k-7.5)**i for i,c in enumerate(a))
D=5*np.log10(330.7)-5;H=10.486-D;print('M_H of the system %.2f'%H)
def share(M,n=1):
    k=brentq(lambda k:m(k)-M,4.,10.5) if M<=m(4.) else None;h=k+(.2 if M<.6 else .12);r=10**(-.4*(h-H));return r   # share of the total H light, one star
for M in(.72,.7,.65,.6,.5,.4,.35,.3,.25,.2,.15):
    try:print(M,'share %.1f%%'%(100*share(M)))
    except Exception as e:print(M,e)
for f in(.03,.05,.02):print('share %.0f%% -> mass %.2f'%(100*f,brentq(lambda M:share(M)-f,.12,.7)))
print('top of the relation %.2f'%m(4.))
