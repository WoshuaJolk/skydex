"""Final table of the 106 candidates (ours next to the survey's, with the half step repaired) and the plot data"""
import pandas as pd,numpy as np,json
r=pd.read_csv('pop.csv',dtype={'id':str});c=pd.read_csv('ogi/candidates.csv',dtype={'gaia_dr4_source_id':str}).set_index('name');r['err']=np.maximum(1.25*r.sd,r.rnd);r['usable']=r.gain>100
def Km(m,M,P):return 212.9*m/(M+m)**(2/3)*P**(-1/3)
r['ratio']=[np.mean([np.exp(-.5*((k-Km(m,M,P))/e)**2) for m in(.08,.09,.1,.11,.12)])/np.exp(-.5*(k/e)**2) for k,M,P,e in zip(r.K-r.Ktrue,r.M,r.P,r.err)]
h=r[(r.set=='H')&r.usable];z=(h.K-h.Ktrue)/h.err;print('planet hosts usable',len(h),'rms with final errors %.2f, beyond 2 sigma %d, beyond 3 sigma %d'%((z**2).mean()**.5,(abs(z)>2).sum(),(abs(z)>3).sum()))
s=r[r.set!='H'].copy();Kst=28.4329e-3*83.8*(c.star_mass_msun+.08)**(-2/3)*(c.period_d/365.25)**(-1/3);ad=1.5/Kst*83.8;w=1/c.companion_mass_spectra_err**2;t=1/c.companion_mass_tides_err**2
M=c.companion_mass_mjup+(ad*w/(w+t.fillna(0))).fillna(0);L=np.maximum(M,0)+3*c.companion_mass_err_mjup
s['tic']=c.tic.reindex(s.name).values;s['survey_mass']=c.companion_mass_mjup.reindex(s.name).values;s['repaired_mass']=M.reindex(s.name).values;s['survey_limit']=c.companion_mass_upper_3sigma_mjup.reindex(s.name).values;s['repaired_limit']=L.reindex(s.name).values
s['n']=s.name.str[7:].astype(int);s=s.sort_values('n')
o=s[['name','tic','id','P','gain','usable','K','err','Kstar','ratio','survey_mass','repaired_mass','survey_limit','repaired_limit']].rename(columns=dict(id='gaia_dr4_source_id',P='period_d',gain='line_gain_chi2',K='K_kms',err='K_err_kms',Kstar='K_of_0.08_sun_star_kms',ratio='star_vs_planet_odds')).round({'K_kms':1,'K_err_kms':1,'K_of_0.08_sun_star_kms':1,'star_vs_planet_odds':3,'repaired_mass':1,'repaired_limit':0,'period_d':5});o.to_csv('table.csv',index=False)
for lab,k in(('S1',s.set=='S1'),('S4',s.set=='S4'),('S5',s.set=='S5'),('all',s.set!='')):
    q=s[k];u=q[q.usable];print(lab,len(q),'usable',len(u),'star disfavoured 20:1',(u.ratio<.05).sum(),'between',((u.ratio>=.05)&(u.ratio<=3)).sum(),'star favoured >3',u[u.ratio>3].name.tolist(),'median error %.1f'%u.err.median(),'limit changes >=1 MJ',(q.repaired_limit-q.survey_limit>=1).sum(),'max',(q.repaired_limit-q.survey_limit).max(),'limits <80 before/after',(q.survey_limit<80).sum(),(q.repaired_limit<80).sum())
print(o[o.name.isin(['Ogiebo-2','Ogiebo-31','Ogiebo-60','Ogiebo-87','Ogiebo-90','Ogiebo-57'])].to_string())
u=s[s.usable];pt=lambda q:[[round(a,2),round(b,2)] for a,b in zip(q.Kstar,q.K)]
json.dump(dict(S1=pt(u[u.set=='S1']),S4=pt(u[u.set=='S4']),S5=pt(u[u.set=='S5']),H=[[round(a,2),round(b,2)] for a,b in zip(h.Kstar,h.K) if a<20 and abs(b)<30],line=[[7,7],[20,20]]),open('plot.json','w'));print('hosts off plot',((h.Kstar>=20)|(abs(h.K)>=30)).sum(),'survey K range',u.K.min(),u.K.max())
