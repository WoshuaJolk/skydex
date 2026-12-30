import json,requests,os
from concurrent.futures import ThreadPoolExecutor
R=json.load(open('v.json')); U=[(n,l.split(',')) for n,t in R.items() for l in t.strip().split('\n')[1:] if 'pbcor.tt0.subim.fits' in l and 'rms' not in l and '.ql.' in l]
def go(a):
    n,l=a; u=l[3]; f='im/'+n+'_'+u.split('/')[-1][:8]+'.fits'
    if os.path.exists(f): return f,l[2],0
    for _ in range(3):
        try:
            with requests.get('https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/raven/files/'+u,stream=True,timeout=60) as r:
                if r.status_code!=200: e=r.status_code; continue
                with open(f+'.part','wb') as o: [o.write(c) for c in r.iter_content(1<<20)]
            os.rename(f+'.part',f); return f,l[2],0
        except Exception as x: e=repr(x)[:80]
    return f,l[2],e
with ThreadPoolExecutor(8) as p:
    for x in p.map(go,U): print(*x,flush=True)
