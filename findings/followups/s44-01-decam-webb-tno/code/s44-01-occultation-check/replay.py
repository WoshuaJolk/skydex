"""Offline reconstruction of the selected alignments and forecast comparisons."""
from pathlib import Path
import pandas as pd,numpy as np
root=Path(__file__).resolve().parent
def read(f):return pd.read_csv(root/(f+'.csv'),dtype={'id':str,'source_id':str})
f=read('forecast');w=f[(f.model=='joint')&(f.alt>20)&(f.sun_alt< -12)].sort_values('cross_sd_km')
assert len(w)==13 and w.id.nunique()==13
assert len(read('passages'))>=44
assert len(read('astrometry'))==40 and len(read('space'))==4
assert read('space').date.nunique()==1
d=read('leaveout')
for name,expected in [('ground',0),('inflated',13)]:
 a=f[(f.model==name)&f.id.isin(w.id)];assert len(a)==13 and a.lat.notna().sum()==expected
 print(name,'intersections',a.lat.notna().sum())
n=d[d.date!='2026-09-14'].groupby('id').lat.count()
print('Intersections in ground omissions',n.value_counts().to_dict())
assert len(n)==13 and (n==30).sum()==11 and (n==28).sum()==2
v=w.iloc[0];assert v.id=='4062475051288440960'
assert np.isclose(v.cross_sd_km,6378.137*v.sig/v.earth)
print('Lowest nominal uncertainty',v.time,v.id,v.cross_sd_km,v.time_sd_s)
c=read('multisite')
p=c[(c.model=='joint')&(c.id==v.id)&(c.error==.05)&(c.n==3)].sort_values('correlation')
assert np.allclose(p.updated_km,[426.84,455.42],atol=.02)
print(p[['dates','correlation','updated_km']].to_string(index=False))
q=read('projection');assert np.isclose(q[q.id==v.id].star_cross_km.iloc[0],17.76,atol=.02)
print('Stellar contribution',q[q.id==v.id].star_cross_km.iloc[0],'km, ignoring astrophysical photocenter shifts')
