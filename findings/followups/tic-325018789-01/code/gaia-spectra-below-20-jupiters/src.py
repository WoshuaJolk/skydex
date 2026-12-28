"""DR4 source rows; if a DR3 number is gone, the star nearest to the same place"""
import pandas as pd,duckdb,subprocess,yaml,json
from ep import keys
from quad import quad
from concurrent.futures import ThreadPoolExecutor
x=pd.read_csv('dh.csv',dtype={'id':str});x=x[~x.fu]
def one(q):
    t=subprocess.run(['git','-C','../repo','show','origin/main:findings/%s.md'%q['name']],capture_output=True,text=True).stdout;c=yaml.safe_load(t.split('\n---')[0].strip('-\n'))['coords'];ra,de=c['ra_deg'],c['dec_deg']
    for _ in range(3):
        try:
            z=quad(q['id'])
            for n in range(12,0,-1):
                k=keys(f'Gaia/gdr4/GaiaSource/data/region={z[:n]}/')
                if k:break
            if not k:continue
            d=duckdb.connect();d.execute("INSTALL httpfs; LOAD httpfs; SET http_timeout=60; SET threads=2");u=['https://cdn.gea.esac.esa.int/'+a for a in k]
            r=d.execute(f"SELECT source_id,ra,dec,phot_g_mean_mag g,teff,logg,ruwe,parallax,grvs_mag FROM read_parquet({u}) WHERE dec between {de-.002} and {de+.002} and ra between {ra-.01} and {ra+.01}").fetchdf()
            r['d']=(((r.ra-ra)*__import__('math').cos(de/57.3))**2+(r.dec-de)**2)**.5*3600;r=r[r.d<3].sort_values('g');m=r[r.source_id.astype(str)==q['id']];w=(m if len(m) else r);b=w.iloc[0];i=str(int(w.source_id.iloc[0]))
            return dict(name=q['name'],old=q['id'],id=i,same=len(m)>0,near=len(r),**{a:round(float(b[a]),3) for a in('g','teff','logg','ruwe','parallax','grvs_mag')},P=q['P'],T0=q['T0'])
        except Exception as e:err=repr(e)[:80]
    return dict(name=q['name'],old=q['id'],id=q['id'],err=err)
if __name__=='__main__':
    with ThreadPoolExecutor(8) as t:r=pd.DataFrame(list(t.map(one,x.to_dict('records'))))
    r.to_csv('src.csv',index=False);print(r.to_string())
