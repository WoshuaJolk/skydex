import pandas as pd
r=pd.read_csv('inj.csv');r['hit']=(r.z>6)&(r.near>0)
for nm,c in(('|v|>=20',abs(r.v)>=20),('|v|<20',abs(r.v)<20)):
    for s in('target','control'):print(nm,s);print(r[c&(r.set==s)].groupby(['type','bl','f']).hit.mean().unstack().round(2).to_string())
