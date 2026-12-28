"""ZTF image cutouts (120 arcsec), the deepest image per night and colour. python3 zall.py name ra dec"""
import os,sys,time,requests,pandas as pd
from concurrent.futures import ThreadPoolExecutor as T
n,RA,DE=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]);LIM=float(sys.argv[4]);B='https://irsa.ipac.caltech.edu/ibe/';mf=f'meta_{n}.csv'
if not os.path.exists(mf):open(mf,'w').write(requests.get(B+'search/ztf/products/sci',params=dict(POS=f'{RA},{DE}',ct='csv',COLUMNS='obsjd,filefracday,field,ccdid,qid,filtercode,imgtypecode,seeing,maglimit,infobits'),timeout=100).text)
m=pd.read_csv(mf);m['mjd']=m.obsjd-2400000.5;m=m[(m.infobits<33554432)&(m.maglimit>LIM)];m['n']=m.mjd.astype(int);S=m.sort_values('maglimit').groupby(['filtercode','n']).tail(1).sort_values('filtercode',ascending=False);print(n,S.groupby('filtercode').size().to_dict(),flush=True);os.makedirs('z_'+n,exist_ok=True)
def get(r):
    f=str(r.filefracday);fn=f'z_{n}/x_{r.filtercode}_{f}_{r.field}.fits'
    if os.path.exists(fn):return 1
    u=f'{B}data/ztf/products/sci/{f[:4]}/{f[4:8]}/{f[8:]}/ztf_{f}_{r.field:06d}_{r.filtercode}_c{r.ccdid:02d}_o_q{r.qid}_sciimg.fits?center={RA},{DE}&size=120arcsec&gzip=false'
    for k in range(5):
        try:
            time.sleep(.7*k);x=requests.get(u,timeout=15)
            if x.status_code==200 and x.content[:6]==b'SIMPLE':open(fn,'wb').write(x.content);return 1
            else:print(x.status_code,u[60:130],flush=True)
        except Exception as e:print(repr(e)[:90],flush=True)
    return 0
print(n,sum(T(2).map(get,S.itertuples())),'of',len(S),flush=True)
