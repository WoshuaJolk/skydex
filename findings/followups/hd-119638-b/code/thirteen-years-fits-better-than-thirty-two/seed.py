import json,sys,numpy as np, prof as F
from multiprocessing import Pool
S=json.load(open('entry_summary.json'))['solutions']; P_=json.load(open('prof_%s.json'%F.SET)); out={(a,b):(c,q) for a,b,c,q in P_}
Q=[]
for n,s in S.items():
    for dw in(0,np.pi):
        for dO in(0,np.pi):
            for si in(1,-1): Q.append([np.log(s['P_yr']),s['e'],s['Tp_rel_d']/s['P_d'],si*np.radians(s['om_deg'])+dw,np.radians(s['Om_deg'])+dO,np.radians(s['inc_deg']),np.log(s['m2_mj'])])
c=sorted([(round(float((F.res(np.array(q))**2).sum()),1),i) for i,q in enumerate(Q)])[:4]; print('published orbits put straight into our model:',c,[(n,s['P_yr'],s['e'],s['m2_mj']) for n,s in S.items()])
G=sorted({k[0] for k in out}); good=[Q[i] for _,i in c]
def take(it):
    for P,em,u,c,q in it:
        if c<out[P,em][0]: out[P,em]=(c,q)
with Pool(9) as p:
    take(p.imap_unordered(F.pol,[(P,em,good) for P in G for em in(.45,.75,.95)],chunksize=1))
    for r in range(4): take(p.imap_unordered(F.pol,[(P,em,[out[k][1] for k in out if k[0] in G[max(0,i-1):i+2]]) for i,P in enumerate(G) for em in(.45,.75,.95)],chunksize=1))
m={em:min(out[P,em][0] for P in G) for em in(.45,.75,.95)}; print('best chi2 for the limits .45 .75 .95:',{k:round(v,1) for k,v in m.items()})
print('   P  above the best, with chi2 parts   e<0.45 | e<0.75 | e<0.95 : chi2-best, e, mass || Gaia Hip speeds at e<0.95')
for P in G:
    a,b=F.res(np.array(out[P,.95][1]),part=True); print('%5d '%P,' | '.join('%5.1f %.2f %5.2f'%(out[P,em][0]-m[em],out[P,em][1][1],np.exp(out[P,em][1][6])) for em in(.45,.75,.95)),'|| %.1f %.1f %.1f'%((a[:-2]**2).sum(),(a[-2:]**2).sum(),(b**2).sum()))
json.dump([[P,em,*out[P,em]] for P,em in out],open('prof2_%s.json'%F.SET,'w'),default=float)
