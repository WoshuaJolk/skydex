"""Two hotter line patterns, from bright F dwarfs, added to pat.txt (HD69830 ... HD219134 come from the earlier report's templ.py)"""
import numpy as np,pandas as pd
from concurrent.futures import ThreadPoolExecutor
from pull import one
C=299792.458;L=[('HD142860','1193030490492925824'),('HD128167','1284257623084916480'),('HD102870','3796442680948579328'),('HD9826','348020482735930112')]
with ThreadPoolExecutor(4) as t:print(list(t.map(one,[s for _,s in L])))
q=np.loadtxt('pat.txt');gx=q[:,0];o=[];h=open('pat.txt').readline().split()[1:]
for n,s in L:
    if n in h:continue
    try:z=np.load(f'npz/{s}.npz')
    except Exception as e:print(n,'none');continue
    v=pd.read_csv(f'rv_{s}.csv').set_index('transit_id').radial_velocity;R=[np.interp(gx,np.log(z['lam'][k])-np.log1p(v[i]/C),f[k]) for f,i in zip(z['F'],z['I']) if np.isfinite(v[i]) for k in[np.isfinite(f)] if k.mean()>.9]
    if len(R)<3:print(n,'few',len(R));continue
    m=np.median(R,0);print(n,len(R),'visits, deepest line %.2f'%m.min(),'scatter %.4f'%np.median(abs(np.array(R)-m)));q=np.c_[q,m/np.percentile(m[80:-80],85)-1];h.append(n)
np.savetxt('pat.txt',q,fmt='%.8f'+' %.4f'*(q.shape[1]-1),header=' '.join(h))
