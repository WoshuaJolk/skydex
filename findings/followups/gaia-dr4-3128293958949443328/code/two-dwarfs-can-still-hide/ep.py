"""Gaia DR4 visits (G, BP, RP) of a list of stars from the bulk files"""
import requests,re,duckdb,sys
from quad import quad
from concurrent.futures import ThreadPoolExecutor
B='https://gaia-dr4.eu-1.cdn77-storage.com/'
def keys(p):
    for _ in range(4):
        x=requests.get(B,params={"prefix":p,"list-type":"2"},timeout=60).text;k=re.findall(r"<Key>([^<]+\.parquet)</Key>",x)
        if k:return k
    return []
def get(s):
    try:
        z=quad(s)
        for n in range(6,2,-1):
            k=keys(f'Gaia/gdr4/Photometry/EpochPhotometry/data/region={z[:n]}/')
            if k:break
        d=duckdb.connect();d.execute('INSTALL httpfs; LOAD httpfs; SET http_timeout=60; SET threads=4')
        x=d.execute(f"SELECT source_id,g_obs_time+55197.0 mjd,g_n_obs,g_flux,g_flux_error,bp_flux,bp_flux_error,rp_flux,rp_flux_error,transit_proc_flags FROM read_parquet({['https://cdn.gea.esac.esa.int/'+q for q in k]}) WHERE source_id={s} ORDER BY mjd").fetchdf();x.to_csv(f'ep/{s}.csv',index=False);return s,len(x)
    except Exception as e:return s,repr(e)[:100]
if __name__=='__main__':
    with ThreadPoolExecutor(5) as t:
        for r in t.map(get,sys.argv[1:]):print(*r,flush=True)
