import csv,requests,collections
from concurrent.futures import ThreadPoolExecutor
def go(r):
    q=f"SELECT instrument_name,dp_id,t_min,snr,obs_release_date,target_name,proposal_id FROM ivoa.ObsCore WHERE dataproduct_type='spectrum' AND INTERSECTS(s_region,CIRCLE('',{r['ra']},{r['dec']},0.004))=1 ORDER BY t_min"
    for _ in range(3):
        try: x=requests.get('https://archive.eso.org/tap_obs/sync',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q),timeout=50).text; break
        except Exception as e: x=''
    open(f"sp/{r['source_id']}.csv",'w').write(x); L=list(csv.DictReader(x.splitlines())); return r['source_id'],r['phot_g_mean_mag'],r['ra'],r['dec'],dict(collections.Counter(l['instrument_name'] for l in L)),sorted({l['target_name'] for l in L})
with ThreadPoolExecutor(5) as t:
    for z in t.map(go,csv.DictReader(open('src.csv'))): print(*z)
