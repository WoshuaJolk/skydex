# sample.py: star table = GF21 parameters + DR4 epoch-photometry availability + spectral types. Writes stars.parquet
import polars as pl,re,os,io
R='DATA/'; H=os.path.dirname(os.path.abspath(__file__))+'/'
g=pl.scan_parquet(R+'data/catalogs/gf21/gf21_targets.parquet').select('source_id','WDJ_name','Pwd','phot_g_mean_mag','bp_rp','parallax','parallax_error','ra','dec','teff_H','eteff_H','logg_H','elogg_H','mass_H','emass_H','chisq_H','mass_He','teff_He','absG','flag_ext','phot_bp_mean_mag','phot_rp_mean_mag')
s=pl.scan_parquet(R+'gaia_dr4/scatter_all.parquet').select('source_id','n_tr','pair_n','g_med','ruwe','sample','pair_sd_ratio').unique('source_id')
d=g.join(s,on='source_id').filter((pl.col('g_med')<18.5)&(pl.col('Pwd')>=.75)&pl.col('teff_H').is_between(6000,30000)&pl.col('mass_H').is_between(.3,1.35)).collect()
L=[l for l in open(H+'cat/vincent24.tsv',encoding='latin1') if not l.startswith('#') and l.strip()]
h=L[0].rstrip('\n').split('\t'); rows=[[c.strip() for c in l.rstrip('\n').split('\t')] for l in L[3:]]
v=pl.DataFrame({k:[r[i] for r in rows] for i,k in enumerate(h)}).select(source_id=pl.col('GaiaDR3').cast(pl.Int64,strict=False),v24type='SpType',v24comp='comp',**{k:pl.col(k).cast(pl.Float64,strict=False) for k in ['PDA','PDB','PDC','PDQ','PDZ']},v24teff=pl.col('Teff').cast(pl.Float64,strict=False),v24m=pl.col('M').cast(pl.Float64,strict=False),v24et=pl.col('e_Teff').cast(pl.Float64,strict=False),v24em=pl.col('e_M').cast(pl.Float64,strict=False)).drop_nulls('source_id').unique('source_id')
d=d.join(v,on='source_id',how='left')
import json
J=json.load(open(R+'montreal_white_dwarf_database.json')); J=J if isinstance(J,list) else J.get('data',J)
m={}
for x in J:
    q=re.search(r'(\d{12,})',str(x.get('gaiaedr3') or '')); 
    if q: m[int(q.group(1))]=(x.get('spectype'),x.get('wdid'),x.get('wdname'))
print('mwdd with gaia',len(m)); md=pl.DataFrame({'source_id':list(m),'mwdd_type':[str(v[0]) if v[0] else None for v in m.values()],'mwdd_name':[str(v[1] or v[2] or '') for v in m.values()]})
d=d.join(md,on='source_id',how='left'); d.write_parquet(H+'stars.parquet'); print(d.shape); print(d.select(pl.col('v24type').is_not_null().sum().alias('v24'),pl.col('mwdd_type').is_not_null().sum().alias('mwdd'))); print(d['mwdd_type'].value_counts().sort('count',descending=True).head(40).to_dicts()); print(d['v24type'].value_counts())
