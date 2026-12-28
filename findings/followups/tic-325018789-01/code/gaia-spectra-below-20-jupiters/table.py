"""Final table of the 28 candidates (negative K counts as zero in the limits) and plot data"""
import pandas as pd,numpy as np,json
r=pd.read_csv('dres.csv',dtype={'id':str});Km=lambda m,M,P:212.9*m/(M+m)**(2/3)*P**(-1/3);m=np.arange(0,.4005,.001)
def lim(k,e,P,M):l=np.exp(-.5*((max(k,0)-Km(m,M,P))/e)**2);c=np.cumsum(l)/l.sum();return round(m[np.searchsorted(c,.95)]/.00095459)
r['mass_limit_95_mjup']=[lim(*q) for q in zip(r.K,r.err,r.P,r.M)];r=r.sort_values('mass_limit_95_mjup')
o=r[['name','id','P','mag','n','gain','usable','K','err','Kstar','ratio','mass_limit_95_mjup']].rename(columns=dict(id='gaia_dr4_source_id',P='period_d',mag='gaia_g',n='spectra',gain='line_gain_chi2',K='K_kms',err='K_err_kms',Kstar='K_of_0.08_sun_star_kms',ratio='star_vs_planet_odds')).round(3);o.loc[~o.usable,'mass_limit_95_mjup']=np.nan;o.to_csv('table.csv',index=False)
u=r[r.usable];print(len(r),'stars,',len(u),'usable; star disfavoured 20:1 or more:',(u.ratio<.05).sum(),'; limit below 84 Jupiters:',(u.mass_limit_95_mjup<84).sum(),'; mean K/err %.2f rms %.2f'%((u.K/u.err).mean(),((u.K/u.err)**2).mean()**.5));print('unusable:',r[~r.usable].name.tolist());print('undecided:',u[u.ratio>=.05].name.tolist())
t=''.join('| %s | %d | %.1f ± %.1f | %.1f | %d |\n'%(q['name'][4:-3],q.n,q.K,q.err,q.Kstar,q.mass_limit_95_mjup) for _,q in u.iterrows());open('table.md','w').write(t);print(t)
h=pd.read_csv('pop.csv');h=h[(h.set=='H')&(h.gain>100)];json.dump(dict(H=[[round(a,2),round(b,2)] for a,b in zip(h.Kstar,h.K)],D=[[round(a,2),round(b,2)] for a,b in zip(u.Kstar,u.K)],D0=[[round(a,2),round(b,2)] for a,b,n in zip(u.Kstar,u.K,u.name) if '325018789' in n],line=[[7,7],[20,20]],one={n:[[round(a,2),round(b,2)]] for n,a,b in zip(u.name,u.Kstar,u.K)}),open('plot.json','w'))
