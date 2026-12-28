"""TESS light curves of TIC 240881302 from MAST (SPOC, TESS-SPOC, QLP)"""
import requests,json,os
from concurrent.futures import ThreadPoolExecutor
def q(svc,p):return requests.post('https://mast.stsci.edu/api/v0/invoke',data={'request':json.dumps(dict(service=svc,params=p,format='json',pagesize=500))},timeout=60).json()['data']
o=q('Mast.Caom.Filtered',dict(columns='obsid,obs_id,provenance_name,sequence_number,t_exptime,target_name',filters=[dict(paramName='target_name',values=['240881302']),dict(paramName='dataproduct_type',values=['timeseries'])]))
for r in o:print(r['provenance_name'],r['sequence_number'],r['t_exptime'],r['obs_id'])
ps=q('Mast.Caom.Products',dict(obsid=','.join(str(r['obsid']) for r in o)));L=[p for p in ps if p['productFilename'].endswith(('_lc.fits','_llc.fits'))]
def g(p):
    f='t/'+p['productFilename']
    if not os.path.exists(f):open(f,'wb').write(requests.get('https://mast.stsci.edu/api/v0.1/Download/file',params=dict(uri=p['dataURI']),timeout=90).content)
    return f,os.path.getsize(f)
with ThreadPoolExecutor(6) as t:
    for x in t.map(g,L):print(*x)
