import json,requests,os,csv
from concurrent.futures import ThreadPoolExecutor
R=sorted(csv.DictReader(open('alias2.csv')),key=lambda r:float(r['dchi2']))[:16]; N=[r['planet'] for r in R]+['TOI-7070.01']
from load import cat
C={c['object_name']:c for c in cat()}; D=json.load(open('obsall.json')); by={C[n]['tic']:d for n,d in D.items()}; U=set()
for n in N:
    d=by[C[n]['tic']]; s1={x['sequence_number'] for x in d if x['provenance_name']=='SPOC' and x['t_exptime']==120}
    for x in d:
        if x['dataURL'] and ((x['provenance_name']=='SPOC' and x['t_exptime']==120) or (x['provenance_name']=='TESS-SPOC' and x['sequence_number'] not in s1 and x['sequence_number']<1000)) and x['dataURL'].endswith('lc.fits'): U.add(x['dataURL'])
open('n3.txt','w').write('\n'.join(N)); print(len(U)); S=requests.Session(); S.mount('https://',requests.adapters.HTTPAdapter(pool_maxsize=16))
def go(u):
    f='sp/'+u.split('/')[-1]
    if os.path.exists(f): return 0
    for _ in range(3):
        try:
            r=S.get('https://mast.stsci.edu/api/v0.1/Download/file',params={'uri':u},timeout=40)
            if r.status_code==200: open(f+'.part','wb').write(r.content); os.rename(f+'.part',f); return 0
        except Exception: pass
    return 1
with ThreadPoolExecutor(14) as p: print('failed',sum(p.map(go,sorted(U))))
