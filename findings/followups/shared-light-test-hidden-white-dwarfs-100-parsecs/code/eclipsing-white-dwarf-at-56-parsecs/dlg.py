import requests,re,os,time,io,zipfile
from concurrent.futures import ThreadPoolExecutor
L=re.findall(r'^(\d{17,19}) ',open('entry.txt').read(),re.M)
def go(a):
    k,s=a; f=f'ep/{k}.{s}'
    if os.path.exists(f): return 0
    for _ in range(4):
        try:
            r=requests.get('https://gea.esac.esa.int/data-server/data',params={'FORMAT':'csv','RELEASE':'Gaia DR4','DATA_STRUCTURE':'DATAMODEL_STANDARD','RETRIEVAL_TYPE':k,'ID':'Gaia DR4 '+s},timeout=120)
            if r.text.startswith(('solution_id','source_id')): open(f,'w').write(r.text); return 0
            e=r.text[:80]
        except Exception as x: e=repr(x)[:80]
        time.sleep(6)
    print(a,e,flush=True); return 1
with ThreadPoolExecutor(4) as p: print('failed',sum(p.map(go,[(k,s) for k in('EPOCH_PARAMETERS_RVS_SINGLE','EPOCH_ASTROMETRY','EPOCH_PHOTOMETRY') for s in L])))
