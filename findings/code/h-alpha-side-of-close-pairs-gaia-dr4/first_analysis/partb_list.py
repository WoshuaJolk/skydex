"""Part B targets: emission-line stars (G<13) with a close pair in Marquart 2026.  -> dl/partb.csv
blue:  BP-RP < 1.7 and H-alpha pseudo-width < -0.05 nm (normal stars of these colours have absorption or nothing)
red:   BP-RP >= 1.7 and pseudo-width below -0.5 nm AND 0.15 nm below the 5% point of all emission-flagged stars of the same colour (0.1 mag bins): titanium-oxide bands make a false peak in normal red stars"""
import duckdb,pandas as pd,numpy as np
c=duckdb.connect(); c.execute("SET memory_limit='600MB'; SET threads=1")
a=c.sql("select source_id,ew_espels_halpha ew,ew_espels_halpha_uncertainty eew,bp_rp from read_csv('dl/ha13_weak.csv',types={'source_id':'BIGINT'}) union select source_id,ew_espels_halpha,ew_espels_halpha_uncertainty,bp_rp from read_csv('dl/ha13_hot.csv',types={'source_id':'BIGINT'})").df()
a=a.drop_duplicates('source_id'); a['cb']=np.round(a.bp_rp,1); q=a[a.ew<-.3].groupby('cb').ew.quantile(.05); a['cut']=a.cb.map(q)-.15
s=a[((a.bp_rp<1.7)&(a.ew<-.05)&(a.ew/a.eew<-3))|((a.bp_rp>=1.7)&(a.ew<-.5)&(a.ew<a.cut))]; c.register('s',s)
d=c.sql("select p.source_id::varchar source_id,p.g,p.ruwe,p.bp_rp,p.rho,p.pa,p.dra,p.ddec,p.mu_ra,p.mu_dec,p.f,p.e_dra,p.e_ddec,p.e_rho,p.e_pa,p.e_f,p.q,p.cls,p.flag,p.warn,p.tref,p.n_tr,p.parallax,p.nss_type,p.nss_period,p.ra,p.dec,s.ew,s.eew from 'dl/pairs/gaia_pairs.parquet' p join s using(source_id) where p.cls in ('pair','near_floor') order by p.source_id").df()
print(len(a),len(s),len(d)); print(d.groupby([d.bp_rp<1.7,d.ew<-.3,d.cls]).size()); print(d.warn.value_counts()); d.to_csv('dl/partb.csv',index=False)
import os; print('already on disk',sum(os.path.exists(f'dl/xp/{i}.parquet') for i in d.source_id))
print(d[['g','bp_rp','rho','f','ew','parallax','n_tr']].describe().round(2).to_string())
d=d[((d.bp_rp<1.2)&(d.ew<-.1))|((d.bp_rp>=1.2)&(d.bp_rp<1.7)&(d.ew<-.3))|(d.bp_rp>=1.7)]; d=d[~d.warn.fillna('').str.contains('dr4_secondary|near_neigh')]; d.to_csv('dl/partb.csv',index=False); print('PART B after the colour cuts',len(d))
z=sorted(d.source_id,key=int); open('dl/b3_pairs.csv','w').write('source_id\n'+'\n'.join(z)+'\n')
