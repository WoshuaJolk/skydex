"""Download programme 1009 single-exposure catalogues into cache/."""
from pathlib import Path
import concurrent.futures as cf
import urllib3
from urllib3.util import Retry

URL = 'https://stpubdata.s3.us-east-1.amazonaws.com/roman/public/1009/'
bands = 'f087 f146 f184 f158 f129 f106 f062 f213'.split()
pair = [(1,8),(2,9),(10,4),(11,5),(12,6),(13,1),(14,2),(15,3),(18,11)]
extra = [(2,12),(4,2),(15,17),(14,16),(6,7),(13,15),(16,18),(6,9),(15,11),(17,11),(14,3),(7,8),(10,11)]
def stem(b,v,d,e):
    return f'r01009020{19+bands.index(b)}001{v:03}001_{e:04}_wfi{d:02}_{b}'
def jobs(fields):
    return [(b,v,d,e) for v,d in fields for b in bands for e in range(1,5)]
http = urllib3.PoolManager(maxsize=6, timeout=35, retries=Retry(total=3,backoff_factor=0.7,status_forcelist=[429,502,503,504]))
def get(j):
    name=stem(*j)+'_cat.parquet'
    f=Path('cache',name)
    if f.exists(): return
    r=http.request('GET', URL+'L4/'+name)
    if r.status != 200 or r.data[-4:]!=b'PAR1': raise ValueError((name,r.status))
    f.write_bytes(r.data)
if __name__=='__main__':
    Path('cache').mkdir(exist_ok=True)
    with cf.ThreadPoolExecutor(5) as pool:
        js=jobs(pair+extra)
        for i,job in enumerate(cf.as_completed([pool.submit(get,j) for j in js]),1):
            if job.exception(): print(job.exception(),flush=True)
            if i%100==0: print(i,len(js),flush=True)
