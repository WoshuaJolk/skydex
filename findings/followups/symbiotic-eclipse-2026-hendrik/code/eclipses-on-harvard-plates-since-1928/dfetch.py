import os
import requests,io,pandas as pd,numpy as np,os,time,sys
from concurrent.futures import ThreadPoolExecutor as T
B='https://api.starglass.cfa.harvard.edu/public/dasch/dr7/';ra,de=257.22754,-23.09439;import os;os.makedirs('dl',exist_ok=True);T0=0
if not os.path.exists('cat.csv'):
    J=requests.post(B+'querycat',json=dict(refcat='apass',ra_deg=ra,dec_deg=de,radius_arcsec=1500),timeout=90).json();open('cat.csv','w').write('\n'.join(J))
c=pd.read_csv('cat.csv');c['sep']=np.hypot((c.ra_deg-ra)*np.cos(np.radians(de)),c.dec_deg-de)*3600;c['stdmag']=pd.to_numeric(c.stdmag,errors='coerce');c=c.sort_values('sep')
t0=time.time();print(len(c));print(c.head(4)[['ref_text','ref_number','stdmag','color','sep','num_matches','class']] if 'ref_text' in c else c.head(3).T)
m=c.iloc[0].stdmag;w=c[(abs(c.stdmag-m)<.9)&(c.num_matches>40)].head(130);s=[c.iloc[0]]+[r for _,r in w.iterrows() if r.sep>3]
def f(r):
    o=f'dl/{int(r.ref_number)}.csv'
    if os.path.exists(o) or time.time()-t0>95:return
    try:
        J=requests.post(B+'lightcurve',json=dict(refcat='apass',ref_number=int(r.ref_number),gsc_bin_index=int(r.gsc_bin_index)),timeout=60).json();d=pd.read_csv(io.StringIO('\n'.join(J)),low_memory=False);d=d[d.ra_deg.notna()&d.x_image.notna()] if 'x_image' in d else d;d.to_csv(o,index=False)
    except Exception as e:print(repr(e)[:80])
with T(4) as e:list(e.map(f,s))
print(len(s),len(os.listdir('dl')),round(time.time()-t0));c.to_csv('cat2.csv',index=False)
