# header speeds of CORALIE and HARPS spectra found by eso.py
import csv,re,requests
from concurrent.futures import ThreadPoolExecutor
L=[]
for i in('4879850208590379904','5038817840251308288','2586715870164766464','2359289449102200192'):
    L+=[(i,r) for r in csv.DictReader(open(f'sp/{i}.csv')) if r['instrument_name'] in('CORALIE','HARPS')]
def go(a):
    i,r=a
    try: b=requests.get('https://dataportal.eso.org/dataPortal/file/'+r['dp_id'],headers={'Range':'bytes=0-180000'},timeout=60).content.decode('latin1')
    except Exception as e: return i,r,{}
    c={}
    for k in('ESO QC CCF RV ','ESO QC CCF RV ERROR','ESO DRS CCF RVC','ASSON1','ESO QC BJD','PROCSOFT'):
        m=re.search(re.escape(k)+r'\s*=\s*([^/]{1,60})',b); c[k.strip()]=m[1].strip() if m else ''
    return i,r,c
with ThreadPoolExecutor(6) as t:
    for i,r,c in t.map(go,L): print(i,r['instrument_name'],r['t_min'][:13],r['snr'],r['target_name'],r['obs_release_date'][:10],c,r['dp_id'])
