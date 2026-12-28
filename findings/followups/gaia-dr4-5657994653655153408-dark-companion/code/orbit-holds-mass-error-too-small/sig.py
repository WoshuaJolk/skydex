"""How often does a random deal of the visits do as well as the true orbit clock? (star TIC 189644408 and TIC 189805773)"""
import numpy as np,pandas as pd
from orbfit import *;from run import A
from multiprocessing import Pool
def D(z,ph,kp):r=fit(z,ph);return max(at(r['prof'],kp),at(r['prof'],-kp))-at(r['prof'],0),r['K'],r['gain']-r['gain0']
def go(a):
    s,pat,blur,seed=a;q=A[A.id==s].iloc[0];z=S(s,pat,blur);ph=kep(z.T,q.period,q.eccentricity,q.t_periastron,q.arg_periastron);R=np.random.default_rng(seed);return s,[D(z,R.permutation(ph),q.Kp) for _ in range(60)]
if __name__=='__main__':
    L=[('5657994653655153408','HD69830',0),('6338423851089642752','HD32147',15)]
    for s,pat,blur in L:
        q=A[A.id==s].iloc[0];z=S(s,pat,blur);ph=kep(z.T,q.period,q.eccentricity,q.t_periastron,q.arg_periastron);r=fit(z,ph);g=np.flatnonzero(z.good);print(s,'true',D(z,ph,q.Kp))
        for i in(0,1):
            f=fit(z,ph,use=g[i::2]);print('  half',i,f['K'],'at +',round(at(f['prof'],q.Kp),1),'-',round(at(f['prof'],-q.Kp),1),'0',round(at(f['prof'],0),1))
        o=g[np.argsort(ph[g])];v=np.arange(-150,150.1,1.)
        for c in np.array_split(o,5):
            a,_=z.gain(ph*0,[0.],v,c);w=np.exp((a[0]-a[0].max())/2);w/=w.sum();m=(w*v).sum();print('  phase curve %.2f..%.2f n=%d v=%.0f +- %.0f peak %.0f gain %.1f'%(ph[c].min(),ph[c].max(),len(c),m,((w*(v-m)**2).sum())**.5,v[a[0].argmax()],a[0].max()))
    with Pool(9) as p:R=p.map(go,[(*l,i) for l in L for i in range(9)],1)
    for s,_,_ in L:
        x=np.array(sum([b for a,b in R if a==s],[]));print(s,len(x),'share with D>=6.4: %.3f; D>=0: %.3f'%((x[:,0]>=6.4).mean(),(x[:,0]>=0).mean()))
