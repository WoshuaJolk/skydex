"""Raw light curves -> stars.csv. Needs the raw data (public, not attached):
  data/gaia.parquet          source_id, t (days since 2010.0), g: clean Gaia DR4 G visits (three or more CCDs, no rejection flag)
  data/ztf/<source_id>.json.gz   ZTF DR light curves from https://db.ztf.snad.space/api/v3/data/latest/circle/full/json (2 arcsec; 1.5 arcsec in the second draw)
Reads the list of stars from stars.csv, writes stars_new.csv.  uv run --with numpy,pandas,pyarrow python run_all.py"""
import json,gzip,os,numpy as np,pandas as pd
from measure import *
KEEP=['source_id','sample','G','period_d','period_error_d','period_class','size_class','steady_star']
def ztf(s):
    p=f'data/ztf/{s}.json.gz'
    if not os.path.exists(p): return None
    return nights([(v['meta']['filter'][1],[x['mjd']-55197. for x in v['lc']],[x['mag'] for x in v['lc']]) for v in json.loads(gzip.open(p).read()).values() if v['meta']['filter'] in ('zg','zr') and v['lc']]) or None
if __name__=='__main__':
    rng=np.random.default_rng(1228); S=pd.read_csv('stars.csv')[KEEP]; G=dict(tuple(pd.read_parquet('data/gaia.parquet').groupby('source_id'))); R=[]
    for r in S.itertuples(index=False):
        q=G[r.source_id]; f=gaia_wave(q.t,q.g,r.period_d); d=dict(r._asdict(),half_size_mmag=round(f['A']*1e3,2),last_gaia_visit=round(f['end'],2)); z=ztf(r.source_id); o={'star':shares(f,z) if z else {}}
        if r.steady_star>0:
            # the added wave: size, phase and period moved by their errors, so that the loss from an inexact listed period is counted
            p=ztf(r.steady_star); da,db=rng.multivariate_normal([0,0],f['cov']); true=dict(f,P=max(r.period_d+rng.normal(0,r.period_error_d),100.),a=f['a']+da,b=f['b']+db); o['steady']=shares(f,p) if p else {}; o['added']=shares(f,p,true) if p else {}
        for n,x in o.items():
            for w in 'abc':
                v=both(x,w)
                if v: d[f'{n}_{w}_xx'],d[f'{n}_{w}_xy']=np.round(v,4)
                if n=='star':
                    for b in 'gr':
                        if (w,b) in x: d[f'{n}_{w}_{b}']=round(x[w,b][1]/x[w,b][0],3)
        R.append(d)
    c=KEEP+['half_size_mmag','last_gaia_visit']+[f'{n}_{w}_{q}' for n in ('star','steady','added') for w in 'abc' for q in ('xx','xy')]+[f'star_{w}_{b}' for w in 'abc' for b in 'gr']; pd.DataFrame(R).reindex(columns=c).to_csv('stars_new.csv',index=False); print(len(R),'stars')
