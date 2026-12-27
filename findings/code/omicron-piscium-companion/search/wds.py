# reads the Washington Double Star catalogue line by line and keeps the pairs near our targets
import sys,re,numpy as np,pandas as pd,cones
from scipy.spatial import cKDTree
T=cones.eye()
v=lambda r,d:np.stack([np.cos(np.radians(d))*np.cos(np.radians(r)),np.cos(np.radians(d))*np.sin(np.radians(r)),np.sin(np.radians(d))],-1)
y=17.5; tr=cKDTree(v((T.ra-T.pmra*y/3.6e6/np.cos(np.radians(T.dec))).values,(T.dec-T.pmdec*y/3.6e6).values)); L=[]; n=0
for l in sys.stdin:
    l=l.rstrip('\n'); m=re.match(r'\d{5}[+-]\d{4}',l)
    if not m: continue
    n+=1; c=l[112:130]
    try: ra=15*(int(c[0:2])+int(c[2:4])/60+float(c[4:9])/3600); dec=(int(c[10:12])+int(c[12:14])/60+float(c[14:18])/3600)*(-1 if c[9]=='-' else 1)
    except ValueError: ra=15*(int(l[0:2])+int(l[2:5])/600); dec=(int(l[6:8])+int(l[8:10])/60)*(-1 if l[5]=='-' else 1)
    L.append((ra,dec,l))
A=np.array([(a,b) for a,b,_ in L]); d,i=tr.query(v(A[:,0],A[:,1])); k=d*206265<420
pd.DataFrame(dict(t=T.source_id.values[i[k]],off=(d[k]*206265).round(1),line=[L[j][2] for j in np.where(k)[0]])).to_csv('wds_near.csv',index=False); print(n,'pairs read,',k.sum(),'near targets')
