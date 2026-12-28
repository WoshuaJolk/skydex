import pandas as pd,numpy as np
r=pd.read_csv('pop.csv',dtype={'id':str});c=pd.read_csv('ogi/candidates.csv',dtype={'gaia_dr4_source_id':str}).set_index('gaia_dr4_source_id');s=r[(r.set!='H')&(r.gain>150)].copy()
Km=lambda m,M,P:212.9*m/(M+m)**(2/3)*P**(-1/3)
s['Ko']=c.companion_mass_spectra_mjup.reindex(s.id).values/83.8*s.Kstar;s['eo']=c.companion_mass_spectra_err.reindex(s.id).values/83.8*s.Kstar
d=(s.Ko-s.K);print(len(d.dropna()),'theirs - mine, km/s: median %.2f mean %.2f scatter %.2f'%(d.median(),d.mean(),1.48*(d-d.median()).abs().median()))
for a,b in((0,2.5),(2.5,4),(4,6),(6,20)):
    q=d[(s.sd>=a)&(s.sd<b)].dropna();print('  my error %.1f-%.1f: n %d median diff %.2f +- %.2f'%(a,b,len(q),q.median(),1.25*q.std()/len(q)**.5))
print('their error / mine',(s.eo/s.sd).median())
