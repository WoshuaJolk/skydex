"""How rare: IPD harmonic amplitude of stars of the same brightness; and control stars for the light-centre test"""
from orb import aq
import pandas as pd
d=pd.DataFrame(aq("select source_id,ra,dec,phot_g_mean_mag g,ruwe,ipd_gof_harmonic_amplitude a,ipd_gof_harmonic_phase ph,ipd_frac_multi_peak mp,phot_variable_flag v from gaiadr4.gaia_source where phot_g_mean_mag between 6.3 and 6.8"));d.to_csv('pool.csv',index=False)
for c in('g','ruwe','a','ph','mp'):d[c]=pd.to_numeric(d[c],errors='coerce')
print(len(d),'amplitude quantiles',d.a.quantile([.5,.9,.95,.97,.99]).round(3).to_dict(),'share >=1.7257',(d.a>=1.7256).mean(),'with ruwe>5',(d[d.ruwe>5].a>=1.7256).mean(),(d.ruwe>5).sum())
