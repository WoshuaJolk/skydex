# peers with a planet in the NASA Exoplanet Archive are taken out, then the counts are repeated
import csv,numpy as np
O={r['carmenes_id'].strip():r for r in csv.DictReader(open('obj.csv'))}; P=list(csv.DictReader(open('nea.csv'))); Z=list(csv.DictReader(open('peers2.csv'))); S=sorted({r['star'] for r in Z}); H={}
for n in S:
    a,d=float(O[n]['ra']),float(O[n]['dec'])
    for p in P:
        if np.hypot((float(p['ra'])-a)*np.cos(np.radians(d)),float(p['dec'])-d)*3600<90: H.setdefault(n,[]).append('%s (%s d)'%(p['pl_name'],p['pl_orbper'][:7]))
for n in H: print(n,H[n])
open('skip.txt','w').write('\n'.join(H)+'\n'); f=lambda k,Z:np.array([float(r[k]) for r in Z]); me=(4.60,6.37,.94,3.70)
for nm,K in(('peers without a known planet',[r for r in Z if r['star'] not in H]),('peers with one',[r for r in Z if r['star'] in H])):
    o,n,oc,nc=[f(k,K) for k in('odds','node','odds_corr','node_corr')]; b=(o>=me[0])&(n>=me[1]); print('%s: stars %d, records %d | odds %d, node %d, both %d | correlated: both %d | stars with both: %s | 95%% and highest of odds %.1f %.1f, of node %.1f %.1f'%(nm,len({r['star'] for r in K}),len(K),(o>=me[0]).sum(),(n>=me[1]).sum(),b.sum(),((oc>=me[2])&(nc>=me[3])).sum(),sorted({r['star'] for r,x in zip(K,b) if x}),np.percentile(o,95),o.max(),np.percentile(n,95),n.max()))
