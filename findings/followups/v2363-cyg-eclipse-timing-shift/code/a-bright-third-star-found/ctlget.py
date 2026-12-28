import pandas as pd,subprocess,os
from concurrent.futures import ThreadPoolExecutor
import ep
d=pd.read_csv('ctl.csv',dtype={'source_id':str});os.makedirs('ca',exist_ok=True);I=list(d.source_id[:40])
def f(s):
    for _ in range(2):
        subprocess.run(['curl','-s','-m','50','-o',f'ca/{s}.csv',f'https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+{s}&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD'])
        if os.path.exists(f'ca/{s}.csv') and open(f'ca/{s}.csv',errors='ignore').read(11)=='solution_id':break
    return ep.get(s)
with ThreadPoolExecutor(10) as p:
    for r in p.map(f,I):print(*r,end=' ; ')
