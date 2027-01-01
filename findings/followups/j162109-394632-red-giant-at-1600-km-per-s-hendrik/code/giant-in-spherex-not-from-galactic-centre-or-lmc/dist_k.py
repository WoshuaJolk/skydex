"""Distance from K: SPHEREx gives K of J1621; LMC long-period variables of the same period and small swing give the luminosity."""
import os
import numpy as np,pandas as pd
O=os.environ.get('DATA','data')+'/'; d=pd.read_csv(O+'spx/phot.csv'); q=d[(d.star==0)&np.isfinite(d.f)&(d.chi<4)]
def mag(lo,hi,zp,it=4):
    k=q[(q.lam>lo)&(q.lam<hi)]; 
    for _ in range(it): w=1/k.e**2; m=(k.f*w).sum()/w.sum(); k=k[np.abs(k.f-m)<4*k.e]
    return -2.5*np.log10(m/1e6/zp),1.086*max(w.sum()**-.5,k.f.std()/len(k)**.5)/m,len(k)
J,K=mag(1.15,1.33,1594.),mag(2.0,2.31,666.8); print('J %.2f+-%.2f (%d)  K %.2f+-%.2f (%d)'%(J+K)); k0=K[0]-.01; jk=J[0]-K[0]
l=pd.read_csv(O+'gaia/lmcK.csv'); l['P']=1/l.frequency; l['c']=l.phot_bp_mean_mag-l.phot_rp_mean_mag; l['jk']=l.j_m-l.ks_m; l=l[l.ks_msigcom<.1]; mu=18.477; print(len(l),'LMC variables; amplitude column',l.amplitude.describe()[['25%','50%','75%']].round(3).tolist())
def rep(n,s):
    s=s.dropna(subset=['ks_m']); D=10**((k0-.03*0-(s.ks_m-.04-mu))/5-2+0); DR=10**((18.734-.02-(s.phot_rp_mean_mag-.13-mu))/5-2)
    if len(s)<8: print(n,'only',len(s)); return
    print('%-58s n=%4d K_LMC %.2f  distance from K: %.0f kpc, 68%% %.0f-%.0f, 95%% %.0f-%.0f | from RP %.0f, 68%% %.0f-%.0f | share beyond 565 kpc %.2f'%(n,len(s),s.ks_m.median(),D.median(),*np.percentile(D,(16,84)),*np.percentile(D,(2.5,97.5)),DR.median(),*np.percentile(DR,(16,84)),(D>565).mean()))
a=l[(l.c>1.9)&(l.c<2.8)]; am=a.amplitude.quantile(.25)
rep('P 180-206 d, same colour',a[(a.P>180)&(a.P<206)]); rep('P 180-206 d, same colour, smallest quarter of swings',a[(a.P>180)&(a.P<206)&(a.amplitude<am)]); rep('P 180-206 d, BP-RP 2.3-2.8',a[(a.P>180)&(a.P<206)&(a.c>2.3)]); rep('P 33-40 d, same colour',a[(a.P>33)&(a.P<40)]); rep('any period, J-K within 0.1',a[(a.jk-jk).abs()<.1]); rep('any period, same colour',a)
for M in (-6.2,-6.6,-7.0): print('tip of the red giant branch at M_K %.1f: %.0f kpc'%(M,10**((k0-M)/5-2)))
