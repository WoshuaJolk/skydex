# CORALIE zero point 2004-06 -> 2016-20 from other stars: header speeds only (first 60 kB of each file)
import csv,io,sys,json,re,requests,numpy as np
from concurrent.futures import ThreadPoolExecutor
def tap(q): return list(csv.DictReader(io.StringIO(requests.post('https://archive.eso.org/tap_obs/sync',data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q),timeout=100).text)))
S=requests.Session(); S.mount('https://',requests.adapters.HTTPAdapter(pool_maxsize=20))
def head(d):
    for _ in range(3):
        try:
            b=S.get('https://dataportal.eso.org/dataPortal/file/'+d,headers={'Range':'bytes=0-115199'},timeout=40,stream=True).raw.read(115200,decode_content=True); break
        except Exception: b=b''
    H={}
    for i in range(0,len(b),80):
        c=b[i:i+80].decode('latin1')
        if c.startswith('END'): break
        m=re.match(r"(?:HIERARCH )?(.+?)\s*=\s*('?[^'/]*'?)",c)
        if m: H[m[1].strip()]=m[2].strip(" '")
    return H
if __name__=='__main__':
    H=head(sys.argv[1]); print(len(H)); [print(k,H[k]) for k in H if 'QC' in k or k in('SNR','MJD-OBS','INSTRUME','EXPTIME','PROCSOFT') or 'TEMP' in k or 'DATE' in k]
