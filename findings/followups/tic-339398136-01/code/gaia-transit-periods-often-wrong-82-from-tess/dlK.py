import json,requests,os
from concurrent.futures import ThreadPoolExecutor
U=sorted({u for r in json.load(open('ticK.json')) for u in r['files']}); S=requests.Session(); S.mount('https://',requests.adapters.HTTPAdapter(pool_maxsize=24))
def go(u):
    f='lc/'+u.split('/')[-1]
    if os.path.exists(f): return 0
    for _ in range(3):
        try:
            r=S.get('https://mast.stsci.edu/api/v0.1/Download/file',params={'uri':u},timeout=60)
            if r.status_code==200: open(f+'.part','wb').write(r.content); os.rename(f+'.part',f); return 0
        except Exception: pass
    return 1
with ThreadPoolExecutor(20) as p: print(len(U),'failed',sum(p.map(go,U)))
