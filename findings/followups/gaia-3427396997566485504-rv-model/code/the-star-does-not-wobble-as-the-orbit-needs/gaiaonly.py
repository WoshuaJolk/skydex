"""Star 2 with Gaia speeds only: best periods, then the speed they predict for the LAMOST dates (not used in the fit)."""
import star2 as s,numpy as np,sys
from star2 import *
def go(a):return at(a)
if __name__=='__main__':
    t,v,e=T,V,E;G=np.exp(np.arange(np.log(6),np.log(1200),.009))
    with Pool(8) as p:Z=p.map(at,[(x,(t,v,e),.8) for x in G],chunksize=4)
    Z.sort(key=lambda z:z[1]);pk=[]
    for z in Z:
        if all(abs(np.log(z[0]/a[0]))>.03 for a in pk):pk.append(z)
        if len(pk)==10:break
    for z in pk+[min([z for z in Z if 355<z[0]<385],key=lambda z:z[1])]:
        q=z[2];pr=vfit(q,t,v,e)[1];print('P %.1f e %.2f K %.1f chi2 %.0f sky %+.1f | predicts for 2012 and 2013: %s, seen -54, -63.9'%(q[0],q[1],abs(z[3]),z[1],z[4],np.round(pr[0]+pr[1]*shape(q,L[:,0]),1)))
