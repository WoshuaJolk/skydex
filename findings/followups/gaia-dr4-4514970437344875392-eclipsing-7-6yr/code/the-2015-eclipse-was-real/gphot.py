"""Gaia DR4 epoch photometry (G, BP, RP) from the public bulk files"""
import requests,re,duckdb,sys
from quad import quad
B='https://gaia-dr4.eu-1.cdn77-storage.com/'
def keys(p):return re.findall(r'<Key>([^<]+\.parquet)</Key>',requests.get(B,params={'prefix':p,'list-type':'2'},timeout=60).text)
s=sys.argv[1];z=quad(s)
for n in range(12,0,-1):
    k=keys(f'Gaia/gdr4/Photometry/EpochPhotometry/data/region={z[:n]}/')
    if k:break
print(s,len(k),z[:n]);d=duckdb.connect();d.execute('INSTALL httpfs; LOAD httpfs; SET http_timeout=120')
x=d.execute(f"SELECT * FROM read_parquet({['https://cdn.gea.esac.esa.int/'+q for q in k]}) WHERE source_id={s}").fetchdf();x.to_csv(f'g_{sys.argv[2]}.csv',index=False);print(len(x),list(x.columns))
