import json,requests,os,time
from concurrent.futures import ThreadPoolExecutor
T=json.load(open('targets.json')); J=[(t['gaia'],k) for k in('EPOCH_SPECTRUM_RVS','EPOCH_PARAMETERS_RVS_SINGLE') for t in T]
def go(a):
    f=f'sp/{a[0]}_{a[1]}'
    if os.path.exists(f): return ''
    for _ in range(4):
        try:
            r=requests.get('https://gea.esac.esa.int/data-server/data',params={'FORMAT':'csv','RELEASE':'Gaia DR4','DATA_STRUCTURE':'DATAMODEL_STANDARD','RETRIEVAL_TYPE':a[1],'ID':'Gaia DR4 '+a[0]},timeout=120); e=str(r.status_code)+r.text[:60]
            if r.content[:2]==b'PK' or r.text.startswith(('solution_id','source_id')): open(f,'wb').write(r.content); return ''
        except Exception as x: e=repr(x)[:60]
        time.sleep(6)
    print(a,e,flush=True); return e
with ThreadPoolExecutor(4) as p: print('failed',sum(bool(x) for x in p.map(go,J)),flush=True)
