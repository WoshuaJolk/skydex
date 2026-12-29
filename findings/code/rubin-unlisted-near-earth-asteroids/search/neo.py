import requests,pandas as pd,time
t=time.time(); F='pdes,name,epoch,e,a,q,i,om,w,ma,tp,H,condition_code,data_arc,last_obs,first_obs,class,n_obs_used'; out=[]
for kw in ({'sb-group':'neo'},{'sb-class':'MCA'},{'sb-kind':'c'}):
    r=requests.get('https://ssd-api.jpl.nasa.gov/sbdb_query.api',params=dict(fields=F,**kw),timeout=100); j=r.json(); print(kw,r.status_code,j.get('count'),j.get('message'),round(time.time()-t,1)); out.append(pd.DataFrame(j['data'],columns=j['fields']))
d=pd.concat(out).drop_duplicates('pdes')
for c in ('epoch','e','a','q','i','om','w','ma','tp','H','data_arc'): d[c]=pd.to_numeric(d[c],errors='coerce')
d.to_parquet('neo.parquet'); print(len(d), d.first_obs.astype(str).sort_values().tail(3).tolist())
