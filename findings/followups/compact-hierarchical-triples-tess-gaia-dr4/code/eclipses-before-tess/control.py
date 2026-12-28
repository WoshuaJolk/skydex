"""Is the match of the published prograde model with ASAS-3 special? Also the plates of the 1980s."""
import warnings;warnings.filterwarnings('ignore')
from model import *
a=pd.concat([asas3(),asn()]);a=a[a.t<2459800]
def chi(d,off,sc,th):
    rc,o,f=ev(th,d.t.values+off,d.b.values,0);m=-2.5*np.log10(f);r0=(d.dm/sc).clip(-20,20);r1=((d.dm-m)/sc).clip(-20,20);return (r0**2-r1**2).sum(),(m>.05).sum()
th=S['PRO_gt90']['map_polished']['theta']
for s,sc in(('ASAS-3',.07),('ASAS-SN V',.012),('ASAS-SN g',.013)):
    d=a[a.src==s];off=np.r_[0,np.arange(.3,7.78,.34)];x=[chi(d,o,sc,th) for o in off]
    print(s,'chi2 gain of the published prograde model %.0f (%d points in eclipse); with the model shifted by 0.3 to 7.4 days: best %.0f, median %.0f'%(x[0][0],x[0][1],max(v[0] for v in x[1:]),np.median([v[0] for v in x[1:]])))
z_=np.load('chain_PRO.npz');best=z_['c'][np.unravel_index(z_['l'].argmax(),z_['l'].shape)];np.savetxt('best_PRO.txt',best)
pl=pd.read_pickle('plates.pkl')
rc,o,f=ev(best,pl.t.values,np.full(len(pl),4),0);pl['mod']=-2.5*np.log10(f)
print('plates that the refit puts in eclipse:');print(pl[pl['mod']>.03][['yr','r','mod','series','magcal_local_rms']].round(3).to_string())
rc,o,f=ev(best,a.t.values,a.b.values,0);a['mod']=-2.5*np.log10(f);i=a['mod']>.05
for s,g in a.groupby('src'):
    j=g['mod']>.05;sc={'ASAS-3':.07,'ASAS-SN V':.012,'ASAS-SN g':.013}[s];print(s,'refit: points in eclipse',j.sum(),'chi2',round((((g.dm-g['mod'])/sc)**2)[j].sum()),'rms',round((g.dm-g['mod'])[j].std(),3))
x=a[(a.src=='ASAS-3')&(a.dm>.2)&(a['mod']<.05)];print('ASAS-3 dim points (>0.2) out of eclipse:',len(x),'of',(a.src=='ASAS-3').sum());y=a[(a.src=='ASAS-3')&(a.dm<-.2)];print('bright points (<-0.2):',len(y));print(x.round(3).to_string())
r_=np.load('chain_RET.npz');i=np.unravel_index(r_['l'].argmax(),r_['l'].shape);rb=r_['c'][i];print('best retrograde refit: R_Ab %.2f, log-probability of the author\'s data %.1f (prograde refit %.1f)'%(rb[17],ev(rb,branch=1)[1][0],ev(best)[1][0]))
rc,o,f=ev(rb,a.t.values,a.b.values,1);a['ret']=-2.5*np.log10(f);g=a[(a.src=='ASAS-3')&((a['mod']>.05)|(a['ret']>.05))]
print('ASAS-3 points in eclipse in either refit: %d; chi2 prograde %.0f, retrograde %.0f, none %.0f'%(len(g),(((g.dm-g['mod'])/.07)**2).sum(),(((g.dm-g['ret'])/.07)**2).sum(),((g.dm/.07)**2).sum()))
k=g[g.t<2453371];print('  of these before 2005: %d; prograde %.0f, retrograde %.0f'%(len(k),(((k.dm-k['mod'])/.07)**2).sum(),(((k.dm-k['ret'])/.07)**2).sum()))
