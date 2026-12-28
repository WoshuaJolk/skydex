import requests,io,pandas as pd,os
from concurrent.futures import ThreadPoolExecutor
Q=lambda c:pd.read_csv(io.StringIO(requests.get('https://skyserver.sdss.org/dr17/SkyServerWS/SearchTools/SqlSearch',params=dict(cmd=c,format='csv'),timeout=90).text),comment='#')
B="select top {n} a.apogee_id,a.telescope,a.field,a.nvisits,a.snr,a.vhelio_avg,b.teff,b.logg,b.m_h,b.vsini,b.aspcap_chi2 from apogeeStar a join aspcapStar b on a.apstar_id=b.apstar_id where {w}"
L=[('target',1,"a.apogee_id='2M01145871+1010316'"),('control',60,"a.telescope='lco25m' and b.teff between 6300 and 6700 and b.logg between 4.05 and 4.6 and b.m_h between -0.45 and 0.05 and b.vsini between 4 and 11 and a.snr between 85 and 200 and a.vscatter<0.5")]
for t in(5200,4800,4400,4000,3700,3400):L.append((f'T{t}',3,f"b.teff between {t-60} and {t+60} and b.logg between 4.4 and 5.2 and b.m_h between -0.3 and 0.05 and a.snr between 200 and 600 and b.vsini<6 and a.vscatter<0.3 and a.nvisits>1"))
def f(l):d=Q(B.format(n=l[1],w=l[2]));d['set']=l[0];return d
with ThreadPoolExecutor(4) as p:d=pd.concat(p.map(f,L));d.to_csv('list.csv',index=False);print(d.groupby('set').agg({'snr':['size','median'],'teff':'median','vsini':'median'}))
os.makedirs('sp',exist_ok=True)
def g(r):
    o=f"sp/{r.apogee_id}.fits"
    if os.path.exists(o):return 200,0
    for k in range(4):
        try:
            x=requests.get(f"https://{('data.sdss5.org','data.sdss.org')[k%2]}/sas/dr17/apogee/spectro/aspcap/dr17/synspec_rev1/{r.telescope}/{r.field}/aspcapStar-dr17-{r.apogee_id}.fits",timeout=40)
            if x.ok:open(o,'wb').write(x.content);return 200,len(x.content)
        except Exception:pass
    return 'fail',0
with ThreadPoolExecutor(5) as p:R=list(p.map(g,d.itertuples()))
print(pd.Series([r[0] for r in R]).value_counts(),sum(r[1] for r in R)/1e6)
