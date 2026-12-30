# Gaia brightness measurements of the passing stars, four at a time
import requests,os,time,subprocess
from judge import run
from concurrent.futures import ThreadPoolExecutor
I=[x['id'] for a in(('z.json','tic.json'),('zK.json','ticK.json')) for x in run(*a) if x['good']]; I=[i for i in I if not os.path.exists(f'ep/{i}.csv')]
def go(i):
    e=''
    for k in range(4):
        try:
            r=requests.get('https://gea.esac.esa.int/data-server/data',params={'FORMAT':'csv','RELEASE':'Gaia DR4','DATA_STRUCTURE':'DATAMODEL_STANDARD','RETRIEVAL_TYPE':'EPOCH_PHOTOMETRY','ID':'Gaia DR4 '+i},timeout=120)
            if r.text.startswith('solution_id'): open(f'ep/{i}.csv','w').write(r.text); return ''
            e=str(r.status_code)+r.text[:80]
        except Exception as x: e=repr(x)[:80]
        time.sleep(8)
    print(i,e,flush=True); return e
if __name__=='__main__':
    print(len(I),flush=True)
    with ThreadPoolExecutor(4) as p: print('failed',sum(bool(x) for x in p.map(go,I)))
