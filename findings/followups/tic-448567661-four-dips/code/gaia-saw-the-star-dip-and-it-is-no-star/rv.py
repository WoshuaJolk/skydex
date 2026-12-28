"""Gaia DR4 single-visit radial velocities of the target -> rv.csv"""
import requests,re,duckdb
from quad import quad
from ep import keys
s=5846221006993914240;z=quad(s);k=[]
for n in range(10,-1,-1):
    k=keys(f'Gaia/gdr4/Spectroscopy/RvsEpochParametersSingle/data/region={z[:n]}/' if n else 'Gaia/gdr4/Spectroscopy/RvsEpochParametersSingle/')
    if k:break
print(n,len(k),k[:3]);d=duckdb.connect();d.execute('INSTALL httpfs; LOAD httpfs; SET http_timeout=60')
x=d.execute(f"SELECT * FROM read_parquet({['https://cdn.gea.esac.esa.int/'+q for q in k]}) WHERE source_id={s}").fetchdf();print(x.T.head(60).to_string()[:5000]);x.to_csv('rv.csv',index=False);print(len(x))
