"""Post-selection sensitivity check, compare the original Gaia search pool at similar G and sampling."""
from pathlib import Path
import numpy as np,pandas as pd
import sys
if len(sys.argv)!=3:
    raise SystemExit("Usage: python3 compare_sample.py input-directory new-table.csv")
folder,dest=map(Path,sys.argv[1:])
code=Path(__file__).resolve().parent
tar=pd.read_csv(code/'gaia_epochs.csv')
sid=int(tar.source_id.iloc[0])
target_median=tar.g_flux.median()
assert (tar.g_n_obs>=5).all()
L=[]
for f in sorted(folder.glob('*.parquet')):
    v=pd.read_parquet(f,columns=['source_id','g_flux','g_n_obs','g_flux_error','transit_id'])
    v=v[v.g_flux.gt(0)&np.isfinite(v.g_flux)&(v.g_n_obs>=5)]
    med=v.groupby('source_id').g_flux.transform('median')
    v=v[(2.5*np.log10(med/target_median)).abs()<=.25]
    L.append(v)
b=pd.concat(L,ignore_index=True)
print('input',len(b),b.source_id.nunique(),'duplicated',b.duplicated(['source_id','transit_id']).sum())
b=b.drop_duplicates(['source_id','transit_id']).copy()
b['level']=b.g_flux/b.groupby('source_id').g_flux.transform('median')
b['low']=b.level<.90
b['bright']=b.level>1.10
b['err']=b.g_flux_error/b.g_flux
s=b.groupby('source_id').agg(n=('level','size'),lo=('low','sum'),hi=('bright','sum'),flux=('g_flux','median'),minimum=('level','min'),maximum=('level','max'),err=('err','median'))
s['magdiff']=2.5*np.log10(s.flux/target_median)
s=s[s.magdiff.abs()<=.25]
print('target',s.loc[sid].to_dict())
assert int(s.loc[sid,'lo'])==7 and int(s.loc[sid,'n'])==151
for test in [s.n.between(121,181),s.n.between(136,166),s.n.between(121,181)&(s.magdiff.abs()<=.1),s.n.between(121,181)&(s.err/s.loc[sid,'err']).between(.8,1.2)]:
    f=s[test].drop(sid)
    print('other stars',len(f),'lo>=7',sum(f.lo>=7),'min <= target',sum(f.minimum<=s.loc[sid,'minimum']),'both',sum((f.lo>=7)&(f.minimum<=s.loc[sid,'minimum'])),'lo>=7 and no more hi than target',sum((f.lo>=7)&(f.hi<=s.loc[sid,'hi'])))
s[s.n.between(121,181)].to_csv(dest)
