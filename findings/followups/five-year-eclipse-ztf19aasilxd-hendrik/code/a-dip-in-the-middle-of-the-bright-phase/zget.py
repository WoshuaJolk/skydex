"""ZTF single images around the star (IRSA): list, choose the sharpest per phase, get 60 arcsec cutouts"""
import requests,io,os,pandas as pd,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
RA,DE=273.23596,-14.54667;B='https://irsa.ipac.caltech.edu/ibe/'
if not os.path.exists('meta.csv'):open('meta.csv','w').write(requests.get(B+'search/ztf/products/sci',params=dict(POS=f'{RA},{DE}',ct='csv',COLUMNS='obsjd,filefracday,field,ccdid,qid,filtercode,imgtypecode,seeing,maglimit,infobits'),timeout=100).text)
m=pd.read_csv('meta.csv');m['mjd']=m.obsjd-2400000.5;m=m[(m.infobits<33554432)];print(len(m),m.filtercode.value_counts().to_dict())
P={'normal':(58200,58480),'dark1':(58920,59455),'bright':(59465,59492),'dark2':(59600,60205),'after':(60450,61000)};S=[]
for f in('zr','zi'):
    for n,(a,b) in P.items():
        q=m[(m.filtercode==f)&m.mjd.between(a,b)&(m.maglimit>(20.3 if n[:4]=='dark' and f=='zr' else 19.6))].sort_values('seeing').head(36 if n[:4]=='dark' else 14);q=q.assign(phase=n);S.append(q);print(f,n,len(q),q.seeing.median())
S=pd.concat(S);os.makedirs('z',exist_ok=True)
def g(r):
    f=str(r.filefracday);fn=f'z/{r.phase}_{r.filtercode}_{f}_{r.field}.fits'
    if not os.path.exists(fn):
        u=f'{B}data/ztf/products/sci/{f[:4]}/{f[4:8]}/{f[8:]}/ztf_{f}_{r.field:06d}_{r.filtercode}_c{r.ccdid:02d}_o_q{r.qid}_sciimg.fits?center={RA},{DE}&size=120arcsec&gzip=false'
        for k in range(5):
         try:
            __import__("time").sleep(.6*k);x=requests.get(u,timeout=60)
            if x.status_code!=200:continue
            if x.content[:6]=='SIMPLE'.encode():open(fn,"wb").write(x.content);break
         except Exception as e:pass
    return os.path.exists(fn)
print(sum(T(2).map(g,S.itertuples())),'of',len(S))
