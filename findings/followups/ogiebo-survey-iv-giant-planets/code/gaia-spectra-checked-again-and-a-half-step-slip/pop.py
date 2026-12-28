import pandas as pd,numpy as np
r=pd.read_csv('res.csv',dtype={'id':str});r['z']=(r.K-r.Ktrue)/r.sd;r['zr']=(r.K-r.Ktrue)/np.maximum(r.sd,r.rnd)
def Km(m,M,P):return 212.9*m/(M+m)**(2/3)*P**(-1/3)
r['Kstar']=Km(.08,r.M,r.P);r['MJ']=r.K/Km(.00095459,r.M,r.P);r.to_csv('pop.csv',index=False)
for lab,k in(('hosts',r.set=='H'),('surveys',r.set!='H')):
    for g0,g1 in((0,100),(100,250),(250,600),(600,1e9),(150,1e9)):
        q=r[k&(r.gain>=g0)&(r.gain<g1)];z=q.z
        if len(q):print(lab,'gain %d-%d'%(g0,min(g1,99999)),len(q),'mean z %.2f+-%.2f rms %.2f median %.2f | median sd %.1f | mean K %.2f | rnd rms z %.2f | gain S %.2f'%(z.mean(),z.std()/len(q)**.5,(z**2).mean()**.5,z.median(),q.sd.median(),np.average(q.K,weights=q.sd**-2.),(q.rndz**2).mean()**.5,q.S.median()))
c=pd.read_csv('ogi/candidates.csv',dtype={'gaia_dr4_source_id':str}).set_index('gaia_dr4_source_id');s=r[r.set!='H'].copy()
s['mv']=c.companion_mass_spectra_mjup.reindex(s.id).values;s['emv']=c.companion_mass_spectra_err.reindex(s.id).values;s['zo']=s.mv/s.emv
q=s[s.gain>150];print('theirs vs mine corr',q[['z','zo']].corr().iloc[0,1],'their mean z',q.zo.mean())
pd.set_option('display.width',250);print(r[(r.set!='H')].sort_values('z',ascending=False)[['name','set','mag','P','K','sd','rnd','Kstar','z','gam','S','gain','n','lim','grade','h0','s0','h1','s1']].head(16).to_string());print(r[(r.set=='H')].sort_values('z',ascending=False)[['name','mag','P','K','sd','rnd','z','S','gain','n']].iloc[list(range(6))+list(range(-6,0))].to_string())
