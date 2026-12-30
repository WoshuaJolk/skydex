"""Points of the plot: our speeds in ten groups by date in the orbit, and the two curves"""
from vis import *
d,q,p,c=orbit();t,s,es,h=np.load('mine.npy');P,e,T=q;ph=((2010+t/365.25-2017.5-T)/P)%1;K,_,j,_=swing(h,s,es);w=1/np.hypot(es,j)**2;g=np.sum(w*(s-K*h))/w.sum();o=ph.argsort()
open('pts_obs.csv','w').write('phase,speed\n'+''.join('%.3f,%.2f\n'%(np.average(ph[i],weights=w[i]),np.average(s[i],weights=w[i])-g) for i in np.array_split(o,10)))
x=np.arange(0,1.001,.02);hh=shape(q,p,(T+x*P+7.5)*365.25)
for n,k in(('fit',K),('dark',1.593)):open(f'pts_{n}.csv','w').write('phase,speed\n'+''.join('%.2f,%.3f\n'%(a,k*b) for a,b in zip(x,hh)))
