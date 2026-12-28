import duckdb,sys
from quad import quad
from ep import keys
s=3652999431915754112
z=quad(s)
for tab in('Spectroscopy/RvsEpochParametersDouble','Spectroscopy/RvsTransitDescription'):
    for n in range(10,-1,-1):
        k=keys(f'Gaia/gdr4/{tab}/data/region={z[:n]}/')
        if k:break
    print(tab,n,len(k),k[:2])
    d=duckdb.connect();d.execute('INSTALL httpfs; LOAD httpfs; SET http_timeout=60')
    if len(k)<40:
        x=d.execute(f"SELECT * FROM read_parquet({['https://cdn.gea.esac.esa.int/'+q for q in k]}) WHERE source_id={s}").fetchdf();print(len(x),list(x.columns));x.to_csv(tab.split('/')[1]+'.csv',index=False)
