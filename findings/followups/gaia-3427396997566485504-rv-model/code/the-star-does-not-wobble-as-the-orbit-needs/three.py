"""Star 2 with three LAMOST speeds (2012, 2013, Jan 2014). LAMOST speed = mean of the five deepest red and green lines (Mg 5183, H alpha, three Ca II), error from their scatter plus 5 km/s zero point. Jan 2015 spectrum is too noisy."""
import star2 as s,json,sys
from star2 import *
LN={'73007108':(2456226.28,[-59.3,-57.4,-41.7,-46.0,-44.4]),'171703131':(2456595.28,[-56.1,-59.4,-46.3,-59.6,-53.0]),'210613039':(2456680.08,[-47.9,-54.3,-52.3,-59.5,-55.1])}
L3=np.array([[a-2457936.875,np.mean(b),np.hypot(np.std(b,ddof=1)/5**.5,5.)] for a,b in LN.values()])
if __name__=='__main__':
    print('LAMOST speeds',L3.round(1).tolist());t=np.r_[T,L3[:,0]];v=np.r_[V,L3[:,1]];e=np.r_[E,L3[:,2]];G=np.exp(np.arange(np.log(6),np.log(1200),.008))
    with Pool(8) as p:Z=p.map(at,[(x,(t,v,e),.85) for x in G],chunksize=4)
    print('constant %.0f for %d'%(np.sum(((v-np.average(v,weights=1/e**2))/e)**2),len(t)));Z.sort(key=lambda z:z[1]+max(z[4],0));pk=[]
    for z in Z:
        if all(abs(np.log(z[0]/a[0]))>.03 for a in pk):pk.append(z)
        if len(pk)==9:break
    near=min([z for z in Z if 360<z[0]<380],key=lambda z:z[1])
    for z in pk+[near]:
        q=z[2];p_=vfit(q,t,v,e)[1];print('P %.1f e %.2f K %.1f speeds %.1f sky %+.1f sum %.1f | LAMOST dates %s'%(q[0],q[1],abs(z[3]),z[1],z[4],z[1]+z[4],np.round(p_[0]+p_[1]*shape(q,L3[:,0]),0)))
