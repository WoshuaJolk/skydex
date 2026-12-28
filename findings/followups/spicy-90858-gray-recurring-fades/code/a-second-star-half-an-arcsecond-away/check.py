"""Is the neighbour equally bright in 2017 and 2018? And the colour slope in the bright state with the neighbour removed; shift against field stars"""
import json,numpy as np,pandas as pd
O=json.load(open('two.json'))
for o in O:
    c=[x for x in o['ctl'] if x[0]>15.5];print(o['filt'],int(o['mjd']),'centre of our star %.3f arcsec from the Gaia place; field stars: median %.3f, largest %.3f (n %d)'%(np.hypot(o['one']['east'],o['one']['north']),np.median([x[4] for x in c]),max(x[4] for x in c),len(c)))
d=pd.read_csv('e_photometry.csv');z=d[d.survey=='ZTF'];R=z[z.band=='r'];o=np.array([(R.mag[abs(R.year-q.year)<3/365.25].mean(),q.mag,int(q.year*2)) for _,q in z[z.band=='g'].iterrows()]);o=o[np.isfinite(o[:,0])];rng=np.random.default_rng(3)
def sl(o,gn,rn):c=lambda m,n:-2.5*np.log10(10**(-.4*m)-10**(-.4*n));return np.polyfit(c(o[:,0],rn),c(o[:,1],gn),1)[0]
for lim in(17.5,18):
    k=o[o[:,0]<lim];u=np.unique(k[:,2]);B=[sl(np.concatenate([k[k[:,2]==v] for v in rng.choice(u,len(u))]),21.06+rng.normal(0,.2),20.06+rng.normal(0,.2)) for _ in range(500)];print('r brighter than',lim,'n',len(k),'half years',len(u),'slope measured %.3f, neighbour removed %.3f +- %.3f'%(np.polyfit(k[:,0],k[:,1],1)[0],sl(k,21.06,20.06),np.std(B)))
for n,(a,b) in dict(all=(2009,2027)).items():pass
for X in(.4,.48,.6):
    s=.174/X;m=18.95;print('distance %.2f: share in r June 2018 %.2f, neighbour r %.2f, star alone r %.2f'%(X,s,m-2.5*np.log10(s),m-2.5*np.log10(1-s)))
p=pd.read_csv('det.csv');p=p[(p.psfFlux>0)&(p.psfQfPerfect>.9)];p['x']=(p.ra-281.2247226)*np.cos(np.radians(8.538))*3600;p['y']=(p.dec+8.5381123)*3600;p=p[np.hypot(p.x,p.y)<1];p['mag']=8.9-2.5*np.log10(p.psfFlux);out={}
for f,n in((1,'g'),(2,'r'),(3,'i'),(4,'z')):q=p[p.filterID==f].sort_values('mag');out[n]=[[round(a,3),round(b,3)] for a,b in zip(q.mag,-q.x)]
json.dump(out,open('plot.json','w'))
