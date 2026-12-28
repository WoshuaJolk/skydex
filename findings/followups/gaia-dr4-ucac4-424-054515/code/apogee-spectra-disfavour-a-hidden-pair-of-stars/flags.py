"""Gaia DR3 signs of a binary for every control star (IRSA copy of gaia_dr3_source)"""
import pandas as pd,subprocess,io
d=pd.read_csv('list.csv',dtype=str);d=d[d.set.isin(['cgiant','chip','giant','hip'])].drop_duplicates('APOGEE')
q="SELECT source_id,non_single_star,ruwe,rv_amplitude_robust,rv_nb_transits,rv_chisq_pvalue,rv_renormalised_gof FROM gaia_dr3_source WHERE source_id IN (%s)"%','.join(d.GaiaEDR3)
r=subprocess.run(['curl','-s','-m','110','https://irsa.ipac.caltech.edu/TAP/sync','--data-urlencode','QUERY='+q,'-d','FORMAT=CSV'],capture_output=True,text=True).stdout
g=pd.read_csv(io.StringIO(r),dtype={'source_id':str});m=d[['set','APOGEE','GaiaEDR3']].merge(g,left_on='GaiaEDR3',right_on='source_id').drop(columns='source_id')
m['flag']=((m.non_single_star>0)|(m.ruwe>1.4)|((m.rv_chisq_pvalue<.01)&(m.rv_renormalised_gof>4)&(m.rv_nb_transits>=10))).astype(int)
m.to_csv('flags.csv',index=False);print(m.groupby('set').flag.agg(['sum','size']))
