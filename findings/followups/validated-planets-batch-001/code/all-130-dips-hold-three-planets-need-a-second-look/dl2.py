import json,requests,os
from concurrent.futures import ThreadPoolExecutor
D=json.load(open('obsall.json')); U={}
for n,d in D.items():
    for x in d:
        if x['provenance_name']=='QLP' and x['dataURL']: U[x['dataURL']]=x['obs_id']
print(len(U)); S=requests.Session(); S.mount('https://',requests.adapters.HTTPAdapter(pool_maxsize=16))
def go(u):
    f='lc/'+u.split('/')[-1]
    if os.path.exists(f): return 0
    for _ in range(3):
        try:
            r=S.get('https://mast.stsci.edu/api/v0.1/Download/file',params={'uri':u},timeout=40)
            if r.status_code==200: open(f+'.part','wb').write(r.content); os.rename(f+'.part',f); return 0
        except Exception: pass
    return 1
with ThreadPoolExecutor(14) as p: print('failed',sum(p.map(go,U)))
