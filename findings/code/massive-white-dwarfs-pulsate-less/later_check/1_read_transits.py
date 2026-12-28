"""Later check, step 1: collect the raw DR4 transits (every column as ESA delivers it).
Own choices: visits = runs of transits with gaps < 0.35 d; strength = maximum-likelihood extra Gaussian scatter sigma around free visit means, noise = quoted errors * k(G)
(k from stars far from the strip, per G), with a 3 percent wide outlier term (step 2). No trimming, no code shared with methods 1 to 3."""
import glob,sys,numpy as np,pandas as pd,pyarrow.parquet as pq,pyarrow as pa,pyarrow.compute as pc,polars as pl
R='DATA/'; H=R
g=pl.read_parquet(R+'data/catalogs/gf21/gf21_targets.parquet').filter((pl.col('phot_g_mean_mag')<18.6)&(pl.col('Pwd')>.75)&pl.col('teff_H').is_between(6500,24000)&pl.col('mass_H').is_between(.4,1.35))
ids=pa.array(g['source_id'].to_list(),pa.int64()); print('wanted',len(ids))
out=[]; got=set()
C=['source_id','transit_id','g_n_obs','g_obs_time','g_mag','g_flux_over_error','transit_proc_flags','phot_ccd_proc_flags']
for s in ('A','B','Cfaint'):
    for f in sorted(glob.glob(R+f'data/dr4/epoch_{s}/part-*.parquet')):
        t=pq.read_table(f,columns=C); t=t.filter(pc.is_in(t['source_id'],value_set=ids))
        if not t.num_rows: continue
        fl=t['phot_ccd_proc_flags'].combine_chunks().flatten().to_numpy(zero_copy_only=False).astype(np.int64).reshape(-1,12)[:,1:10]
        d=t.drop(['phot_ccd_proc_flags']).to_pandas()
        ok=np.isfinite(d.g_mag)&(d.g_n_obs>=6)&((d.transit_proc_flags.values&0xF800)==0)&(((fl&0x110)!=0).sum(1)==0)&(d.g_flux_over_error>5)   # stricter than methods 1 to 3: at least 6 of 9 CCDs
        d=d[ok]; new=~d.source_id.isin(got); d=d[new]; got|=set(d.source_id.unique())
        out.append(d[['source_id','g_obs_time','g_mag','g_flux_over_error','g_n_obs']].astype({'g_mag':'f4','g_flux_over_error':'f4','g_n_obs':'i1'}))
x=pd.concat(out).drop_duplicates(['source_id','g_obs_time']).sort_values(['source_id','g_obs_time']); print('stars',x.source_id.nunique(),'transits',len(x)); x.to_parquet(H+'tmp/raw.parquet')
