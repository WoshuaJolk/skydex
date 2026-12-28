import pandas as pd
o=[]
for b in(1,4,5):
    d=pd.read_csv(f'c{b}.csv',dtype={'gaia_dr4_source_id':str})
    for _,q in d.iterrows():o.append((q['name'],q.gaia_dr4_source_id,'S%d'%b,q.period_d,q.mid_transit_bjd_tdb-2457000,q.star_teff_k,q.star_mass_msun,q.tess_mag,q.companion_mass_upper_3sigma_mjup,q.grade,0))
d=pd.read_csv('nea.csv')
for _,q in d.iterrows():
    if not isinstance(q.gaia_dr3_id,str):continue
    e=q.pl_orbpererr1/q.pl_orbper*(2458000-q.pl_tranmid) if q.pl_orbpererr1==q.pl_orbpererr1 else 9
    if abs(e)>.1*q.pl_orbper/3:continue
    o.append((q.pl_name,q.gaia_dr3_id.split()[-1],'H',q.pl_orbper,q.pl_tranmid-2457000,q.st_teff,q.st_mass,q.sy_gaiamag,float('nan'),'',(q.pl_rvamp if q.pl_rvamp==q.pl_rvamp else 0)/1000))
x=pd.DataFrame(o,columns='name id set P T0 teff mass mag lim grade Ktrue'.split()).drop_duplicates('id');x.to_csv('all.csv',index=False);print(x.groupby('set').size(),x[x.set=='H'].mag.describe())
