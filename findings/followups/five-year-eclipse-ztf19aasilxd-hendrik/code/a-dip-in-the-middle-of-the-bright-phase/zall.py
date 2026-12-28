"""One image per night and colour, 2019 to mid 2024 (all nights near the bright middle and near the end)"""
import os,time,sys,requests,pandas as pd
from concurrent.futures import ThreadPoolExecutor as T
RA,DE=273.23596,-14.54667;B='https://irsa.ipac.caltech.edu/ibe/'
m=pd.read_csv('meta.csv');m['mjd']=m.obsjd-2400000.5;m=m[m.infobits<33554432];m['n']=m.mjd.astype(int);m['q']=m.maglimit
near=m.mjd.between(59425,59520)|m.mjd.between(60200,60450);r=m[(m.filtercode=='zr')&m.mjd.between(58540,60450)&((m.maglimit>19.7)|near)];g=m[(m.filtercode=='zg')&((m.maglimit>20.6)|near)&(near|m.mjd.between(58200,58480)|m.mjd.between(58600,60200)|m.mjd.between(60450,60700))]
S=pd.concat([r,g]).sort_values('q').groupby(['filtercode','n']).tail(1);S['p']=(~S.mjd.between(59425,59520)).astype(int)+(~S.mjd.between(60200,60450)).astype(int);S=S.sort_values('p');os.makedirs('zz',exist_ok=True)
print(S.groupby('filtercode').size().to_dict())
def get(r):
    f=str(r.filefracday);fn=f'zz/x_{r.filtercode}_{f}_{r.field}.fits'
    if os.path.exists(fn):return 1
    u=f'{B}data/ztf/products/sci/{f[:4]}/{f[4:8]}/{f[8:]}/ztf_{f}_{r.field:06d}_{r.filtercode}_c{r.ccdid:02d}_o_q{r.qid}_sciimg.fits?center={RA},{DE}&size=120arcsec&gzip=false'
    for k in range(5):
        try:
            time.sleep(.7*k);x=requests.get(u,timeout=60)
            if x.status_code==200 and x.content[:6]==b'SIMPLE':open(fn,'wb').write(x.content);return 1
        except Exception:pass
    return 0
print(sum(T(2).map(get,S.itertuples())),'of',len(S))
