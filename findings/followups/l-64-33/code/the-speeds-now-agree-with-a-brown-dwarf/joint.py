"""Second method: one rest spectrum of L 64-33 itself, fitted to all visits together for each swing K"""
from vis import *
d,q,p,c=orbit();t,v,ev,X,F,E=raw('l');h=shape(q,p,t)
for kn in(10,14,20):
    W2.KN['l']=kn;Sx=setup(X,F,E,'l',60.);C=conts(Sx,1.4*h);Ks=np.arange(-2,5.01,.5);c=W2.scan(Sx,h,Ks,None,C);print('own rest spectrum, knots %d km/s: K %.2f +- %.2f'%(kn,*W2.par(Ks,c)))
