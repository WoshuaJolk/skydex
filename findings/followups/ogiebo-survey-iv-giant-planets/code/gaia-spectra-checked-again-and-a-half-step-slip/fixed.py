"""What the half step changes in the survey's own table (all 151 rows), and the share of small stars from our own K values"""
import pandas as pd,numpy as np
c=pd.read_csv('ogi/candidates.csv',dtype={'gaia_dr4_source_id':str})
Kst=28.4329e-3*83.8*(c.star_mass_msun+.08)**(-2/3)*(c.period_d/365.25)**(-1/3)
mv,ev,mt,et=[c['companion_mass_'+a].values.astype(float) for a in('spectra_mjup','spectra_err','tides_mjup','tides_err')]
def comb(mv):
    wv=np.where(np.isfinite(mv)&np.isfinite(ev),1/ev**2,0);wt=np.where(np.isfinite(mt)&np.isfinite(et),1/et**2,0);w=wv+wt;return (np.nan_to_num(mv)*wv+np.nan_to_num(mt)*wt)/w,w**-.5
M0,E0=comb(mv);print('rebuilt their combined mass: largest difference %.1f MJ'%np.nanmax(abs(M0-c.companion_mass_mjup)))
nv=mv+1.5/Kst*83.8;M1,E1=comb(nv);L0=np.maximum(M0,0)+3*E0;L1=np.maximum(M1,0)+3*E1;c['add']=1.5/Kst*83.8;c['L0'],c['L1'],c['M1'],c['E1']=L0,L1,M1,E1
h=np.isfinite(mv)
for lab,k in(('all rows',h),('survey 1',h&(c.data_release<=3)),('survey IV',h&(c.data_release==4)),('survey V',h&(c.data_release==5))):
    z=(mv/ev)[k];z1=(nv/ev)[k];print(lab,k.sum(),'| spectra masses / error: mean %.2f+-%.2f, after the fix %.2f+-%.2f'%(z.mean(),z.std()/len(z)**.5,z1.mean(),z1.std()/len(z)**.5),'| added mass median %.1f (%.1f-%.1f) MJ'%(c['add'][k].median(),c['add'][k].min(),c['add'][k].max()),'| 3 sigma limits that rise %d, by median %.1f, max %.1f MJ; limits below 80 MJ: %d -> %d'%((L1>L0+.05)[k].sum(),np.median((L1-L0)[k&(L1>L0+.05)]),(L1-L0)[k].max(),(L0[k]<80).sum(),(L1[k]<80).sum()))
q=c[(L0<80)&(L1>=80)];print('no longer below 80:',q[['name','data_release','L0','L1']].round(0).to_string())
c['zz']=np.array(M1/E1)
print(c[c.name.isin(['Ogiebo-31','Ogiebo-87','Ogiebo-1','Ogiebo-33','Ogiebo-23','Ogiebo-20'])][['name','tic','companion_mass_tides_mjup','companion_mass_tides_err','companion_mass_spectra_mjup','companion_mass_spectra_err','companion_mass_mjup','companion_mass_err_mjup','M1','E1','planet_odds_pct','planet_odds_cautious_pct','planet_radius_rjup','planet_vs_hidden_pair_dchi2']].round(1).to_string())
r=pd.read_csv('pop.csv')
F=np.linspace(0,.6,301)
def share(K,e,P,M):
    l0=np.exp(-.5*(K/e)**2);ls=np.mean([np.exp(-.5*((K-212.9*m/(M+m)**(2/3)*P**(-1/3))/e)**2) for m in(.08,.09,.1,.11,.12)],0);L=np.array([np.log((1-f)*l0+f*ls+1e-9).sum() for f in F]);w=np.exp(L-L.max());cw=np.cumsum(w)/w.sum();return F[L.argmax()],F[np.searchsorted(cw,.05)],F[np.searchsorted(cw,.95)],ls/l0
for lab,k in(('survey 1',r.set=='S1'),('survey IV',r.set=='S4'),('survey V',r.set=='S5'),('all three',r.set!='H'),('planet hosts',r.set=='H')):
    q=r[k&(r.gain>100)];e=np.maximum(1.25*q.sd,q.rnd);a=share((q.K-q.Ktrue).values,e.values,q.P.values,q.M.values);print(lab,len(q),'usable stars: share of small stars best %.2f, 90%% range %.2f-%.2f'%a[:3],'| star-like (odds > 3):',[(n,round(float(x),1)) for n,x in zip(q.name,a[3]) if x>3],'| star disfavoured 20:1 or more:',int((a[3]<.05).sum()))
