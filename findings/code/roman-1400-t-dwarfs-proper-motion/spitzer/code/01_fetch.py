"""Download the four Spitzer files (7.3 GB) and the VIDEO DR5 XMM catalog into the folder RAW: python3 01_fetch.py RAW"""
import sys,os,io,time,subprocess,requests,numpy as np,pandas as pd
from concurrent.futures import ThreadPoolExecutor
RAW=sys.argv[1]; os.makedirs(RAW,exist_ok=True)
B='https://irsa.ipac.caltech.edu/data/SPITZER/DeepDrill/images/xmm/deepdrill_xmm_20may17_'
SIZE=1947168000                                          # bytes, every mosaic
def get(n):
    "resumes after a broken connection"
    f=f'{RAW}/deepdrill_xmm_20may17_{n}.fits'
    for k in range(8):
        if os.path.exists(f) and os.path.getsize(f)==SIZE: return 0
        subprocess.run(['curl','-sSf','--retry','5','-C','-','-o',f,f'{B}{n}.fits']); time.sleep(3)
    return int(os.path.getsize(f)!=SIZE)
def tap(q):
    for k in range(5):
        r=requests.post('https://archive.eso.org/tap_cat/sync',data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q,MAXREC=2000000),timeout=600)
        if r.status_code==200: return pd.read_csv(io.StringIO(r.text))
        time.sleep(5)
    raise RuntimeError(r.text[:300])
cols=['ID','RA2000','DEC2000','J_ALPHA_J2000','J_DELTA_J2000','J_MAG_AUTO','J_MAGERR_APER_2','KS_MAG_AUTO','J_MAG_APER_4','J_MAG_APER_10']+[f'{b}_{x}' for b in('Z','Y','J','H','KS') for x in('MAG_APER_2','CLASS_STAR','FLAGS')]
ed=np.linspace(34.0,37.4,18)
def part(i): return tap(f"select {','.join(cols)} from safcat.VIDEO_CAT_DR5 where FIELDNAME='XMM' and RA2000>={ed[i]:.4f} and RA2000<{ed[i+1]:.4f}")
with ThreadPoolExecutor(4) as p:
    f=[p.submit(get,n) for n in('ch1_mosaic','ch2_mosaic','ch1_mosaic_unc','ch2_mosaic_unc')]; d=pd.concat([x for x in p.map(part,range(17)) if len(x)])
    assert all(x.result()==0 for x in f)
for c in d: d[c]=pd.to_numeric(d[c],errors='coerce')
d.dropna(subset=['RA2000']).drop_duplicates('ID').reset_index(drop=True).to_pickle(f'{RAW}/video.pkl'); print(len(d),'VIDEO sources')
