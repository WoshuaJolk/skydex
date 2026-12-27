# raw Gaia DR4 transits -> same-visit pairs for the sample. Own code, raw columns only.
import duckdb,numpy as np,pandas as pd,glob
R='DATA/data/dr4/'
v=pd.read_csv('dl/vincent.tsv',sep='\t',comment='#',skip_blank_lines=True,dtype=str)
v.columns=[c.strip() for c in v.columns]; v=v[v.GaiaDR3.str.strip().str.fullmatch(r'\d+')]
v['dr3']=v.GaiaDR3.astype('int64')
for c in ['PDA','Teff','logg','M','e_Teff','e_M']: v[c]=pd.to_numeric(v[c].str.strip(),errors='coerce')
v=v[['dr3','SpType','PDA','Teff','logg','M','e_Teff','e_M']]; print('vincent',len(v),v.dr3.nunique())
s=pd.concat([pd.read_parquet(R+f'sample_{x}.parquet').assign(smp=x) for x in 'BA'])
s=s[s.source_id.notna()&s.dr3_source_id.notna()]
print('null-id check',s.source_id.dtype,s.dr3_source_id.dtype)
s['source_id']=s.source_id.astype('int64');s['dr3']=s.dr3_source_id.astype('int64')
s=s.drop_duplicates('dr3').drop_duplicates('source_id',keep=False)
s=s[s.g3<18.5]; print('GF21 G<18.5 (Pwd>0.75)',len(s))
m=s.merge(v,on='dr3',how='left',validate='1:1'); print('in Vincent',m.PDA.notna().sum(),' PDA>=0.9',(m.PDA>=0.9).sum(),' finite H teff,mass',((m.PDA>=0.9)&m.teff_H.notna()&m.mass_H.notna()).sum())
m=m[(m.PDA>=0.9)&m.teff_H.notna()&m.mass_H.notna()]
g=pd.read_parquet('DATA/data/catalogs/gf21/gf21_targets.parquet',columns=None)
print(list(g.columns)[:60])
m.to_parquet('tmp/sample.parquet')
c=duckdb.connect();c.execute('set threads=2');c.register('w',m[['source_id']])
q=[]
for e in ['A','B']:
    q.append(c.sql(f"select e.source_id,transit_id,g_obs_time t,g_mag,g_flux,g_flux_error,g_n_obs,transit_acq_flags aq,transit_proc_flags pr,phot_ccd_proc_flags cf from read_parquet('{R}epoch_{e}/part-*.parquet') e join w using(source_id)").df())
t=pd.concat(q).drop_duplicates(['source_id','transit_id']); print('transits',len(t),'stars',t.source_id.nunique())
t.to_pickle('tmp/transits.pkl')
for k in ['aq','pr','g_n_obs']: print(k,t[k].value_counts(dropna=False).head(12).to_dict())
print(t[['g_flux','g_flux_error','g_mag','t']].describe()); print(t[['g_flux','t','g_mag']].isna().sum()); print(t.cf.iloc[0])
