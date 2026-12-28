import json,numpy as np,pandas as pd
d=json.load(open('al.json'));print({k:len(v) for k,v in d.items()})
q=pd.DataFrame([dict(mjd=x['mjd'],b=x['fid'],m=x['magpsf'],e=x['sigmapsf'],s=x['isdiffpos'],mr=x.get('magnr') or (x.get('extra_fields') or {}).get('magnr'),dn=x.get('distnr'),rb=x.get('rb')) for x in d['detections']]);q['f']=10**(-.4*(q.m-23.9))*q.s
print(q.b.value_counts().to_dict(),q.s.value_counts().to_dict());print(q.mr.describe(),q.dn.describe())
q['y']=2000+(q.mjd-51544.5)/365.25;q['h']=(q.y*4).astype(int)/4;print(q.groupby(['b','h']).agg(n=('m','size'),med=('m','median'),lo=('m','min'),hi=('m','max'),sd=('m','std'),e=('e','median')).round(2).to_string())
q.to_csv('alerts.csv',index=False)
nn=pd.DataFrame(d['non_detections']);print(len(nn));
if len(nn):print(nn.columns.tolist());print(nn[nn.mjd<59010].sort_values('mjd').tail(20).to_string())
print(q.sort_values('mjd').head(25)[['mjd','b','m','e','s']].to_string())
c=q.groupby(q.mjd.astype(int)).size();print(c[c>5].to_dict())
