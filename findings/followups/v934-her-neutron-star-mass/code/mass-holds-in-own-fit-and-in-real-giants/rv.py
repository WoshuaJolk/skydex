"""Gaia DR4 single-visit radial velocities of the target -> rv.csv"""
import requests,re,duckdb
from quad import quad
from ep import keys
import sys
def get(s):
    z=quad(s)
    for n in range(10,0,-1):
        k=keys(f'Gaia/gdr4/Spectroscopy/RvsEpochParametersSingle/data/region={z[:n]}/')
        if k:break
    d=duckdb.connect();d.execute('INSTALL httpfs; LOAD httpfs; SET http_timeout=60')
    x=d.execute(f"SELECT source_id,transit_id,obs_time_rv,radial_velocity,radial_velocity_error,radial_velocity_mc_error,rv_validity_flag,grvs_mag,vbroad FROM read_parquet({['https://cdn.gea.esac.esa.int/'+q for q in k]}) WHERE source_id={s} ORDER BY obs_time_rv").fetchdf();x.to_csv(f'rv_{s}.csv',index=False);return s,len(x)
def safe(s):
    try:return get(s)
    except Exception as e:return s,repr(e)[:60]
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(5) as t:
        for r in t.map(lambda s:safe(int(s)),sys.argv[1:]):print(*r,flush=True)
