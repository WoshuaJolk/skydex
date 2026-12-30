"""Speeds expected for 3200647944384063616 on new dates, for the two signs of the orbit, tied to the 2008 SDSS speeds"""
from final import *
import datetime
d,ja,q,p,Kd=orb('h2');D=['2027-01-15','2027-02-15','2027-03-15','2027-08-15','2027-09-15','2027-10-15','2027-11-15','2027-12-15','2028-01-15','2028-02-15','2028-03-15','2028-04-15','2028-08-15','2028-09-15','2028-10-15'];tt=np.array([(datetime.date.fromisoformat(x)-datetime.date(2014,12,9)).days for x in D],float)   # BTJD 0 = 2014-12-08.5
tn=np.r_[[btjd(x[0]) for x in SD],tt-.5]
def one(s):
    e,x=d,q
    if s:
        g=np.random.default_rng(s);i=g.integers(0,len(d['y']),len(d['y']));e={k:v[i] for k,v in d.items()};c,x=fit(e,ja,[q],40)
    _,pp,_=lin(x,e,ja);h=shape(x,pp,tn);m,a0,inc,_=mass(x,e,ja,.05,ST['h2'][1]);K=Kof(m,'h2',x,inc);h=h if np.dot(h,shape(q,p,tn))>0 else -h;return np.r_[K*(h[2:]-h[:2].mean())]
if __name__=='__main__':
    with Pool(9) as P:B=np.array(P.map(one,range(201),chunksize=5))
    for n,g in(('a',-1),('b',1)):
        tn=np.r_[tn[:2],np.arange(4400,5100,10.)] if n=='a' else tn;r=one(0);open(f'pts_{n}.csv','w').write('day,speed\n'+''.join('%.0f,%.2f\n'%(t-4406.5,-19.77+g*z) for t,z in zip(tn[2:],r)))
    v=np.mean([x[1] for x in SD])
    for i,x in enumerate(D):print(x,'orbit A (K -%.1f): %+.0f, orbit B (K +%.1f): %+.0f, both +- %.1f'%(Kd,v-B[0,i],Kd,v+B[0,i],B[1:,i].std()))
