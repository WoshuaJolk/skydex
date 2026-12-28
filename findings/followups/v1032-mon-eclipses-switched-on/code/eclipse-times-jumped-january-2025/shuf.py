"""Shuffled years: how much does a steady tipping improve the fit over a fixed tilt?"""
from rate import *
d=data();c0=2*fitr(d,0)[0].cost;r1=fitr(d)[0];chi=2*r1.cost/len(d);g=np.random.default_rng(int(sys.argv[1]));u=np.sort(d.s.unique());o=[]
for _ in range(100):
    q=d.copy();q['yr']=d.yr-d.s+d.s.map(dict(zip(u,g.permutation(u))));o.append((c0-min(2*fitr(q,1,np.r_[4.5,x,0,1.])[0].cost for x in(.2,-.2)))/chi)
print('real gain %.0f; 100 shuffles: median %.0f, largest %.0f'%((c0-2*r1.cost)/chi,np.median(o),max(o)))
